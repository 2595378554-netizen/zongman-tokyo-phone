# 综漫东京2050 · 龙脉密约手机（SillyTavern 酒馆助手扩展）

为《综漫东京2050 × 隐性媚华思潮》SillyTavern 角色卡定制的悬浮终端手机与状态引擎（v3.5）。

## 快速使用（在线自动更新版）
1. 在 SillyTavern 的 **酒馆助手（TavernHelper）** 中导入：
   - **[dist/酒馆助手脚本-综漫东京·龙脉手机-在线版.json](dist/酒馆助手脚本-综漫东京·龙脉手机-在线版.json)**（仅 ~3 KB 壳脚本，采用**本地缓存 0 延迟秒开 + 后台静默更新**策略：首次联网缓存后，哪怕断网也不卡启动；后台自动通过 `cdn.jsdelivr.net` → `fastly.jsdelivr.net` → `gcore.jsdelivr.net` → `testingcf.jsdelivr.net` → `raw.githubusercontent.com` 5 路 CDN 检查新版并在下次刷新生效）。
2. 在角色卡世界书中导入（仅需导入一次）：
   - **[dist/世界书条目-综漫东京·龙脉手机系统.json](dist/世界书条目-综漫东京·龙脉手机系统.json)**
3. 在 SillyTavern 的 **扩展 → 正则（Regex）** 中点击「导入正则」，进入 **[regex/](regex/)** 目录全选（`Ctrl+A`）导入全部 6 条专用正则（其中 `01` 在正文显示手机结算出的本回合变化、`02` 裁掉 4 楼以前旧状态更新为**核心必装**，`03`～`06` 为约会结算卡、隐藏任务卡、里程碑突破卡与盲盒抽取防剧透）。

## 角色头像与立绘
1. 将 `300×400` 的 WebP 头像放入 `avatars/`，将保留原构图的 WebP 立绘放入 `portraits/`。两种图片都按精确角色名命名，例如 `星见雅.webp`。
2. 建议先在当前分支提交图片，再运行构建命令。构建会把头像和立绘的五个下载地址锁定到最近一次改图的提交，避免测试版误读正式版素材。图片还未提交时，dev 分支构建暂用 `@dev`，提交后重新构建即可锁定版本。
   ```bash
   python build_tokyo_phone.py
   ```
3. 发布后，预约墙和单人下单页优先显示立绘，聊天和档案显示头像。立绘加载失败时回退到头像。
## 开发与本地测试流程（不污染线上玩家）
在线版壳脚本固定拉取本仓库 `@main` 分支的 `dist/tokyo_phone.bundle.js`。开发新功能或新小游戏时请按以下节奏推进，确保线上玩家始终使用稳定版：

1. **本地开发与自动化校验**：修改模块化源码（`tokyo_data.py` / `phone_css.py` / `phone_ui.py` / `phone_regex.py` / `build_tokyo_phone.py` / `phone_salon_fx.js` / `phone_ddz.js` / `phone_bj.js`）后运行 `python build_tokyo_phone.py` 构建，此时**暂不推送 `origin/main`**。
2. **本地实机测试（零线上影响）**：
   - 在 SillyTavern 中临时关闭在线版脚本，改用本地刚构建生成的离线版 JSON（`dist/酒馆助手脚本-综漫东京·龙脉手机-离线版.json`）实机体验排版、动效、账本与独立 API 联动；
   - 若需在手机/平板等跨设备端在线联调，可切出独立 `dev` 分支推送测试，并临时将个人测试壳脚本中的 `@main` 改为 `@dev`。
3. **验收后正式发布**：确认测试无误后，再合并/推送到 `origin/main` 并刷新 jsDelivr 缓存（`https://purge.jsdelivr.net/gh/2595378554-netizen/zongman-tokyo-phone@main/dist/tokyo_phone.bundle.js`），在线玩家下次刷新页面即可自动获取新版。

## 仓库目录
- `tokyo_data.py` / `phone_css.py` / `phone_ui.py` / `phone_regex.py` / `build_tokyo_phone.py`：模块化源码与构建脚本
- `regex/`：6 条 SillyTavern 专用正则脚本（本回合变化、旧状态裁剪、约会结算卡、隐藏任务卡、里程碑突破卡、盲盒抽取封存）
- `dist/tokyo_phone.bundle.js`：在线版加载的完整构建脚本
- `dist/`：在线版壳脚本、手机 bundle 与世界书条目
- `avatars/`、`portraits/`：角色头像、立绘、第二形态图片及构建生成的 `manifest.json`
- `角色头像搜图清单与提示词.txt`：136 位角色精确文件名与搜图规格清单
