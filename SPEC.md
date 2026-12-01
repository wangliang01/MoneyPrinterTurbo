# MoneyPrinterTurbo（Agent Harness Legacy Init）

- **状态**: approved
- **Approved**: yes (user, 2026-12-01)
- **批准范围**: 用户于 2026-12-01 明确说「批准，继续」，批准 Magpie/WebUI 治理骨架脚手架段：生成治理文件、验证说明、首批 Ticket、语言基线、harness config，并初始化 git 仓库。批准前不写 `AGENTS.md`、不建 Ticket、不 `git init`、不改生产代码。
- **本次模式**: `init` / `legacy` / 最小治理骨架
- **本次用户选择**（澄清，不是批准）:
  - 路径：legacy
  - 最小范围：Magpie/WebUI 治理骨架
  - 验收锚点：文档 + 验证命令可复现

## 一句话

给已有 MoneyPrinterTurbo 项目补一层最小、可验证的治理骨架，把本机 Magpie 中转器 + WebUI 出片链路的现状、风险、验证命令和测试缺口固定下来，避免后续 Agent 再次走偏到被拒绝的外部 OneAPI 配置或重复踩 WebUI 配置 bug。

## 用户与场景

- 用户在本机运行 MoneyPrinterTurbo，使用 Magpie（`http://127.0.0.1:3425`）作为 LLM 中转器和 TTS 服务。
- 用户通过 WebUI（`http://127.0.0.1:8501/`）验证是否能从主题生成文案、关键词、配音、字幕、素材拼接并输出可播放视频。
- 用户明确要求：不使用此前被拒绝的外部 OneAPI 配置；不要浅层建议；要实际验证项目是否可用、是否能做出好看的片子。

## 本期范围

- 做：
  - 写本 `SPEC.md`，固定 legacy 现状地图、风险、测试缺口、策略与设计。
  - 固化 Magpie/WebUI 的最小验证命令与已观察到的真实证据。
  - 在批准后，才落 `AGENTS.md`、`docs/verify.md`、`PROGRESS.md`、首批 Ticket、`.harness/config.json`、重定向文件等脚手架。
  - 在批准后，修复当前已发现的静态检查缺口（`test/services/test_magpie_tts.py` 未使用 `os` 导入）。
  - 在批准后，按 characterization tests 位置补最小测试。
- 不做：
  - 不改生产代码行为，不重写视频流水线。
  - 不在批准前写 `AGENTS.md`、Ticket、`.harness/config.json`、重定向文件、`docs/verify.md`。
  - 不 `git init`、不提交任何文件。
  - 不把 `config.toml` 中的密钥写入任何文档或共享产物。
  - 不回退到此前被拒绝的外部 OneAPI endpoint/model。

## 明确不做（Non-goals）

- 不做全项目重构。
- 不做视觉重设计；本期 `UI 技能：none` 仅表示不改造视觉，若以后改视觉，必须按决策树重新选择并批准。
- 不证明“精品大片”质量；只证明 WebUI 链路能稳定产出完整、可播放、带中文字幕的成片。
- 不把 Magpie 的图片/视频生成接口纳入本期；此前验证显示 `/v1/videos` 不可用、图像接口受模型/账号限制，素材仍走 Pexels。
- 不解决 Edge TTS 在本机 WebSocket 403 的全局问题；当前规避方式是 Magpie TTS。

## 验收标准（可执行）

- [ ] AC-1：`SPEC.md` 存在，状态为 draft / Approved: pending，包含 legacy 现状地图、风险/测试缺口、三策略、设计、验证草案。
- [ ] AC-2：以下命令可重复执行，并输出 24 passed：
  ```bash
  cd C:/Users/mike.wang.ext/MoneyPrinterTurbo
  .venv/Scripts/python.exe -m pytest -q test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py
  ```
- [ ] AC-3：以下命令可重复执行；批准后必须先修复当前唯一 F401，再使其通过：
  ```bash
  cd C:/Users/mike.wang.ext/MoneyPrinterTurbo
  .venv/Scripts/python.exe -m ruff check app/services/voice.py app/config/config.py webui/Main.py test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py
  ```
