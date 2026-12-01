"""Tests for the Magpie TTS adapter."""

import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from app.services import voice as vs


class _FakeResponse:
    def __init__(self, status_code=200, content=b"RIFFfake-wave-data" * 200, text=""):
        self.status_code = status_code
        self.content = content
        self.text = text
        self.headers = {"Content-Type": "audio/wav"}


class TestMagpieTTS(unittest.TestCase):
    def test_voice_helpers(self):
        self.assertTrue(vs.is_magpie_voice("magpie:alloy"))
        self.assertFalse(vs.is_magpie_voice("alloy"))
        with patch.object(vs.config, "magpie_tts", {"voices": "custom, magpie:extra"}):
            voices = vs.get_magpie_tts_voices()
        self.assertEqual(voices[0], "magpie:custom")
        self.assertEqual(voices[1], "magpie:extra")
        self.assertIn("magpie:alloy", voices)

    def test_tts_dispatch(self):
        sentinel = object()
        with patch.object(vs, "magpie_tts", return_value=sentinel) as mock:
            result = vs.tts("你好", "magpie:alloy", 1.0, "voice.mp3", 1.0)
        self.assertIs(result, sentinel)
        mock.assert_called_once_with("你好", "alloy", 1.0, "voice.mp3", 1.0)

    def test_request_payload_and_output_normalization(self):
        with tempfile.TemporaryDirectory() as tmp:
            voice_file = str(Path(tmp) / "speech.wav")

            def fake_run(cmd, check):
                self.assertTrue(check)
                Path(cmd[-1]).write_bytes(b"ID3fake-mp3")
                return SimpleNamespace(returncode=0)

            def fake_duration(path):
                self.assertTrue(path.endswith(".mp3"))
                return 2.5

            with (
                patch.object(
                    vs,
                    "get_magpie_tts_config",
                    return_value={
                        "base_url": "http://127.0.0.1:3425/v1",
                        "api_key": "test-key",
                        "model_name": "auto/hy4flash-free",
                        "timeout": 30,
                    },
                ),
                patch.object(vs.requests, "post", return_value=_FakeResponse()) as post,
                patch.object(vs.subprocess, "run", side_effect=fake_run),
                patch.object(vs, "_get_audio_duration_from_file", side_effect=fake_duration),
            ):
                result = vs.magpie_tts("你好，这是测试。", "alloy", 1.2, voice_file, 1.0)

            self.assertIsNotNone(result)
            self.assertEqual(Path(voice_file).read_bytes(), b"ID3fake-mp3")
            self.assertEqual(vs.get_audio_duration(result), 2.5)
            args, kwargs = post.call_args
            self.assertEqual(args[0], "http://127.0.0.1:3425/v1/audio/speech")
            self.assertEqual(kwargs["headers"]["Authorization"], "Bearer test-key")
            self.assertEqual(kwargs["json"]["model"], "auto/hy4flash-free")
            self.assertEqual(kwargs["json"]["voice"], "alloy")
            self.assertEqual(kwargs["json"]["speed"], 1.2)
            self.assertFalse(Path(voice_file + ".raw.wav").exists())


if __name__ == "__main__":
    unittest.main()
