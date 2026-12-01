# Python 语言基线

> 这是项目自己的语言约定与证据，不是行业最佳实践大全。没有依据的字段写 `TODO` / `missing`，不要编。
> 状态：`team-draft`

## 基本约束

- 语言版本：`>=3.11`（来自 `pyproject.toml`）
- 构建工具：hatchling（来自 `pyproject.toml`）
- 包管理器：uv（来自 `uv.lock`、`webui.bat` / `webui.sh` 提示）
- 格式化工具：`TODO`（未发现项目级配置）
- Lint / 类型检查：`ruff==0.15.21`（来自 `pyproject.toml`）；独立类型检查器 `missing`
- 测试命令：`.venv/Scripts/python.exe -m pytest -q test`（来自 `test/README.md`）
- 目录 / 包约定：`app/` 服务与控制器，`webui/` Streamlit UI，`test/` pytest，`docs/` 文档，`resource/` 资源，`storage/` 运行时产物

## 代码约定

- 错误处理：服务层多用 `logger` + 显式异常；WebUI 必须展示明确错误，不得吞掉配置错误。
- 依赖策略：主依赖收敛到 `pyproject.toml`，锁文件 `uv.lock`；新增依赖需明确同意。
- 禁止模式：不用 `any` / `# type: ignore` 绕过错误；不为过测试放宽测试；不提交 `config.toml` / `.env` / 凭据。
- 命名 / 导入约定：WebUI 需先把项目根目录加入 `sys.path`，`webui/Main.py` 的 E402 已在 ruff 配置中豁免。

## 证据

- 官方依据：`pyproject.toml`、`uv.lock`、`test/README.md`
- 参考实现：项目现有 `test/services/*` 测试与 `app/services/*` 服务代码
- 当前不确定点：格式化工具与独立类型检查器未配置；全量 pytest 未跑。
- 需要人工复核的代码：`webui/Main.py`（6181 行）、`app/services/voice.py`（2439 行）、`app/services/task.py`（1548 行）。

## 验证

```bash
# 格式化
TODO: 项目未配置

# lint / typecheck
.venv/Scripts/python.exe -m ruff check app test webui

# 测试
.venv/Scripts/python.exe -m pytest -q test
```

- 复核人：待复核
- 复核日期：2026-12-01