- [ ] AC-4：批准后落盘 `docs/verify.md`，内容至少记录：如何启动 WebUI、如何触发 Magpie/WebUI 出片、成功输出长什么样（含 ffprobe 证据和截图路径）。
- [ ] AC-5：不得出现 `KeyError: 'magpie_tts'`；WebUI 中 `magpie_tts` 必须存在于 `_RUNTIME_CONFIG_SECTIONS`。
- [ ] AC-6：成功成片必须同时满足：文件存在、`ffprobe` 可解析、1080×1920、H.264 视频 + AAC 音频、时长非零、抽帧能看到中文字幕。

## 已观察证据（规格段只读执行）

- `detect-stack.sh` 输出：
  - 语言：Python
  - `requires-python = ">=3.11"`
  - 框架：FastAPI
  - 测试：pytest
  - Lint：ruff
  - Git：不是 git 仓库
  - 代码文件数：11721（含 `.venv`，不能作为源码规模的唯一判断）
- targeted pytest：
  ```text
  24 passed in 21.73s
  ```
- targeted ruff：
  ```text
  F401 [*] `os` imported but unused
   --> test\services\test_magpie_tts.py:3:8
  Found 1 error.
  ```
- 已验证 WebUI 成功任务：
  - `abc628b4-e509-494f-9c86-71500749ed12`
  - `storage/tasks/abc628b4-e509-494f-9c86-71500749ed12/final-1.mp4`
  - ffprobe：1080×1920，H.264 + AAC，55.8s，14248184 bytes
  - 抽帧：`storage/ego_webui_final_frame_20s.png`，可见中文字幕
- 非成功任务：
  - `f186eaea-01f0-4da8-86d0-7e339eaea5cb`
  - 因验证过程中提前结束 ego-lite 控制，`final-1.mp4` 未封装完成，`ffprobe` 报 `moov atom not found`；不得作为成功证据。

## 规范来源与冲突

- 规范入口：N/A（当前项目无 `AGENTS.md`；用户私有全局规范为 `CLAUDE.md` / `RTK.md`，但本 init 不得复制为项目正文）
- 公司 / 团队硬约束：
  - 项目/用户信息视为私密，不向外部服务泄露密钥、邮箱、用户名或项目细节。
  - 不使用用户明确拒绝的外部 OneAPI endpoint/model。
  - 写代码必须附测试；结论必须给可追溯证据；方案必须给低成本验证清单。
- 已发现冲突：
  - 用户选择“docs/verify.md 草案记录启动/触发/成功输出”属于验收锚点，但 `init` 规格段硬性要求写完 `SPEC.md` + 设计后 MUST STOP，且 `docs/verify.md` 属于批准后脚手架步骤。
  - 处理：本规格段把 `docs/verify.md` 草案内容写在下方设计段，不落盘；批准后才创建文件。此为 Gate 0 约束，不自行选边扩展到实现阶段。

## 现状地图（已有代码必填）

### 入口

- `main.py`：FastAPI/uvicorn 入口，`app="app.asgi:app"`。
- `cli.py`：CLI 入口，约 1543 行。
- `webui/Main.py`：Streamlit WebUI，约 6181 行；`webui.bat` / `webui.sh` 启动，默认 `127.0.0.1:8501`。
- `docs/skill/`：面向 Agent 的技能脚本目录，已纳入 coverage source。

### 模块

- `app/config/config.py`：配置加载/保存与运行时同步配置；新增 `magpie_tts` 配置段已纳入保存路径。
- `app/models/llm_provider.py`：LLM provider registry；Magpie 当前复用 `oneapi` provider，而非原生 provider。
- `app/services/llm.py`：LLM 文案/关键词生成，按 registry 解析 api_key/base_url/model_name 与 adapter。
- `app/services/voice.py`：TTS 分发与字幕时间轴；新增 `magpie-tts` provider、`magpie:<voice>` voice 格式、OpenAI 兼容 `/v1/audio/speech` 调用、ffmpeg 归一化与 legacy SubMaker 时间轴填充。
- `app/services/task.py`：任务流水线：`generate_script` → `generate_terms` → `generate_audio` → `generate_subtitle` → `get_video_materials` → `combine_videos` → `generate_final_videos`。
- `app/services/material.py` / `material_cache.py`：Pexels 素材搜索、缓存和下载。
- `app/services/video.py`：素材裁剪、拼接、比例适配、字幕/音频合成、最终渲染。
- `app/services/subtitle.py`：字幕生成辅助。
- `app/services/webui_task.py` / `app/services/state.py` / `app/controllers/manager/*`：任务状态与 WebUI 任务管理。
- `app/controllers/v1/video.py` / `llm.py` / `ping.py`：API 路由。
- `webui/i18n/*.json`：12 个语言的 WebUI 文案；已加入 `tts_provider_tips.magpie-tts`。

