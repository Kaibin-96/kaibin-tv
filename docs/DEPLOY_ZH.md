# Kaibin TV：GitHub Pages 免费部署

使用一个独立的新 Repository，不要覆盖之前的 `klang-valley-after-dark` 游戏。

1. 将 `KaibinTV_GitHub_Source.zip` 解压。进入包含 `index.html`、`assets`、`.github` 和 `README.md` 的文件夹。
2. 登录 GitHub，创建 Public repository，名称 `kaibin-tv`。不要勾选额外 README、.gitignore 或 license（源代码许可由你决定）。
3. 在 Windows 解压后的文件夹空白处右键 Open in Terminal，执行：

```powershell
git init
git add .
git commit -m "Initial release: Kaibin TV v1.0.0"
git branch -M main
git remote add origin https://github.com/Kaibin-96/kaibin-tv.git
git push -u origin main
```

如果 repository 名称或账号不同，请修改 URL。若出现 authentication failed，通过 Git Credential Manager 的浏览器登录授权。不要将密码或 Token 发到聊天或提交到仓库。

4. GitHub → Settings → Pages → Source: Deploy from a branch → Branch: main / (root) → Save。
5. 部署成功后，预计网址为 `https://kaibin-96.github.io/kaibin-tv/`，以 Pages 实际显示为准。
6. About 齿轮 → Website 填入部署成功后的 URL。Topics: `streaming-directory`, `pwa`, `tvmaze`, `tmdb`, `malaysia`, `javascript`, `github-pages`。
7. 免费的公开 GitHub Pages 不需要你租服务器。外部订阅（例如 Astro）仍按各平台规则收费。TMDB 非商业使用需遵守其条款。若不想公开网站，在 Pages 中 Unpublish site。

## 日常更新

```powershell
git add .
git commit -m "Update Kaibin TV"
git push
```

日常影视元数据通过 API 获取，不需要每天修改代码。直播目录是人工维护的，遇到官网变化要更新 `assets/data.js`。如需自动同步账号、服务器存储或共同使用 TMDB 密钥，应另建后端，不要把 API key 写入公开仓库。
