# Changelog

本项目遵循 [Semantic Versioning](https://semver.org/lang/zh-CN/)。

## [v1.1.1] - 2026-12-20

紧急修复翻译接口整体瘫痪：有道演示 aidemo 接口下线（返回 401 not login），MyMemory 匿名端被限流，auto 翻译源链全部不可用。

- auto 翻译源链由 `[youdao-demo, mymemory]` 改为 `[google, youdao-demo, mymemory]`
- Google 免密钥端点（`translate.googleapis.com/translate_a/single`）不再强制要求代理，直连或代理都自动可用
- Google 接口自身超时提到 12 秒（比 MyMemory 的 6 秒更稳），失败后自动下一个源

## [v1.1.0] - 2026-12-20

稳定性修复：解决「图标能出来、译文不弹、进程和托盘还在」的静默失效。

- 消息泵逐条隔离异常并保证重排，接管 Tkinter 回调异常写入 `app.log`
- 钩子回调不再调用 Tk 接口，窗口矩形改由主线程缓存，避免钩子回调超时被系统摘除
- 新增钩子看门狗：监听线程退出或长时间零事件时自动重建鼠标监听并记日志
- 单实例命中改为弹窗提示，区分「已在运行」与「建锁失败」，不再静默退出
- 整轮翻译增加总时限（`behavior.translate_timeout`，默认 30 秒），超时给出明确提示；取消后不再等待在途请求
- 启动期依赖导入失败写 `startup.log` 并弹窗；补齐托盘线程、消息泵异常、翻译耗时等关键日志
- CI：功能分支 push 与 `workflow_dispatch` 触发打包，非 tag 构建上传 Windows artifact（tag 发布流程不变）
- 测试：新增消息泵异常隔离用例（不依赖 Tk）

## [v1.0.0] - 2026-11-06

首个公开版本。

- 拖选即译：鼠标拖选英文，悬停「译」图标出译文，选区右下方跟随
- 中英混排只译英文段，纯中文免打扰；长文本自动分块并发翻译
- 免密钥翻译源：有道演示接口 + MyMemory 兜底，自动降级与限流重试
- 双语对照（可开关）、英文朗读（Windows 自带语音）
- 截图 OCR 翻译（RapidOCR 优先，回退 Windows 自带 OCR）
- 5 套主题（配色 + 字体 + 动效），选中即生效：午夜蓝 / 曜石金 / 极光青 / 磨砂紫 / 樱雾白
- 系统托盘常驻、单实例、开机自启、快捷键自定义
- 无控制台静默运行（自动隐藏双击 .py 产生的黑窗口）
