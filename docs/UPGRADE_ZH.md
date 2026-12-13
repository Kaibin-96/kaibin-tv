# Kaibin TV 3.1 自动更新版

1. 解压 ZIP，复制其中所有文件到原 kaibin-tv 项目（index.html 所在层），覆盖旧文件，保留 `.git`，不要遗漏 `.github`。
2. 在原项目 PowerShell 执行：

```powershell
git add .
git commit -m "Enable hourly catalog updates in Kaibin TV v3.1"
git push
```

3. GitHub Repository → Settings → Pages → Build and deployment → Source 选择 **GitHub Actions**。如果已经这样设置，无需更改。
4. Actions → **Kaibin TV automatic catalog and Pages** → Run workflow → main → Run workflow。若上一次 push 自动触发了相同工作流，可以直接查看运行结果。
5. 不需要设置 `KTV_AUTO_FEEDS=true`；默认开启。如果以前设为 false，请删除或改为 true。
6. 等工作流显示绿色成功状态后访问原网址，Ctrl+F5 刷新，确认左上角 3.1。电影及免费播放页面顶部显示最新官方上传和最近成功同步时间（马来西亚时间）。

## 自动更新行为

- 每小时第 17 分钟计划运行（例如 08:17、09:17、10:17 MYT）。GitHub 可能延迟执行。
- 浏览器打开时刷新资源，使用期间每 30 分钟刷新一次（页面可见且没有打开播放弹窗时）。
- 自动同步六个官方频道公开上传与近期 Wikidata 电影资料；官方上传可能是完整影片、剧集、预告或片段，不保证全片可用。
- 工作流尝试恢复上次缓存；接口失败时保留可用数据，不伪造条目。若缓存被清除且无有效数据，栏目可能为空。
- 公共仓库 60 天没有活动时 GitHub 可能自动关闭定时任务，可在 Actions 重新启用。参见 https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows
- 关闭自动更新：设置仓库变量 `KTV_AUTO_FEEDS=false` 或禁用该 workflow。若要取消公开网站，到 Pages 设置 unpublish。
- 不包含盗版资源、付费频道绕过或保证院线新片免费播放。