### 数据流

```mermaid
flowchart LR
  U[用户/WebUI] --> S[主题 + 设置]
  S --> LLM[Magpie LLM via oneapi adapter]
  LLM --> Script[中文文案 + 英文关键词]
  Script --> TTS[Magpie TTS /v1/audio/speech]
  TTS --> Audio[audio.mp3]
  TTS --> Timeline[SubMaker full-text timeline]
  Timeline --> Sub[subtitle.srt]
  Script --> Pexels[Pexels 搜索/缓存/下载]
  Pexels --> Clips[cache_videos]
  Audio --> Final[generate_video]
  Sub --> Final
  Clips --> Final
  Final --> Storage[storage/tasks/<task_id>/final-1.mp4]
  Storage --> WebUI[任务管理/播放/下载]
```

### 外部依赖

- 本机 Magpie：`http://127.0.0.1:3425/v1`
  - `/v1/chat/completions`：LLM
  - `/v1/audio/speech`：TTS
- Pexels API：素材搜索与下载。
- FFmpeg / ffprobe：素材处理、音频归一化、最终封装、验证。
- Edge TTS：作为项目默认 TTS 之一存在，但本环境 WebSocket 403；不作为本期成功路径。
- Streamlit：WebUI。
- FastAPI / uvicorn：API 服务。
- Redis：可选任务状态后端。
- 其他 provider：配置中已有多种 API key 字段；本期不接入、不验证、不外泄。

### 不能碰的边界

- `config.toml` 含明文密钥：不得全文贴出、不得提交、不得发外部服务。
- 用户明确拒绝此前外部 OneAPI endpoint/model：不得回退。
- `webui/Main.py` 巨大且承载运行态配置，任何修改必须有针对性 characterization tests。
- `storage/tasks/**` 是验证证据目录；清理前必须确认是否已保留成功样本。
- `webui/i18n/*.json` 改动影响所有语言；批量替换前必须跑 i18n 测试。
- 不把 `.venv` 中大量第三方文件当项目源码。

## 风险清单与测试缺口

- 风险：
  - WebUI `_RUNTIME_CONFIG_SECTIONS` 新 provider 漏注册会导致 `KeyError: 'magpie_tts'`；已发生并已修复，但缺回归测试。
  - `config.toml` 与 `config.example.toml` 可能漂移；当前 runtime config 中看似仍有 azure/tts 默认值与之前验证值不一致，需在批准后核对。
  - Magpie LLM 复用 `oneapi` provider，配置语义容易让人误以为使用外部 OneAPI。
  - Magpie TTS 的多 voice 参数测试返回音频哈希相同，声线差异不可依赖。
  - Edge TTS 在本环境 403，不能作为成功路径。
  - 异步 WebUI 任务未完成前结束浏览器/会话，会产生未封装的 `final-1.mp4`（`moov atom not found`）。
  - Pexels 素材依赖网络与缓存，关键词质量直接决定成片观感。
  - 当前非 git 仓库；若后续 `git init`，必须确认 `.gitignore` 是否忽略 `config.toml`、`.env`、`storage/` 敏感/大文件。
- 测试缺口：
  - `ruff` 当前有 1 个 F401（`test/services/test_magpie_tts.py:3`）。
  - 缺 `_RUNTIME_CONFIG_SECTIONS` 完整性回归测试。
  - 缺 WebUI provider 推断与 `magpie-tts` 下拉菜单/字段显示的 characterization test。
  - 缺 `config.magpie_tts` 保存/加载回归测试。
  - 缺“生成中任务被提前结束时不得宣称成功”的验证约定。
  - 未跑全量 pytest；本期只用 targeted tests 作为可复现验收。

## 三种策略

