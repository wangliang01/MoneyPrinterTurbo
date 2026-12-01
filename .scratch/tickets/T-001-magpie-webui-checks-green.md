# [T-001] 让 Magpie/WebUI 目标检查全绿

- **Status**: Pending
- **Depends On**: 无
- **风险等级**: L0（微任务；只移除未使用导入，不改行为）
- **语言基线**: `docs/standards/python.md`
- **不确定点 / 需人工复核**: 无
- **对应 SPEC**: AC-2, AC-3
- **预估轮数**: 3
- **预估 diff 行数**: < 10
- **Target Files**:
  - `test/services/test_magpie_tts.py`

## 要解决的问题
当前 targeted ruff 因 `test/services/test_magpie_tts.py:3` 的未使用 `os` 导入失败，导致 `docs/verify.md` 中的验证命令不能全绿。

## 范围
- 做：删除未使用 `import os`。
- 不做：不改测试断言；不改生产代码；不新增依赖。

## Stop conditions（遇到就停，不要硬做）
- ruff 出现除 F401 之外的新错误。
- pytest 因删除导入之外的理由失败。
- 需要改 Target Files 之外的文件。

## 验收标准（必须可执行）
- [ ] AC-1：ruff 命令输出 `All checks passed!`
- [ ] AC-2：targeted pytest 仍输出 `24 passed`

## 验证方式
```bash
cd C:/Users/mike.wang.ext/MoneyPrinterTurbo
.venv/Scripts/python.exe -m ruff check app/services/voice.py app/config/config.py webui/Main.py test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py
.venv/Scripts/python.exe -m pytest -q test/services/test_magpie_tts.py test/services/test_webui_tts_settings.py test/services/test_webui_voice_preview.py
```

## 完成记录
- 提交：
- 证据（输出 / 截图 / 响应）：

## 裁判记录
| AC | 判定（达成 / 未达成 / 无法验证） | 证据 |
|---|---|---|
| AC-1 | | |
| AC-2 | | |
