# MoneyPrinterTurbo

本地短视频生成项目：输入主题/文案，通过 LLM、TTS、素材搜索、字幕与 FFmpeg 合成输出竖屏短视频。本期治理重点是 Magpie 中转器 + WebUI 链路的可复现验证。

## 入口 / 规范
- `SPEC.md` 目标与验收；`PROGRESS.md` 状态下一步；`.scratch/tickets/` 任务；`docs/adr/` 决策
- `docs/standards/` 规范入口；优先级：公司规范 → SPEC/ADR/架构已批准部分 → 本文件 → skill 默认 → 模型经验
- `docs/verify.md` 是唯一验证说明；`.claude/skills/verify-app/` 与 `.codebuddy/skills/verify-app/` 只是薄包装
- 讲解默认 ELI5；证据（命令 / 日志 / diff / 输出）逐字保留
- 冲突 MUST STOP：列双方 / 来源 / 影响 / 选项问用户；NEVER 自己选边

## 技术栈
- 语言/运行时：Python >=3.11 / `.venv` | 框架：FastAPI + Streamlit | 包管理器：uv | 存储：本地文件 + 可选 Redis
- UI 技能：`none`（本期不改造视觉；见 SPEC.md）

## 命令
| 用途 | 命令 |
|---|---|
| 装依赖 | `uv sync --frozen` |
| 启动 API | `.venv/Scripts/python.exe main.py` |
| 启动 WebUI | `.\webui.bat`（默认 `http://127.0.0.1:8501/`） |
| 类型检查 | `TODO: 项目未配置独立类型检查器` |
| 单文件测试 | `.venv/Scripts/python.exe -m pytest -q test/services/test_magpie_tts.py` |
| 目标测试 | `.venv/Scripts/python.exe -m pytest -q test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py` |
| 全量测试 | `.venv/Scripts/python.exe -m pytest -q test` |
| Lint | `.venv/Scripts/python.exe -m ruff check app test webui` |
| 全部验证 | `.venv/Scripts/python.exe -m pytest -q ...` + `ruff` + `ffprobe`（按 `docs/verify.md`） |

## 工作流 / 红线
1. 任务分级：L0 只验证；L1 默认 ticket；L2 才 SPEC / ADR / 独立裁判。
2. 改完先跑 lint + 本次测试，全绿再继续；一次一个最小改动，做完停下说明。
3. 不许为过测试改测试；提交前跑 Lint；一个任务一个提交。
4. 完成 = 跑过并贴输出，不是 diff 看起来对。
5. 讨论范围/设计时 NEVER 写实现代码；明确「开始/批准」才实现。
6. 不新增依赖，除非明确同意；不用 `any` / `@ts-ignore` / `# type: ignore` 绕过错误。
7. NEVER 提交 `.env` / `config.toml` / key / 凭据；NEVER 未经确认 `push --force` / `reset --hard` / 删数据。
8. 不改 `config.toml`、`storage/tasks/**` 中的用户密钥或验证产物；清理前必须确认。
9. Magpie 使用本机 `http://127.0.0.1:3425/v1`；NEVER 回退到用户明确拒绝的外部 OneAPI endpoint/model。
10. WebUI 新增配置段必须同步登记到 `webui/Main.py` 的 `_RUNTIME_CONFIG_SECTIONS`，否则会 `KeyError`。

## 验收
见 `SPEC.md`；任务验收见 `.scratch/tickets/`。
