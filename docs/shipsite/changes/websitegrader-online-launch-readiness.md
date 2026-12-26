# WebsiteGrader 原样上线实施报告

## 1. 目标与结论

本次任务仅形成供下一计划使用的实施报告，不修改站点源码、定价、付款链路或 Cloudflare Pages 运行配置。

**生产地址：<https://websitegrader.online>**。仓库中的 `README.md` 已将该地址标记为 Live，并将 `https://websitegrader.pages.dev` 标记为 preview；`site/index.html`、`site/pricing/index.html` 和 `site/functions/_lib/pay.js` 中的 canonical、成功回跳地址与 Waffo webhook 地址也都使用生产域名。

**仓库改动结论：当前源码无需为“按仓库原样上线”修改。** `site/` 已经是可直接交给 Cloudflare Pages 的静态站点与 Pages Functions 源码，`site/wrangler.toml` 已声明 `pages_build_output_dir = "."`。因此，Cloudflare Pages 项目应以 `site/` 为根目录、以 `site/` 内的现有入口作为构建/输出根目录进行预览；不要以仓库根目录作为 Pages 输出目录，否则会漏掉站点根页面和 Pages Functions 的相对布局。

本报告是仓库事实核对，不是预览或上线结果证明。预览构建、运行时检查及其结果应由后续运行时生成并记录；合并与上线必须保留为 **Alexander 在 Studio 中亲自确认** 的操作。本报告不声称预览、检查、合并或上线已经完成。

## 2. 分层责任与状态边界

| 层次 | 已核对内容 | 当前状态与责任边界 |
| --- | --- | --- |
| 仓库代码 | 生产域名、Cloudflare Pages 配置、页面入口、定价展示和 Waffo checkout API 链路 | 本轮只读核对；没有改动站点源码。当前仓库可直接作为 Cloudflare Pages 预览源。 |
| 运行时预览/检查 | 从仓库构建可访问预览，执行上线检查并记录实际结果 | 尚未在本报告中宣称执行或通过；应由后续运行时生成预览并记录结果。不得把仓库静态核对等同于运行时检查通过。 |
| Studio 操作 | 审核变更、合并、发布生产、绑定或切换自定义域名 | 必须由 Alexander 本人在 Studio 中亲自确认；不得由 Agent 或报告代替。不得宣称已经合并、部署或上线。 |

## 3. Cloudflare Pages 配置与构建入口

### 3.1 已有配置

- `site/wrangler.toml`：
  - `name = "websitegrader"`
  - `compatibility_date = "2026-12-25"`
  - `pages_build_output_dir = "."`
  - `WAFFO_ENVIRONMENT = "prod"`
  - Pages Functions 所需绑定：`WG_KV` KV namespace 与 `WG_USAGE` Durable Object。
- `README.md`：说明源码位于 `site/`，并记录 Live/preview 地址。
- `site/index.html`、`site/pricing/index.html`：是现有首页与定价页入口。
- `site/functions/api/checkout.js`：把 `POST /api/checkout` 委托给 `waffoCheckout`。
- `site/functions/api/waffo-webhook.js`：把 `POST /api/waffo-webhook` 委托给 `waffoWebhook`。

### 3.2 当前仓库能否直接生成预览

**能。** 仓库已有 Cloudflare Pages 输出目录声明、静态页面、Pages Functions 入口和绑定声明，不需要为预览新增构建脚本或修改业务代码。后续预览应使用以下入口：

1. **Pages 根目录 / 构建输入：** `site/`
2. **构建命令：** 无额外构建命令；直接使用仓库现有静态文件与 `site/functions/`。
3. **输出目录：** `site/`（与 `site/wrangler.toml` 中相对于 `site/` 的 `pages_build_output_dir = "."` 一致）。
4. **Functions 路由：** 保持 `site/functions/api/checkout.js` 与 `site/functions/api/waffo-webhook.js` 的现有目录结构。
5. **预览环境变量与绑定：** 保持 Cloudflare Pages 项目现有环境配置；预览运行时必须确认 `WG_KV`、`WG_USAGE`、Waffo merchant/private key 等生产配置在对应 Pages 环境可用。

