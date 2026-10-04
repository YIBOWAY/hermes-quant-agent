# DH4 /desk-preview

- TS: 2026-08-18 06:27:20 +0800
- URL: http://127.0.0.1:3001/desk-preview
- Viewport: 1440x900

## Boundary
- StaticText「预览数据 · 非真实账户」
- Footer「预览数据 · 模拟账控制室剧本 · 不当今日效果」
- `live_trading=false · kill_switch=true（冻实盘）`
- Source grep: desk-preview 目录无 `fetch(` / `apiPost` / `remote-hang`

## Fake hang
- Clicked header button「挂上」(uid 34_58)
- status live region:「预览态 · 挂上未接线：正式版这里打开挂上确认，必须绑候选 digest。」
- No POST / hang_candidate / book change
