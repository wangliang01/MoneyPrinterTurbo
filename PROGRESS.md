# 进度看板

> 规则：Pending ≤ 15；一个 Ticket 一个提交；做完立刻更新。
> Last updated: 2026-12-01 00:00
> Mode: implement

## 冷启动摘要（新会话先读这里）
- 项目：MoneyPrinterTurbo，本地短视频生成项目（LLM + TTS + 素材 + 字幕 + FFmpeg）。
- 当前状态：WebUI 已实测能生成完整视频；Agent Harness legacy 骨架已落盘；T-001/T-002 待实现。
- 启动：`.\webui.bat`（默认 `http://127.0.0.1:8501/`）
- 上次验证：`.venv/Scripts/python.exe -m pytest -q test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py` → `24 passed in 21.73s`（2026-12-01）
- 最近决策：legacy 路径；以重构为主、包一层为辅；`UI 技能：none`；见 `SPEC.md`。
- 下一步：按 T-001 → T-002 顺序完成，之后按 `docs/verify.md` 跑全量验证。
- 未决问题：全量 pytest 未跑；crapper/dryer/mutator 未安装，本批不自动安装。

## 当前迭代
Magpie/WebUI 治理骨架：把已验证能力固化为可复现的命令、测试和红线。

## 进行中
| ID | 任务 | 开始时间 |
|---|---|---|
| | | |

## 待办（按依赖排序）
| ID | 任务 | 依赖 | 预估轮数 |
|---|---|---|---|
| T-001 | 让 Magpie/WebUI 目标检查全绿 | - | 3 |
| T-002 | 为 WebUI 新增配置段注册与 Magpie 配置保存补回归测试 | T-001 | 5 |

## 已完成
| ID | 任务 | 提交 | 验证证据 |
|---|---|---|---|
| INIT | legacy init 规格段 + 脚手架段 | 未提交 | `SPEC.md` 已写；targeted pytest 24 passed；ruff 发现 1 个 F401 |

## 阻塞 / 待决策
| 问题 | 冲突双方 / 来源 | 选项 | 需要谁决定 | 影响范围 |
|---|---|---|---|---|
| 质量工具 crapper/dryer/mutator 不可用 | `docs/verify.md` 要求 vs 环境未安装 | 1) 本批跳过并记录；2) 用户批准安装 | 用户 | 仅质量工具结论，不影响 pytest/ruff/ffprobe |
| 全量 pytest 未跑 | 规格段只做 targeted 验证 | 1) 本批保持 targeted；2) 追加全量验证 ticket | 用户 | 可能影响未覆盖模块的信心 |

> 规范 / 架构 / UI / 质量工具冲突 MUST 停在这里，问用户；选择后写入 SPEC / ADR / docs/standards/。

## 交接
- 上次停在哪：脚手架段已落盘，等待执行 T-001。
- 下一步：T-001 删除未使用导入，跑 lint + targeted pytest。
- 不要重复的尝试 / 已否决的方案：不要回退外部 OneAPI；不要重做视觉；不要把提前结束的 `f186eaea...` 任务当成功样本。