`build.py` 不是 Cloudflare Pages 的标准构建入口：它使用本机绝对路径 `~/workspace/websitegrader/site`，会重写生成站点文件并依赖仓库外的 `blog_posts2` 模块。因此不应把它作为 Pages 构建命令，也不应为了预览修改它。

### 3.3 如后续运行时发现必须改仓库，最小实施入口

当前静态核对没有发现必须修改源码的理由。如果后续预览检查暴露出一个明确的配置缺口，只应在下列现有入口做最小改动，并先记录缺口与预期结果：

- `site/wrangler.toml`：仅在确有绑定、兼容性或 Pages 输出目录问题时调整；保持 `WAFFO_ENVIRONMENT = "prod"`，不写入 secret。
- `site/functions/api/checkout.js`：仅在 checkout 路由/导出方式与 Pages Functions 约定不一致时修正；不得改变 tier、金额、收银台跳转或二次确认行为。
- `site/functions/api/waffo-webhook.js`：仅在 webhook 路由/导出方式与 Pages Functions 约定不一致时修正；不得改变支付确认逻辑。
- `site/assets/app.js`：仅在前端调用 `/api/checkout` 的方式与后端响应契约不一致时修正；保持直接取得 Waffo `checkout_url` 后跳转的行为。

若运行时实际缺口不在上述入口，不应在没有证据和扩展写入范围的情况下静默扩大改动范围；应先形成单独任务并明确授权路径。

## 4. 线上地址核对

- **生产地址：<https://websitegrader.online>**。
- `README.md` 明确记录：
  - Live: `https://websitegrader.online`
  - preview: `https://websitegrader.pages.dev`
- `site/index.html` 与 `site/pricing/index.html` 的 canonical、Open Graph URL 均使用 `https://websitegrader.online`。
- `site/functions/_lib/pay.js` 中：
  - `SITE_ORIGIN = "https://websitegrader.online"`
  - 付款成功回跳：`${SITE_ORIGIN}/report/`
  - Waffo webhook：`${SITE_ORIGIN}/api/waffo-webhook`
- `build.py` 中的站点 `BASE` 同样为 `https://websitegrader.online`。

以上是仓库内地址一致性证据，不等于已经验证生产站点、预览站点或域名切换已经完成。

## 5. 定价核对

以下展示与后端 tier 配置一致：

| 方案 | 仓库展示 | `site/functions/_lib/pay.js` 配置 | 核对结果 |
| --- | --- | --- | --- |
| Single-site full report | `$4.90`，一次性 | `single.amount = "4.90"`，`kind = "onetime"` | 一致 |
| Guard | `$9/月` | `guard.amount = "9.00"`，`kind = "subscription"` | 一致 |
| Guard Plus | `$19/月` | `"guard-plus".amount = "19.00"`，`kind = "subscription"` | 一致 |

展示来源：

- `site/index.html` 的首页 Pricing 区块。
- `site/pricing/index.html` 的三张付费方案卡。
- `README.md` 的 Pricing 摘要。
- `site/assets/app.js` 的诊断结果付费 CTA 明确显示 `$4.90` 与 `$9/mo`。
- `site/functions/_lib/pay.js` 的 `TIERS` 是 checkout 请求的金额与商品映射来源。

**定价保持不变。** 本报告不建议、也未实施修改 `$4.90`、`$9/月`、`$19/月`。

## 6. Waffo 直达付款链路

### 6.1 现有链路

