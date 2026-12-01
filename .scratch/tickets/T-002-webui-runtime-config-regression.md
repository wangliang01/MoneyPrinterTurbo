# [T-002] 为 WebUI 新增配置段注册与 Magpie 配置保存补回归测试

- **Status**: Pending
- **Depends On**: T-001
- **风险等级**: L1（普通任务；少量测试文件，有自动测试）
- **语言基线**: `docs/standards/python.md`
- **不确定点 / 需人工复核**: 需要确认现有 WebUI 测试是否已有等价 helper 可复用，避免重复搭 Streamlit 运行环境。
- **对应 SPEC**: AC-5, AC-6
- **预估轮数**: 5
- **预估 diff 行数**: < 200
- **Target Files**:
  - `test/services/test_webui_tts_settings.py`
  - `test/services/test_webui_voice_preview.py`

## 要解决的问题
WebUI 曾因新增 `magpie_tts` 配置段未登记到 `_RUNTIME_CONFIG_SECTIONS` 而报 `KeyError: 'magpie_tts'`，当前只有人工验证，没有回归测试。需要把该坑固化成测试。

## 范围
- 做：
  - 测试 `_RUNTIME_CONFIG_SECTIONS` 包含 `magpie_tts`。
  - 测试 `magpie:<voice>` 的 provider 推断与 voice list 显示逻辑。
  - 测试 `config.magpie_tts` 保存/加载不丢失。
- 不做：
  - 不改 `webui/Main.py` 的生产逻辑（除非测试暴露新 bug，则 STOP 另开 ticket）。
  - 不跑全量 pytest。
  - 不改 UI 视觉。

## Stop conditions（遇到就停，不要硬做）
- 测试暴露新的生产 bug，需要改 `webui/Main.py` 或 `app/config/config.py`。
- diff 预计超过 200 行。
- 需要安装新依赖或改外部接口。
- 测试无法稳定复现 Streamlit 行为。

## 验收标准（必须可执行）
- [ ] AC-1：新增测试在修复后的代码上通过。
- [ ] AC-2：临时移除 `_RUNTIME_CONFIG_SECTIONS["magpie_tts"]` 时，新增测试应失败（red-green 证据）。
- [ ] AC-3：targeted pytest 全绿，命令与 `docs/verify.md` 一致。

## 验证方式
```bash
cd C:/Users/mike.wang.ext/MoneyPrinterTurbo
.venv/Scripts/python.exe -m pytest -q test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py
.venv/Scripts/python.exe -m ruff check app/services/voice.py app/config/config.py webui/Main.py test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py
```

## 完成记录
- 提交：
- 证据（输出 / 截图 / 响应）：

## 裁判记录
| AC | 判定（达成 / 未达成 / 无法验证） | 证据 |
|---|---|---|
| AC-1 | | |
| AC-2 | | |
| AC-3 | | |