| 方案 | 做法 | 优点 | 代价 | 结论 |
|---|---|---|---|---|
| A 重写 | 重写 WebUI/任务流水线为新的清晰模块 | 长期结构最干净 | 高风险、高成本、会破坏现有可用链路 | 不做 |
| B 重构 | 保持主链路，抽出可测边界，补 characterization tests 与验证说明 | 风险受控，能直接固化已验证能力 | 仍需逐票推进 | 推荐主路径 |
| C 包一层 | 在现有配置/TTS/WebUI 外加薄适配层或测试壳 | 最快、最低改动 | 技术债仍在，可能掩盖巨型文件问题 | 可作为首批低风险落点 |

结论：以 **B（重构）** 为主、**C（包一层）** 用于首批低风险测试与验证说明；不做 A。

## 首批 characterization tests 的位置

- `test/services/test_magpie_tts.py`
  - 保留并扩展：voice helpers、tts dispatch、request payload、output normalization。
  - 批准后先删除未使用 `os` 导入，使 ruff 通过。
- `test/services/test_webui_tts_settings.py`
  - 新增：`_RUNTIME_CONFIG_SECTIONS` 包含 `magpie_tts`。
  - 新增：WebUI 配置保存/加载不丢失 `magpie_tts`。
- `test/services/test_webui_voice_preview.py`
  - 新增：`magpie:<voice>` provider 推断、voice list 显示逻辑。
- 可选新增：`test/services/test_webui_generation_finalization.py`
  - 验证只有 ffprobe 可解析的 `final-1.mp4` 才能被标为成功；本批可先写清单，不强制落盘。

## 设计

> 复杂度超过阈值：多模块 + UI + 外部 API，因此必填设计。

### 方案对比

| 方案 | 做法 | 优点 | 代价 | 结论 |
|---|---|---|---|---|
| 规格先行 | 只写 SPEC，所有脚手架等批准 | 完全符合 Gate 0，风险最低 | 用户短期看不到 AGENTS/Ticket | 本次采用 |
| 规格 + 直接脚手架 | 写完 SPEC 同时生成 AGENTS/Ticket/git init | 看起来快 | 违反 MUST STOP，澄清会被误当批准 | 禁止 |
| guard/doctor 替代 | 只体检不写规格 | 更安全但无法固化范围 | 不满足用户 init 请求 | 备用 |

### 模块 / 数据流图

见「现状地图 / 数据流」。本期不改变生产数据流，只给它加验证与回归边界。

### UI 线框 / 路由（有 UI 时）

- UI 技能：`none`  
  理由：本期不为视觉改造服务，只验证现有 Streamlit WebUI 的配置与出片链路；若后续做视觉重设计，必须重新按决策树选择 `unslop` 或相应技能并获批准。
- 设计方向：existing-first + evidence-driven + no-redesign
- 设计 token：N/A（不改视觉）
- 页面 / 路由：`http://127.0.0.1:8501/`
- 主流程：
  1. 输入主题：`人工智能如何帮普通人省时间`
  2. 点击“点击使用AI生成视频文案和关键词”
  3. 确认配音服务为 `Magpie TTS`、声音为 `alloy`、Base URL 为 `http://127.0.0.1:3425/v1`、模型为 `auto/glm-5.3`
  4. 点击“生成视频”
  5. 在“任务管理”确认任务到 100%
  6. 检查 `storage/tasks/<task_id>/final-1.mp4` 的 ffprobe 输出与抽帧
- 关键状态：
  - 空：未填主题/文案时只允许生成文案或显示估算提示
  - 加载：显示“正在生成视频，请稍候...”和进度
  - 错误：`KeyError: 'magpie_tts'` 不得出现；任何 TTS/API 错误必须显示具体错误
  - 成功：任务管理显示 100%，视频可播放，ffprobe 可解析
- 明确不做（anti-slop）：不改配色、不加渐变、不做新图标体系、不重排页面结构

### 接口契约

- 外部 API：
  - Magpie LLM：OpenAI-compatible `/v1/chat/completions`，base URL `http://127.0.0.1:3425/v1`，模型 `auto/glm-5.3`，复用 `oneapi` provider 字段。
  - Magpie TTS：OpenAI-compatible `/v1/audio/speech`，payload 含 `model` / `voice` / `input` / `speed`；返回音频字节；adapter 转为 mp3 并生成字幕时间轴。
  - Pexels：按英文关键词搜索并下载视频素材。