1. 首页或定价页按钮调用 `checkout('single')`、`checkout('guard')` 或 `checkout('guard-plus')`。
2. `site/assets/app.js` 发送 `POST /api/checkout`，请求体包含 `tier`，并在有预览结果时附带 `runId` 与 `url`。
3. `site/functions/api/checkout.js` 将请求交给 `waffoCheckout`。
4. `site/functions/_lib/pay.js` 校验 tier、查询 Waffo 商品映射、创建 Waffo checkout session，并返回 `checkout_url`。
5. 前端保存订单信息后执行 `location.href = d.checkout_url`，直接跳转 Waffo 收银台。
6. Waffo webhook 通过 `/api/waffo-webhook` 回传支付状态，后端据此更新订单与报告访问权限。

### 6.2 二次确认结论

现有实现中，付款按钮发起 checkout 请求后，前端直接跳转到 Waffo 返回的 `checkout_url`；没有加入站点自己的二次确认弹窗、确认页或中间结账页。Waffo 收银台自身页面不属于“站点增加付款二次确认”。本报告不建议、也未实施增加任何付款二次确认。

**支付按钮保持直达 Waffo 收银台，不增加二次确认。**

## 7. 后续预览与上线检查清单

后续计划应把运行时结果记录在预览/检查产物中，而不是由本报告预填“通过”结论。

### 7.1 预览构建与访问性

- [ ] 从仓库的 `site/` 根目录生成 Cloudflare Pages 预览。
- [ ] 确认预览首页可访问。
- [ ] 确认预览 `/pricing/` 可访问。
- [ ] 确认预览 `/api/checkout` 路由存在且由 Pages Functions 提供。
- [ ] 确认预览 `/api/waffo-webhook` 路由存在且由 Pages Functions 提供。
- [ ] 确认 `WG_KV`、`WG_USAGE`、Waffo merchant/private key 等对应环境绑定存在。

### 7.2 定价与付款行为

- [ ] 检查首页和 `/pricing/` 均展示 `$4.90`、`$9/月`、`$19/月`。
- [ ] 检查 checkout 请求的 tier 与金额映射仍为 `single = 4.90`、`guard = 9.00`、`guard-plus = 19.00`。
- [ ] 检查付费按钮请求 `/api/checkout` 后直接使用 Waffo `checkout_url` 跳转。
- [ ] 检查不存在新增的站点侧确认弹窗、确认页或中间页。
- [ ] 在安全的 Waffo 测试环境或由 Alexander 指定的验证方式中验证 checkout session 创建与 webhook 接收路径；不要把生产密钥写入仓库。

### 7.3 上线检查

- [ ] 记录预览 URL 与实际构建输出。
- [ ] 记录每项运行时检查的名称、命令/操作、操作者、日期和实际结果。
- [ ] 对失败项给出失败原因与最小修复入口；如修复涉及本报告未列出的路径，先取得该路径的写入授权。
- [ ] 仅在运行时检查有实际通过记录后，才可把对应检查项标记为通过。
- [ ] 在 Studio 中由 Alexander 亲自审核、合并并执行生产发布。
- [ ] 在 Studio 中由 Alexander 亲自确认生产域名 `https://websitegrader.online` 的绑定或切换决定。
- [ ] 只有在实际发布与域名检查完成后，才能记录部署及域名结果。

## 8. 实施决定

1. **当前仓库无需源码改动即可作为预览输入。** 最小实施入口是现有 `site/` Pages 根目录、`site/wrangler.toml`、现有 `site/functions/api/checkout.js` / `site/functions/api/waffo-webhook.js` 路由及 `site/assets/app.js` checkout 调用。
2. **保持生产地址和现有域名配置：** <https://websitegrader.online>。
3. **保持定价：** `$4.90`、`$9/月`、`$19/月`。
4. **保持付款行为：** 按钮直接跳转 Waffo `checkout_url`，不增加付款二次确认。
5. **由运行时生成实际预览与检查结果。**
6. **合并与上线保留为 Alexander 在 Studio 中亲自确认的操作。** 本报告没有执行、授权代替或宣称完成这些操作。
