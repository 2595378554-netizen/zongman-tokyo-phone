# 角色头像目录（avatars）

将角色图片按**精确角色名**直接放在本目录下，例如：
- `凝光.webp`
- `星见雅.webp`
- `雷电影.webp`
- `霞之丘诗羽.webp`

推荐规格：
- 比例：**3:4 竖版半身像/胸像**（人脸居中偏上，15%~60% 区域）
- 分辨率：`300×400 px`（或 `360×480 px`）
- 格式：`.webp`（优先）、`.jpg` 或 `.png`

放入后在仓库根目录运行 `python build_tokyo_phone.py`，脚本会自动扫描本目录并更新 `manifest.json` 与 `dist/tokyo_phone.bundle.js`。
