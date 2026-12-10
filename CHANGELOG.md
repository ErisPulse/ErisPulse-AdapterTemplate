# 更新日志

记录发布状态之间的净差异，不记录开发过程。

## 0.1.0

- 适配器脚手架：`PlatformAdapter(BaseAdapter)` 骨架（ConfigClass / I18nClass / Send / Request / Api / 生命周期）与 `PlatformAdapterConverter(BaseConverter)` 事件转换，经 entry-points 组 `erispulse.adapter` 注册
- 五语言 README（en / zh-CN / zh-TW / ja / ru）与规则式 AGENTS.md
- 离线单元测试与 lint + test + build 门禁（Python 3.10 / 3.12 / 3.13）