# ErisPulse-AdapterTemplate 开发事项

你必须遵守以下规则：

## 协议与兼容
- 1. 适配器经入口点组 `erispulse.adapter` 注册，值为 `包模块:适配器类`；注册名即 `sdk.adapter.get()` 参数
- 2. 事件/动作/消息段遵循 OneBot12 基线；ErisPulse 共享扩展与平台扩展分层标注，规范见 SDK `docs/zh-CN/standards/`
- 3. 平台扩展字段随适配器版本发布定义（名称、类型、语义、必填条件、不支持行为），写入 `platform-features.md`，不得让消费者读源码猜测
- 4. 兼容优先：旧方法签名、旧账户参数、失败响应透传不得破坏；既有字段语义变更须走配置开关+迁移说明
- 5. 框架为软依赖：`dependencies` 不声明 ErisPulse 硬依赖，运行时版本检测；用到新 API 时注明最低版本

## 代码与测试
- 6. 结构固定：`Core.py`（BaseAdapter 子类，嵌套 ConfigClass/I18nClass/Send/Request/Api）+ `Converter.py`（BaseConverter 子类）
- 7. 公共方法完整 docstring（:param/:return/:raises）与类型标注；注释只写客观事实，不写设计缘由与历史叙事
- 8. 修 bug 先有红测试；测试离线运行，禁止真实网络请求与读取用户 config；异常路径与正常路径同等对待
- 9. 手工验证脚本入 `tests/manual/`，conftest `collect_ignore` 排除
- 10. 行为参数（超时/重试/冷却）集中定义，不散落硬编码
- 11. 用法示例只走 sdk 门面与 `adapter.Api`，不展示绕过抽象的直接 import
- 12. 提交前通过 `ruff check .` 与 `pytest`（与 CI 门禁一致）

## 文档与发布
- 13. 用户可感知变更更新 CHANGELOG.md（净差异，不记过程）；版本号三处一致：pyproject.toml、包内 `__version__`、CHANGELOG
- 14. README 分语言（英 README.md + 中 README.zh-CN.md + 繁中/日/俄），简洁事实式；发布走 GitHub Release 触发 PyPI

## 提交信息
- 15. 一行主题：Conventional Commits 类型前缀 + 中文概述；禁括号副标题、禁过程状态注记；细节归 CHANGELOG