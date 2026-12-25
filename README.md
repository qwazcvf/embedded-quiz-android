# 嵌入式选择 Android（WebView 离线版）

把同一份刷题页面封装成 Android 原生 WebView 应用。桌面名称“嵌入式选择”，图标使用与电脑“工具软件 → Science Type”一致的红 sigma 图标。

## 功能

- 离线题库 238 题，左滑下一题、右滑上一题，严格 64px 阈值。
- 跟手拖动 + 滑出/滑入两段式翻页动画，按钮/键盘翻页共用。
- 日间/夜间主题：夜间纯黑背景、白字、深色卡片；同步切换 Android 状态栏和导航栏图标颜色。
- 答题卡内“重置记录”：当前章节、只重做错题、全库清空，二次确认并保留收藏/主题/随机设置。
- 原生 `SharedPreferences` 保存答题状态；原生 JS Bridge 把页面的同步 `localStorage` API 落到本地存储。
- WebView 保留默认触摸处理，不设置消费事件的 `OnTouchListener`；`touch-action: pan-y` 保留纵向滚动与横向 JS 手势。

## 构建

GitHub Actions 在 `ubuntu-latest` 上使用 JDK 17、Gradle 8.7、AGP 8.6.1、Android SDK 35 构建：

```bash
gradle --no-daemon assembleRelease
```

发布 APK 使用仓库内固定签名密钥 `keystore/embedded-quiz-release.jks` 签名，因此后续版本可以直接覆盖安装并保留答题记录。该密钥只用于这个个人离线刷题应用。

- Application ID：`com.qwazc.embeddedquiz`
- 版本：`1.0.0 (1)`
- minSdk：24（Android 7.0）
- targetSdk：34
- compileSdk：35
- 架构：通用 APK（无原生 ABI 依赖）

## 页面来源

`Web/index.html` 与 iOS 版保持同一份页面；Gradle 的 `syncQuizAsset` 任务会在构建前把它复制到生成的 assets 目录，APK 验证步骤会用 `cmp` 确认 APK 内页面与源文件完全一致。