- 内部模块边界：
  - `config.magpie_tts` → `voice.get_magpie_tts_config()` → `magpie_tts()`
  - `voice_name.startswith("magpie:")` → TTS dispatcher → `magpie_tts()`
  - `_RUNTIME_CONFIG_SECTIONS["magpie_tts"]` → WebUI 设置保存/加载
  - `sub_maker` → `generate_subtitle()` → `subtitle.srt`
- 错误与降级：
  - Edge TTS 403 → 使用 Magpie TTS，不把 Edge 403 误判为视频项目不可用。
  - Magpie TTS 返回空/小体积音频 → adapter 重试 3 次后失败。
  - 任务未完成 → 不得把 `final-1.mp4` 当成功产物；用 ffprobe 作为最终裁判。
  - Magpie 图像/视频接口不可用 → 素材继续走 Pexels。

### `docs/verify.md` 草案（未落盘；批准后创建）

```markdown
# 验证 MoneyPrinterTurbo

1. 静态检查
.venv/Scripts/python.exe -m ruff check app/services/voice.py app/config/config.py webui/Main.py test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py

2. 测试
.venv/Scripts/python.exe -m pytest -q test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py
成功输出：24 passed in 21.73s（当前实测）

3. 真实运行
webui.bat
浏览器打开 http://127.0.0.1:8501/
主题填：人工智能如何帮普通人省时间
点击“使用AI生成视频文案和关键词” → 点击“生成视频” → 任务管理等到 100%

4. 成功输出
ffprobe -v error -show_entries format=duration,size:stream=index,codec_name,codec_type,width,height,r_frame_rate,avg_frame_rate -of json storage/tasks/<task_id>/final-1.mp4
参考成功样本：abc628b4-e509-494f-9c86-71500749ed12，1080x1920，H.264/AAC，55.8s，14248184 bytes
抽帧：storage/ego_webui_final_frame_20s.png
```

## 技术决策

| 项 | 选择 | 理由 | 备选 / 何时重评 |
|---|---|---|---|
| 语言 / 运行时 | Python >=3.11，`.venv` | 项目已有锁定依赖与虚拟环境 | 若迁移 Python 版本需重跑全量测试 |
| 框架 | FastAPI + Streamlit | API 与 WebUI 两条入口已存在 | 不引入新 Web 框架 |
| 数据存储 | 本地文件 + 可选 Redis | 任务产物在 `storage/tasks/<id>`，状态可内存/Redis | 只有并发/持久化需求明确时才引入数据库 |
| 配置 | `config.toml` / `config.example.toml` / runtime config | 现有项目约定 | 密钥迁移到 env 需单独批准 |
| 验证 | pytest + ruff + ffprobe + WebUI 浏览器 | 已有工具链，证据可复现 | 全量 pytest/覆盖率待后续 ticket |
| UI 技能 | none | 本期不改造视觉 | 视觉重改时改 `unslop` 并批准 |

## 风险与未知

- 风险：
  - 当前 ruff 失败会阻塞“文档 + 验证命令可复现”的完整验收。
  - WebUI 巨型文件容易再次漏注册配置段。
  - 任务完成判定若只看页面进度而不做 ffprobe，会把未封装文件误当成功。
  - 配置中明文密钥和未初始化 git 仓库组合有提交泄密风险。
- 未知：
  - 全量 pytest 是否通过（本规格段未跑）。
  - `config.toml` 是否已被 `.gitignore` 忽略（当前非 git 仓库，需批准后确认）。
  - WebUI runtime config 中显示的默认值与 config.toml 中已有验证值不完全一致，是否会影响普通用户首次启动。
  - Magpie TTS 在不同文本/语言下时长估算是否稳定。
- 先验证什么：
  - `_RUNTIME_CONFIG_SECTIONS` 回归测试。
  - `config.magpie_tts` 保存/加载测试。
  - ruff F401 修复后重新跑 targeted checks。
  - 成功视频的 ffprobe + 抽帧证据。

## 批准记录

- 用户明确说「开始 / 批准」的原话：「批准，继续」
- 批准时间：2026-12-01
- 批准范围：Magpie/WebUI 治理骨架脚手架段（治理文件、验证说明、首批 Ticket、语言基线、harness config、git init 与首个提交）。
