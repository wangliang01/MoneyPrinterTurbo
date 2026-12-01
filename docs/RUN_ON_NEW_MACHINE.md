# 新电脑运行指南（本地 Magpie 版）

> 目标：在另一台电脑上 clone 这个项目后，能复现本机已经验证过的 WebUI 出片链路。
> 核心原则：`config.toml` 不进 Git；每台电脑都从 `config.example.toml` 生成自己的本地配置，再填入自己的 API Key 和本机 Magpie 地址。

---

## 0. 你需要准备什么

1. Python 3.11 或更高版本。
2. [uv](https://docs.astral.sh/uv/)（推荐，项目用 `uv.lock` 锁定依赖）。
3. FFmpeg / ffprobe（用于素材处理和视频合成；项目会探测系统 ffmpeg）。
4. API Key：
   - Pexels API Key：https://www.pexels.com/api/
   - LLM：本机 Magpie 中转器 `http://127.0.0.1:3425/v1`，或一个 OpenAI-compatible 服务。
5. 如果要使用 Magpie TTS：本机 Magpie 必须提供 `/v1/audio/speech`。
6. Git + GitHub 访问权限。

---

## 1. Clone 项目

```bash
git clone git@github.com:wangliang01/MoneyPrinterTurbo.git
cd MoneyPrinterTurbo
```

如果你用 HTTPS：

```bash
git clone https://github.com/wangliang01/MoneyPrinterTurbo.git
cd MoneyPrinterTurbo
```

---

## 2. 安装依赖

### 推荐：uv

```bash
uv python install 3.11
uv sync --frozen
```

### 备用：venv + pip

Windows PowerShell：

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

macOS / Linux：

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 3. 生成本地配置文件

项目首次启动时会自动从 `config.example.toml` 复制出 `config.toml`。你也可以手动复制：

Windows PowerShell：

```powershell
Copy-Item config.example.toml config.toml
```

macOS / Linux：

```bash
cp config.example.toml config.toml
```

`config.toml` 已被 `.gitignore` 忽略，里面放密钥，不能提交到 GitHub。

---

## 4. 配置 LLM：使用本机 Magpie 中转器

Magpie 没有单独的 LLM provider；项目通过 OpenAI-compatible 的 `oneapi` provider 复用它。

在 `config.toml` 里找到 `[app]`，改成：

```toml
[app]
llm_provider = "oneapi"
oneapi_api_key = "magpie-local"
oneapi_base_url = "http://127.0.0.1:3425/v1"
oneapi_model_name = "auto/glm-5.3"
```

说明：

- `oneapi_api_key` 对本地 Magpie 通常只是占位值；若你的 Magpie 要求鉴权，填真实 key。
- `oneapi_base_url` 必须是本机 Magpie 地址，不要写外部中转站。
- `oneapi_model_name` 选你本机 Magpie `/v1/models` 里实际存在的模型。
- 这不是外部 OneAPI；只是项目里恰好用 `oneapi` 这个 OpenAI-compatible adapter 字段。

配置 Pexels API Key：

```toml
[app]
pexels_api_keys = ["你的 Pexels API Key"]
```

---

## 5. 配置 Magpie TTS

在 `config.toml` 里找到 `[magpie_tts]`，推荐：

```toml
[magpie_tts]
base_url = "http://127.0.0.1:3425/v1"
api_key = ""
model_name = "auto/glm-5.3"
voices = ["alloy", "echo", "fable", "onyx", "nova", "shimmer"]
timeout = 120
```

说明：

- `model_name` 用本机 Magpie 支持的模型。
- `voices` 是 OpenAI 风格的声音名；当前本机 Magpie 对不同 voice 的音频输出可能非常接近，不要把它当成强声线差异功能。
- 若 Magpie 要求鉴权，在 `api_key` 填真实值。

---

## 6. 配置中文字幕（推荐）

在 `config.toml` 的 `[ui]` 段，开启这些设置：

```toml
[ui]
video_language = "zh-CN"
tts_server = "magpie-tts"
voice_name = "magpie:alloy"
subtitle_enabled = true
font_name = "MicrosoftYaHeiBold.ttc"
subtitle_position = "bottom"
text_fore_color = "#FFFFFF"
font_size = 60
stroke_color = "#000000"
stroke_width = 1.5
subtitle_background_enabled = true
subtitle_background_color = "#000000"
```

为什么这样配：

- `MicrosoftYaHeiBold.ttc` 能正常显示中文；旧的 `BeVietnamPro-Bold.ttf` 会缺中文字形。
- `subtitle_position = "bottom"` 和字幕背景能让中文更清楚。
- `voice_name = "magpie:alloy"` 会走项目新增的 Magpie TTS provider。

---

## 7. 启动 WebUI

Windows PowerShell：

```powershell
.\webui.bat
```

macOS / Linux：

```bash
sh webui.sh
```

然后打开：

```text
http://127.0.0.1:8501/
```

如果端口被占用，脚本会自动尝试 8502–8599，并在终端打印实际地址。

---

## 8. 在 WebUI 里生成一条视频

1. 视频主题填：

```text
人工智能如何帮普通人省时间
```

2. 点击：

```text
点击使用AI生成视频文案和关键词
```

3. 确认音频设置：
   - 配音方式：自动配音
   - 配音服务：Magpie TTS
   - 配音声音：alloy
   - Magpie Base URL：`http://127.0.0.1:3425/v1`
   - Magpie TTS Model：`auto/glm-5.3`

4. 点击：

```text
生成视频
```

5. 在「任务管理」等待任务到 100%。

---

## 9. 怎么确认视频真的成功

只看到 WebUI 显示 100% 还不够，建议用 ffprobe 检查文件：

```bash
ffprobe -v error \
  -show_entries format=duration,size:stream=index,codec_name,codec_type,width,height,r_frame_rate,avg_frame_rate \
  -of json \
  storage/tasks/<task_id>/final-1.mp4
```

成功样例应该类似：

```json
{
  "streams": [
    {
      "codec_name": "h264",
      "codec_type": "video",
      "width": 1080,
      "height": 1920,
      "r_frame_rate": "30/1"
    },
    {
      "codec_name": "aac",
      "codec_type": "audio"
    }
  ],
  "format": {
    "duration": "55.800000",
    "size": "14248184"
  }
}
```

抽一帧看字幕：

```bash
ffmpeg -ss 20 -i storage/tasks/<task_id>/final-1.mp4 -frames:v 1 frame.png
```

如果 ffprobe 报：

```text
moov atom not found
```

说明文件还没封装完成或任务被中断，不要当成功样本。

---

## 10. 启动 API（可选）

```bash
uv run python main.py
```

或激活虚拟环境后：

```bash
python main.py
```

API 文档：

```text
http://127.0.0.1:8080/docs
http://127.0.0.1:8080/redoc
```

---

## 11. 验证命令

进入项目根目录：

```bash
cd MoneyPrinterTurbo
```

目标测试：

```bash
.venv/Scripts/python.exe -m pytest -q test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py
```

Ruff：

```bash
.venv/Scripts/python.exe -m ruff check app/services/voice.py app/config/config.py webui/Main.py test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py
```

macOS / Linux 把 `.venv/Scripts/python.exe` 换成：

```bash
.venv/bin/python
```

---

## 12. 常见问题

### Q1：WebUI 报 `KeyError: 'magpie_tts'`

说明 `webui/Main.py` 的 `_RUNTIME_CONFIG_SECTIONS` 少了：

```python
"magpie_tts": config.magpie_tts,
```

本仓库已修复；如果你用的是旧分支，请重新拉取。

### Q2：Edge TTS 报 403

本机环境里 Edge TTS WebSocket 可能返回 403。解决方式：

- 配音服务选 Magpie TTS
- `voice_name` 用 `magpie:alloy`

### Q3：中文字幕不显示或显示方框

把字幕字体换成：

```toml
font_name = "MicrosoftYaHeiBold.ttc"
```

并开启字幕背景：

```toml
subtitle_background_enabled = true
```

### Q4：视频画面不好看

画面来自 Pexels 素材，质量取决于关键词。建议：

- 用具体英文关键词，不要只用泛词
- 开启「按文案顺序匹配画面」
- 调短单个片段时长
- 加转场或背景音乐

---

## 13. 安全提醒

- 不要把 `config.toml` 提交到 GitHub。
- 不要把 API Key 贴到日志、Issue 或聊天截图里。
- 如果要公开仓库，确认 `.gitignore` 中有：

```gitignore
/config.toml
/config.toml.bak
/storage/
.venv/
```

- `storage/tasks/**` 里是生成产物，默认不进 Git。
