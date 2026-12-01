# 验证 MoneyPrinterTurbo

> 新电脑 clone 后先按 `docs/RUN_ON_NEW_MACHINE.md` 安装依赖、生成 `config.toml`、配置 Magpie / Pexels / 中文字幕，再执行本文件。
>
> 这是唯一的验证说明。`AGENTS.md` 的「全部验证」指向这里；`.codebuddy/skills/verify-app/SKILL.md` 和 `.claude/skills/verify-app/SKILL.md` 只是薄包装。

按顺序执行，任何一步失败就停下并原样贴出输出，不要跳过、不要重试超过两次。

## 1. 静态检查
```bash
cd C:/Users/mike.wang.ext/MoneyPrinterTurbo
.venv/Scripts/python.exe -m ruff check app/services/voice.py app/config/config.py webui/Main.py test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py
```
当前基线：`test/services/test_magpie_tts.py:3` 有 F401；须在 T-001 修复后通过。

## 2. 测试
```bash
cd C:/Users/mike.wang.ext/MoneyPrinterTurbo
.venv/Scripts/python.exe -m pytest -q test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py
```
必须贴出「通过数 / 失败数」。当前基线：`24 passed in 21.73s`。

## 2.5 质量工具（默认跑；可用才跑，不可用要记账）

- crapper / dryer / mutator：本环境未安装，且本批不自动安装。
- 已有覆盖率命令：`.venv/Scripts/python.exe -m coverage run -m pytest -q test`（来自 `test/README.md` / `pyproject.toml` 配置）。
- 本批跳过 crapper / dryer / mutator；原因写入 `PROGRESS.md` 的阻塞/待决策区，不假装通过。

## 3. 真实运行
```bash
cd C:/Users/mike.wang.ext/MoneyPrinterTurbo
.\webui.bat
```
浏览器打开：`http://127.0.0.1:8501/`

触发 Magpie/WebUI 出片链路：
1. 视频主题填：`人工智能如何帮普通人省时间`
2. 点击「点击使用AI生成视频文案和关键词」
3. 确认配音服务：`Magpie TTS`
4. 确认配音声音：`alloy`
5. 确认 Magpie Base URL：`http://127.0.0.1:3425/v1`
6. 确认 Magpie TTS Model：`auto/glm-5.3`
7. 点击「生成视频」
8. 在「任务管理」等待任务到 `100%`，且页面不得出现 `KeyError: 'magpie_tts'`

## 4. 成功输出
```bash
ffprobe -v error -show_entries format=duration,size:stream=index,codec_name,codec_type,width,height,r_frame_rate,avg_frame_rate -of json storage/tasks/<task_id>/final-1.mp4
ffmpeg -y -hide_banner -loglevel error -ss 20 -i storage/tasks/<task_id>/final-1.mp4 -frames:v 1 storage/verify_frame_20s.png
```

参考成功样本（已验证）：
- task id：`abc628b4-e509-494f-9c86-71500749ed12`
- 文件：`storage/tasks/abc628b4-e509-494f-9c86-71500749ed12/final-1.mp4`
- ffprobe：1080×1920，H.264 视频 + AAC 音频，55.8s，14248184 bytes
- 抽帧：`storage/ego_webui_final_frame_20s.png`，可见中文字幕

不得作为成功样本：
- `f186eaea-01f0-4da8-86d0-7e339eaea5cb/final-1.mp4`
- 原因：验证过程中提前结束任务控制，文件未封装，`ffprobe` 报 `moov atom not found`

## 4.1 UI 验收（现有 Streamlit WebUI）
- 本期 `UI 技能：none`，不重做视觉；只验证配置可见性与关键状态。
- 视口：本期不做四视口设计验收；仅记录 WebUI 初始、脚本就绪、生成中、完成/证据截图。
- 必须为 0：页面异常错误、`KeyError: 'magpie_tts'`、字幕乱码、输出文件 ffprobe 失败。
- 三种状态：配置页、生成中、完成视频抽帧。

## 5. 结论
输出四行，缺一不可：

```
改动是否生效：是 / 否
证据：<贴关键输出或截图路径>
边缘情况：<列出没覆盖的，或写「已覆盖 X/Y/Z」>
风险：<可能影响到的其他功能>
```

## 禁止
- 只贴 diff 就说「已完成」
- 用「应该可以」「理论上」代替实际运行
- 为了让验证通过而放宽测试
- 把 `config.toml` 内容、密钥或个人项目细节发到外部服务
