# 综漫东京2050 · 龙脉密约手机（SillyTavern 酒馆助手扩展）

为《综漫东京2050 × 隐性媚华思潮》SillyTavern 角色卡定制的悬浮终端手机与状态引擎（v3.5）。

## 快速使用（推荐：在线自动更新版）
1. 在 SillyTavern 的 **酒馆助手（TavernHelper）** 中导入：
   - **[dist/酒馆助手脚本-综漫东京·龙脉手机-在线版.json](dist/酒馆助手脚本-综漫东京·龙脉手机-在线版.json)**（仅 ~3 KB 壳脚本，采用**本地缓存 0 延迟秒开 + 后台静默更新**策略：首次联网缓存后，哪怕断网也不卡启动；后台自动通过 `cdn.jsdelivr.net` → `fastly.jsdelivr.net` → `gcore.jsdelivr.net` → `testingcf.jsdelivr.net` → `raw.githubusercontent.com` 5 路 CDN 检查新版并在下次刷新生效）。
2. 在角色卡世界书中导入（仅需导入一次）：
   - **[dist/世界书条目-综漫东京·龙脉手机系统.json](dist/世界书条目-综漫东京·龙脉手机系统.json)**
3. 如需完全离线使用，可改为导入 [dist/酒馆助手脚本-综漫东京·龙脉手机-离线版.json](dist/酒馆助手脚本-综漫东京·龙脉手机-离线版.json)。

## 角色头像放入方式
1. 将 3:4 竖版角色头像（推荐 `300×400` `.webp`，按精确角色名命名，如 `星见雅.webp`、`凝光.webp`）放入 `avatars/` 目录。
2. 运行构建命令自动扫描头像清单并重新打包：
   ```bash
   python build_tokyo_phone.py
   ```
3. 推送到 GitHub 后，所有已匹配角色会自动在预约墙、下单页、聊天私聊/群聊/朋友圈与档案中显示头像，未匹配的角色自动保持彩色首字头像。

## 仓库目录
- `tokyo_data.py` / `phone_css.py` / `phone_ui.py` / `build_tokyo_phone.py`：模块化源码与构建脚本
- `dist/tokyo_phone.bundle.js`：在线版加载的完整构建脚本
- `dist/`：在线版壳脚本、离线单文件版脚本与世界书条目
- `avatars/`：137 位角色头像目录与自动生成的 `manifest.json`
- `角色头像搜图清单与提示词.txt`：137 位角色精确文件名与搜图规格清单
