# Payment infrastructure that lets AI agents pay and get paid (agentic payments / agentic commerce), as of December 2026

> **Method note for the report writer.** This session's network allowlist blocked direct page fetches for most hosts (forkast.news, paymentreview.com, theindustryspread.com, docs.stripe.com, thehackernews.com all failed DNS). The only page fetched directly was the GitHub "agent-spending-controls-crosswalk". Everything else comes from web-search summaries of the cited pages, so quotes are close paraphrases rather than verbatim page reads. Where only secondary or vendor sources exist, or sources disagree, I say so inline. Dates from 2024–2025 are marked **[STALE]** where something newer may have replaced them.

---

## Q0. Catalogue: what each rail is, who backs it, how it works, risk controls, maturity, pricing, EU/Spain/LatAm availability, and whether the agent can also *earn*

### Takeaway
The market in late 2026 has three layers that are often mixed up:
1. **Crypto "pay-per-request" rails.** x402, and Stripe/Tempo's MPP. The agent holds or controls a stablecoin wallet and pays per HTTP call. Agents can both pay and receive. Real commercial volume is small, and spending caps are mostly client-side.
2. **Card-network agent programmes.** Visa Intelligent Commerce/TAP and Mastercard Agent Pay. Merchant-facing protocols sit on top of them: OpenAI/Stripe ACP, Google AP2/UCP, PayPal Agent Ready. The agent spends a human's tokenized card under issuer controls and passkey or SCA authentication. This layer is live in pilots in Spain and the EU.
3. **Fintech "agent cards/wallets".** Stripe Issuing for agents, Ramp Agent Cards, Lithic, Crossmint, Skyfire, Payman, Nevermined, Catena, Natural. These wrap either of the first two layers with per-agent limits.

Of these, only the crypto rails and seller-side tools (x402, MPP, Nevermined, Skyfire seller side, Stripe merchant accounts) let an agent *receive* money natively.

### Cited Findings

#### x402 (Coinbase → x402 Foundation / Linux Foundation)
- **What/how:** An HTTP 402 "Payment Required" protocol. The server answers with a price. The client signs a stablecoin transfer (EIP-3009 on EVM) and retries. A "facilitator" verifies and settles on-chain. Coinbase and Cloudflare announced plans for an x402 Foundation on **23 Sep 2025 [STALE]**, and Cloudflare added x402 to its Agents SDK and MCP servers that day — [ask402](https://www.ask402.ai/x402/who-runs-x402); [cryptocadet](https://cryptocadet.io/guides/x402-coinbase) (secondary).
- **Governance:** The Linux Foundation formally launched the x402 Foundation at MCP Dev Summit NA on **2 Apr 2026**, with Coinbase contributing the protocol — [bex.co](https://bex.co/blog/2026/04/03/x402-linux-foundation-enterprise-ai-agent-payment-standard-stablecoin). It reportedly began operating on **14 Jul 2026** with 40 member organizations — [presenc.ai tracker](https://presenc.ai/research/x402-protocol-adoption-tracker-2026) (secondary). One source says the Technical Steering Committee is Coinbase, Cloudflare and Stripe, and that the spec and SDKs are Apache-2.0 at github.com/x402-foundation/x402 — [hashnode](https://ai-agent-economy.hashnode.dev/x402-goes-foundation-what-linux-foundation-governance-means-for-agent-wallet-builders) (secondary). A report that Michael Hursta became executive director in Oct 2026 appeared only in search summaries and is **unverified**.
- **Backers/members:** American Express, Mastercard, Visa, Cloudflare, Shopify, Stripe, Circle, Base, Polygon Labs, Solana Foundation, Thirdweb, KakaoPay, Google, Microsoft and AWS — [Cointelegraph via TradingView](https://www.tradingview.com/news/cointelegraph:0dd0f1edd094b:0-big-tech-firms-back-new-x402-foundation-to-advance-agentic-ai-adoption/).
- **Versions:** x402 V2 was released in Dec 2025 (cited as 11 Dec 2025) and made multi-chain the default. An "upto" scheme (client signs a maximum, server collects the metered amount) was rolled out around Apr 2026 (spec PR #1074) — [taskade](https://www.taskade.com/blog/x402-protocol-explained); [atlas.merces.ai](https://atlas.merces.ai/p/x402/) (secondary).
- **Adoption numbers (conflicting, vendor-sourced):**
  - Coinbase claims >230M transactions and $54M volume, and says it handles more than half of all x402 transactions as facilitator — [presenc.ai](https://presenc.ai/research/x402-protocol-adoption-tracker-2026).
  - Another count gives >196M transactions across 12 chains settling >$42M — [Coin-Turk](https://en.coin-turk.com/coinbases-x402-protocol-drives-42-million-in-stablecoin-payments-97yuzde-agent-adoption/).
  - Independent trackers range from 100M to over 200M cumulative transactions — [forkast](https://forkast.news/the-x402-foundation-activated-a-27-year-old-internet-code-200-million-transactions-later-the-real-volume-is-still-tiny/).
- **Quality of volume:** Artemis reportedly found more than 95% of activity is "protocol signaling" (machines testing plumbing), not buyer-seller trade. Chainalysis linked the late-2025 surge to meme-coin activity. Activity peaked in Nov 2025 and quieted in 2026 per Dune. One tracker estimates real-commerce volume at about **$28K/day** — [forkast](https://forkast.news/the-x402-foundation-activated-a-27-year-old-internet-code-200-million-transactions-later-the-real-volume-is-still-tiny/); [presenc.ai](https://presenc.ai/research/x402-protocol-adoption-tracker-2026). A Sept 2026 analysis says no AI crawler yet pays publishers through 402 — [agenticplug](https://agenticplug.ai/blog/agent-payment-rails-have-no-buyer-yet-september-2026).
- **Facilitators and pricing:** Coinbase CDP's facilitator gives **1,000 settlements/month free, then $0.001 per settlement**. Verification and failed or compliance-declined settlements are free. There are **no processor or chargeback fees**, and the facilitator pays gas — [Coinbase CDP x402 FAQ](https://docs.cdp.coinbase.com/x402/support/faq). At 1M settlements that is about $999/month — [Wavect](https://wavect.io/blog/x402-payments-comparison-2026/). Other facilitators (Thirdweb, PayAI, Mogami and more) exist; 15 were studied academically, see Q3 — [CryptoSlate](https://cryptoslate.com/coinbase-and-14-other-x402-facilitators-failed-security-tests-built-for-the-coming-ai-agent-economy/).
- **Cloudflare involvement:**
  - Co-founder of the Foundation.
  - "Pay Per Crawl" uses HTTP 402 with `crawler-exact-price` / `crawler-max-price` headers and is still **closed beta** as of Nov 2026 — [Stack Overflow blog, Feb 2026](https://stackoverflow.blog/2026/02/19/stack-overflow-cloudflare-pay-per-crawl/); [agenticplug](https://agenticplug.ai/blog/agent-payment-rails-have-no-buyer-yet-september-2026).
  - A "Monetization Gateway" (waitlist, mid-2026) reportedly quotes prices for pages, APIs or MCP tools and settles in stablecoins over x402. On 1 Jul 2026 Cloudflare signalled a shift from Pay Per Crawl to "Pay Per Use" — [agenticplug](https://agenticplug.ai/blog/agent-payment-rails-have-no-buyer-yet-september-2026); [aiscan](https://aiscan.site/blog/cloudflare-pay-per-crawl-should-you-charge) (secondary).
  - Only crawlers that sign requests with Web Bot Auth, are registered as verified bots, and hold a billing account can pay — [proxyops](https://proxyops.dev/artiklar/cloudflare-pay-per-crawl-402-web-bot-auth-ai-labyrinth-guide/) (secondary).
- **Risk controls:**
  - **`maxAmountRequired` is a price set by the resource server, not a budget set by the payer. Payer-side caps must live in the client or wallet** — [GitHub crosswalk](https://github.com/Pink-Agentic-Payments/agent-spending-controls-crosswalk) (fetched directly). This is exactly the weakness found in Conway automaton.
  - Coinbase's CDP x402 client can cap each payment and total spend over a rolling window, and can restrict networks, assets and payees. Spend is reserved before payment. These controls are **TypeScript only, with no Python equivalent** — [CDP FAQ](https://docs.cdp.coinbase.com/x402/support/faq).
  - Coinbase "Agentic Wallets" have a rolling 24h spend limit, reserved before CDP signs. Order limits and x402 limits are enforced **on Coinbase's servers** — [CDP "Let your agent pay"](https://docs.cdp.coinbase.com/ai-agents/coinbase-for-agents/let-your-agent-pay).
  - Agentic Wallets reportedly launched on 11 Feb 2026 and use MPC keys in a TEE. Sources disagree on the TEE type (AWS Nitro vs Intel) — [eco.com](https://eco.com/support/en/articles/14845485-coinbase-agentic-wallets-explained); [dev.to](https://dev.to/ai-agent-economy/the-agent-wallet-landscape-in-2026-whos-building-what-and-whats-actually-shipping-312n) (secondary).
- **No chargebacks/disputes:** Stablecoin settlement is final, and x402 has no dispute process — [CoinCub](https://coincub.com/blog/how-ai-agents-use-crypto-to-pay-for-data-and-apis/).
- **Earn:** Yes. Any HTTP server, including an agent, can demand payment and receive USDC — [Concordium explainer](https://www.concordium.com/article/x402-explained-agentic-payments-identity).

#### Stripe + Tempo — Machine Payments Protocol (MPP)
- Launched **18 Mar 2026**, the same day as the Tempo mainnet. Tempo is a payments L1 developed by Stripe and Paradigm — [The Block](https://www.theblock.co/post/394131/tempo-mainnet-goes-live-with-machine-payments-protocol-for-agents); [The Defiant](https://thedefiant.io/news/blockchains/tempo-launches-mainnet-unveils-machine-payments-protocol-with-stripe).
- A "sessions" primitive lets the agent authorize a **spending limit up front** and then pay small increments without an on-chain transaction per call. Streaming payments were reportedly added around 29–30 Apr 2026 — [eco.com](https://eco.com/support/en/articles/14845486-stripe-machine-payments-protocol-mpp); [bex.co](https://bex.co/blog/2026/04/03/tempo-machine-payments-sessions-ai-agent-stablecoin-streaming-payments).
- Supports Tempo stablecoins **and** cards/BNPL (Klarna, Affirm) via Stripe Shared Payment Tokens. Visa and Lightspark extended it to cards and Bitcoin Lightning. Stripe labels its MPP docs "Frontier" with a preview API version — [ledgers.ae](https://ledgers.ae/protocols/mpp/); [atlas.merces.ai](https://atlas.merces.ai/p/stripe-mpp/) (secondary).
- Earn: yes. It is a seller-side protocol, like x402.

#### Google AP2 (Agent Payments Protocol) and UCP
- **AP2:** Announced Sept 2025 **[STALE origin]** with 60+ partners. Google donated AP2 to the **FIDO Alliance**, and v0.2 was tagged **28 Apr 2026**. Standardisation continues in FIDO's Agentic Authentication and Payments working groups — [Google blog](https://blog.google/products-and-platforms/platforms/google-pay/agent-payments-protocol-fido-alliance/); [Clink](https://clinkbill.com/blog/what-is-ap2-agent-payments-protocol); [nohacks](https://nohacks.co/blog/agent-payments-protocol-60-organizations).
- **Mandate model:**
  - v0.1 **[STALE]** used Intent, Cart and Payment mandates.
  - v0.2 uses a **Checkout Mandate + Payment Mandate**, each an SD-JWT verifiable credential. Each has an "open" form (the user's constraints) and a "closed" form (one finalized purchase).
  - v0.2 adds **"Human Not Present"** autonomous purchases: the agent closes the mandate later, within the user-signed constraints — [eco.com](https://eco.com/support/en/articles/15192002-ap2-protocol-explained-google-s-agentic-commerce-standard-2026); [replyant](https://replyant.com/lab/ap2-agent-payments-protocol/); [vozai](https://www.vozai.net/en/tool-comparisons/ap2-v0-2-human-not-present-agent-payments/).
  - Most third-party explainers still describe v0.1 and are stale — [eco.com](https://eco.com/support/en/articles/15192002-ap2-protocol-explained-google-s-agentic-commerce-standard-2026).
- **Controls:**
  - Per-transaction cap `amount_range.max`, per-period `budget.max`, and human approval.
  - **Unit inconsistency:** the schema says minor units, but the SDK multiplies by 100, implying major units — [GitHub crosswalk](https://github.com/Pink-Agentic-Payments/agent-spending-controls-crosswalk).
  - Not yet tested at meaningful card-network volume, and agent identity is not solved by AP2 — [DeepInspect](https://www.deepinspect.ai/blog/agent-payments-protocol-ap2).
  - Rail-agnostic: cards, bank and crypto via an x402 extension (inference from partner list; see Gaps).
- **UCP (Universal Commerce Protocol):** Launched by Google + Shopify in **Jan 2026**.
  - Co-developers: Shopify, Etsy, Wayfair, Target, Walmart.
  - Endorsers: Adyen, AmEx, Best Buy, Flipkart, Macy's, Mastercard, Stripe, Home Depot, Visa, Zalando.
  - Powers checkout in Google AI Mode and Gemini. Uses Google Pay credentials, with PayPal "coming". AP2 is the compatible trust layer — [Google blog](https://blog.google/products/ads-commerce/agentic-commerce-ai-tools-protocol-retailers-platforms/); [Google developers](https://developers.google.com/merchant/ucp).
  - Eligibility is **US, Canada and Australia only**, select merchants, limited rollout — [Google Merchant Center help](https://support.google.com/merchants/answer/16837055?hl=en).
  - Shopify "Agentic Storefronts" turn direct checkout on by default for eligible stores — [appbrew](https://www.appbrew.com/blogs/universal-commerce-protocol) (secondary).
- Earn: no. These are buyer-side protocols where the merchant receives.

#### OpenAI + Stripe — Agentic Commerce Protocol (ACP), Instant Checkout, Shared Payment Tokens (SPT), Stripe agent products
- **ACP:** Released **29 Sep 2025 [STALE]** as an open standard. It launched with ChatGPT Instant Checkout for US users buying from Etsy sellers — [OpenAI](https://openai.com/index/buy-it-in-chatgpt/).
- **Instant Checkout was wound down in March 2026.** OpenAI published "Powering Product Discovery in ChatGPT" on 24 Mar 2026. Purchases now complete on the merchant's site or native app, and ACP survives mainly as a product-data feed — [Exploding Topics](https://explodingtopics.com/blog/agentic-commerce-protocol); [alhena](https://alhena.ai/blog/chatgpt-instant-checkout/); [The Keyword](https://www.thekeyword.co/news/openai-chatgpt-instant-checkout-scrapped).
  - **Conflict:** one source says Shopify switched on agentic checkout for ChatGPT on 23 Nov 2026, and another says in-chat checkout is still gated to limited merchants — [eseospace](https://eseospace.com/blog/what-happened-to-chatgpt-instant-checkout/). Status is unresolved.
  - A reported 4% OpenAI fee on Shopify sales from 26 Jan 2026 is unverified.
  - Microsoft Copilot checkout reportedly runs over ACP from Jan 2026 — [mindstudio](https://www.mindstudio.ai/blog/openai-stripe-agentic-commerce-protocol-new-payment-stack-builders) (secondary).
- **Shared Payment Token (SPT):** **Scoped to one merchant, an amount ceiling and an expiry.** Stripe rejects charges above the limit or after expiry — [bankingnewsai](https://www.bankingnewsai.com/fintech/stripe/agentic-commerce); [i10x](https://i10x.ai/news/stripe-extends-agentic-commerce-with-shared-tokens).
  - Reportedly extended on 20 Oct 2026 to Mastercard Agent Pay, Visa Intelligent Commerce, Affirm and Klarna (single source) — [i10x](https://i10x.ai/news/stripe-extends-agentic-commerce-with-shared-tokens).
  - Pricing: reportedly **$0.15 per SPT issued**, plus standard card processing (US 2.9% + 30¢). ACP itself has no protocol fee — [agentspay.ai](https://agentspay.ai/blog/stripe-agentic-commerce-pricing) (secondary; confirm with Stripe).
- **Agentic Commerce Suite availability:** US, Canada and "**32 European countries** and territories" on preview API versions. Sources conflict (32 vs 34 country codes; Germany "later in 2026"; one says custom integration is US-only) — [swell.is](https://www.swell.is/content/best-agentic-commerce-platforms); [eseospace](https://eseospace.com/blog/stripe-agentic-commerce-suite-explained/).
- **Stripe Issuing for agents:** **Private preview.** Issues cards and credentials agents use autonomously, each agent with its own virtual card. Provides **per-agent limits, merchant-category controls and real-time authorization decisions**, editable at any time — [Stripe docs](https://docs.stripe.com/issuing/agents) (via search snippet).
- **Link wallet for agents:** Reportedly launched 29 Apr 2026, built on Issuing. Consumers authorize agents to buy via Link with single-use virtual cards and webhook-based approvals — [agenticplug](https://agenticplug.ai/blog/what-is-stripe-link-wallet-for-ai-agents) (unconfirmed vs Stripe).
- **Stripe Agent Toolkit (SDK/MCP):** Least privilege by default (no actions enabled), with per-agent restricted keys recommended. **No Stripe product enforces a cumulative per-agent budget across transactions**; there is an open issue requesting it — [alatirok](https://alatirok.com/stripe-agent-toolkit-complete-builder-guide/); [pinkwallet](https://pinkwallet.com/agentic/learn/ai-agent-spend-governance-tools-compared/) (secondary). A claimed "Agent Keys" migration deadline (30 Nov 2026) is unverified — [saastr.ai](https://saastr.ai/apireport/stripe).
- Earn: yes via a normal Stripe merchant account, which requires a KYB'd human business, not the agent itself (inference).

#### Visa — Intelligent Commerce (VIC), Trusted Agent Protocol (TAP), Agentic Ready
- **VIC** launched in Apr 2025 **[STALE origin]**. **TAP** was published with Cloudflare in **Oct 2025** and uses RFC 9421 HTTP message signatures, so merchants can tell verified agents from scrapers. Visa aligned TAP with OpenAI's protocol — [risingwave](https://risingwave.com/blog/mastercard-agent-pay-vs-visa-vs-stripe-agentic-commerce/); [b2bcentr](https://www.b2bcentr.com/visa-trusted-agent-protocol-vs-mastercard-agent-pay/) (secondary).
- **Europe live (2 Jul 2026):** Agent-executed purchases went live with **30+ European issuers**: Barclays, **BBVA, CaixaBank**, Commerzbank, HSBC UK, ING, Klarna, Lloyds, NatWest, Nordea, Revolut, DKB. Merchants include lastminute.com, Frasers, Cleverbridge and BrickDepot. **All Agentic Ready transactions used Visa Payment Passkeys**, which Visa says supports EU SCA compliance — [Visa UK newsroom](https://www.visa.co.uk/about-visa/newsroom/press-releases.3457328.html); [The Paypers](https://thepaypers.com/payments/news/visa-expands-agentic-commerce-access-for-merchants-across-europe). Worldline + ING completed a live end-to-end agentic transaction where the user authenticated purchase intent with Visa Payment Passkeys — [Worldline PR](https://www.globenewswire.com/news-release/2026/07/02/3321259/0/en/WORLDLINE-Worldline-ING-and-Visa-complete-a-live-agentic-payment-transaction-in-Europe-Press-release.html). The passkey claim is "provider-claimed" with no independent dataset, and the 30 issuers are a pilot cohort, not full coverage — [agenticcommerceprotocol.info](https://agenticcommerceprotocol.info/analysis/visa-europe-agentic-commerce-tap-passkeys).
- **Spain specifically:** BBVA, CaixaBank, Bankinter and Abanca completed agent-initiated transactions with Visa in the European pilot — [El Español, 2 Jul 2026](https://www.elespanol.com/invertia/empresas/banca/20260702/bbva-caixabank-bankinter-abanca-completan-visa-transaccion-agente-ia-piloto-europeo/1003744308386_0.html); [FinTech Futures](https://www.fintechfutures.com/ai-in-fintech/caixabank-ai-agent-payment-visa); [Latinia](https://latinia.com/recursos/pagos-agenticos-banca-espanola-visa).
- **LatAm:** Santander + Visa ran a pilot in **Mar 2026** in Argentina, Brazil, Chile, Mexico and Uruguay on VIC — [Santander press release](https://www.santander.com/en/press-room/press-releases/2026/03/santander-and-visa-deliver-latin-americas-first-end-to-end-payments-powered-by-ai-agents). Visa Agentic Ready expanded to LatAm in late Apr 2026 — [monocular](https://monocular.substack.com/p/visas-agentic-ready-expansion-to).
- "Intelligent Commerce Connect" reportedly lets merchants accept TAP, MPP, ACP and UCP in one integration — [universalcommerceprotocol.fr](https://universalcommerceprotocol.fr/en/visa-mastercard-agentic-commerce/) (secondary).
- **Controls:** No spend-limit field published at network level as of 29 Sep 2026 — [GitHub crosswalk](https://github.com/Pink-Agentic-Payments/agent-spending-controls-crosswalk). Controls come from issuer-side tokens plus passkey or SCA authentication.

#### Mastercard — Agent Pay
- Launched **Apr 2025 [STALE origin]** around "agentic tokens", with Microsoft among early partners. In Sep 2025 Mastercard said all US cardholders would be enabled by the 2025 holiday season — **no confirmation found that this happened** — [stablecoininsider](https://stablecoininsider.org/visa-intelligent-commerce-vs-mastercard-agent-pay/); [Mastercard agentic token framework](https://www.mastercard.com/my/en/news-and-trends/stories/2025/agentic-commerce-framework.html).
- Integrates Cloudflare **Web Bot Auth** so merchants can identify trusted agents at the CDN layer — [Cloudflare PR](https://www.cloudflare.com/press/press-releases/2025/cloudflare-collaborates-with-leading-payments-companies-to-secure-and-enable-agentic-commerce/); [Cloudflare blog](https://blog.cloudflare.com/secure-agentic-commerce). Web Bot Auth is still an IETF draft, and Visa's and Mastercard's tags deviate from it — [tomcn.uk](https://tomcn.uk/news/2026-10-26-web-bot-auth-vs-visa-tap-mastercard-agent-pay).
- **Europe:** **Santander** completed Europe's first live end-to-end AI-agent payment on Agent Pay in **Mar 2026** (a t-shirt from a US marketplace), in a controlled environment, "not a commercial rollout" — [elogic](https://elogic.co/blog/agentic-payments/); [Shatale](https://shatale.com/blog/mastercard-agent-pay-visa-intelligent-commerce). A claim that Mastercard enabled all European issuers at network level on 2 Jun 2026 is unverified (single source) — [atlas.merces.ai](https://atlas.merces.ai/p/mastercard-agent-pay/). Mastercard says banks across Europe completed controlled live agentic transactions using passkeys — [Mastercard Europe](https://www.mastercard.com/mt/en/news-and-trends/stories/2026/europe-trusted-agentic-commerce.html).
- "Agent Pay for Machines" (machine-to-machine) reportedly launched Jun 2026 with 30+ partners — [Shatale](https://shatale.com/blog/mastercard-agent-pay-visa-intelligent-commerce) (secondary). Live authenticated transactions took place in Hong Kong and Thailand in early 2026 (secondary).
- Controls: no network-level spend-limit field documented — [GitHub crosswalk](https://github.com/Pink-Agentic-Payments/agent-spending-controls-crosswalk).

#### Skyfire (KYA / KYAPay)
- Launched Aug 2024 with an $8.5M seed **[STALE]** — [BusinessWire](https://www.businesswire.com/news/home/20240821247203/en/Introducing-Skyfire-Payment-Rails-for-AI).
- KYAPay uses JWT tokens of three types: `kya` (identity only), `pay` (payment) and `kya-pay` (both). It runs a custodial wallet funded by USDC or card. Sellers can require verification before granting access or accepting payment. Fees are not published — [nevermined review (biased vendor)](https://nevermined.ai/blog/skyfire-review); [leaveit2ai](https://leaveit2ai.com/ai-tools/finance/skyfire).
- Partnered with F5 Bot Defense on 18 Mar 2026 — [F5 IR](https://investors.f5.com/news/news-details/2026/F5-and-Skyfire-Partner-to-Advance-Secure-Agentic-Commerce-for-the-Enterprise-03-18-2026/default.aspx). Partnered with Forter on 19 Oct 2026; a Jomashop pilot reported a "nearly 100%" checkout success rate without higher chargebacks (vendor claim) — [BusinessWire via FinancialContent](https://www.financialcontent.com/article/bizwire-2026-10-19-skyfire-and-forter-enrich-trusted-agentic-commerce-decisions-at-checkout).
- Crosswalk controls: per-transaction cap and expiry — [GitHub crosswalk](https://github.com/Pink-Agentic-Payments/agent-spending-controls-crosswalk). Earn: yes, sellers accept KYAPay.

#### Payman
- Reported $3M pre-seed with Visa among investors **[STALE]**. Focus is agent payouts to humans (agents pay people for tasks) — [nevermined](https://nevermined.ai/blog/skyfire-vs-nevermined) (secondary).
- **Pivoted toward community banks.** Selected for the ICBA ThinkTECH Accelerator on 20 May 2026, offering an agentic banking platform on a bank's existing rails with policy controls and audit trails (partner Middlesex Federal Savings) — [BusinessWire](https://www.businesswire.com/news/home/20260520362081/en/Payman-AI-Selected-for-ICBA-ThinkTECH-Accelerator).
- Free sandbox plus usage fees. ACH settles in 1–3 days. Fifth Third Bank holds USD custody — [dupple review](https://dupple.com/reviews/payman) (secondary).
- Controls: per-transaction and per-period caps plus human approval — [GitHub crosswalk](https://github.com/Pink-Agentic-Payments/agent-spending-controls-crosswalk). US-centric.

#### Nevermined
- Middleware for **monetizing and metering** agent services, with no native wallet. Rails: Stripe/Braintree fiat, stablecoins, x402, MPP. Fees reportedly 1% stablecoin / 2% card, though sources conflict — [PSPDex](https://pspdex.com/blog/best-agentic-payment-platforms); [Nevermined blog (self-promotional)](https://nevermined.ai/blog/stripe-vs-skyfire-vs-nevermined).
- **Earn: yes.** This is its primary purpose.

#### Crossmint
- Agent virtual cards (Visa and Mastercard numbers), plus fiat and stablecoin wallets for agents with "programmable guardrails" — [Crossmint](https://www.crossmint.com/learn/agent-card-payments-compared); [Openfort comparison](https://www.openfort.io/blog/best-agent-wallets-for-developers).
- **2 Jun 2026:** launched an agentic card payments API with **Visa Intelligent Commerce + Basis Theory** for eligible **US-issued** Visa cards. The announcement names agents in OpenClaw, Claude Code, Hermes and Zo Computer — [Crossmint announcement](https://www.crossmint.com/announcement/agentic-cards-api-launch-visa-basistheory). A 17 Sep 2026 SDK lets developers collect any user card in-product.
- **Crossmint Europe S.L. was authorised as a MiCA CASP by Spain's CNMV on 26 Jun 2026** — [rootdata](https://www.rootdata.com/projects/detail/Crossmint?k=NTIzNw%3D%3D) (secondary; verify on CNMV register).
- Crosswalk: only revocation is documented for allowances ("scoped, explicit, and revocable") — [GitHub crosswalk](https://github.com/Pink-Agentic-Payments/agent-spending-controls-crosswalk). Earn: wallets can receive stablecoins.

#### Catena Labs
- Founded by Sean Neville (Circle co-founder). $18M seed in May 2025, then a **$30M Series A** led by a16z crypto and Acrew Capital — [PYMNTS 2026](https://www.pymnts.com/artificial-intelligence-2/2026/circle-co-founder-raises-30-million-for-agentic-driven-finance/); [CryptoBriefing](https://cryptobriefing.com/catena-labs-30m-series-a-bank-charter/).
- Applied for an **OCC national trust bank charter**; no grant found. Open-source Agent Commerce Kit (ACK-ID / ACK-Pay) covers cards, ACH, wires, stablecoins and x402. **Developer preview, invite-only**, with spending limits, approved recipients and balance caps — [startupfinanceguide](https://startupfinanceguide.com/news/catena-labs-30m-series-a-national-trust-bank-charter-agentic-finance).
- Earn: designed for agent accounts that can receive (inference; product not live).

#### Natural
- $9.8M seed on 23 Oct 2025 (Abstract, Human Capital) — [BusinessWire](https://www.businesswire.com/news/home/20251023151615/en/Fintech-Natural-Launches-With-$9.8M-Seed-Round-to-Power-Agentic-Payments).
- **$30M Series A led by Forerunner, Jul 2026**, about $40M total. Founders: Kahlil Lalji, Eric Wang, Walt Leung. Positioned as "Stripe for AI agents" — [TechCrunch](https://techcrunch.com/2026/07/20/natural-raises-30m-to-reinvent-payments-for-ai-agents-and-take-on-stripe); [TNW](https://thenextweb.com/news/natural-series-a-agentic-payments-ai-agents).
- Product detail and controls not found (see Gaps).

#### Ramp / Brex / Lithic (corporate agent cards)
- **Ramp Agent Cards** launched **11 Mar 2026**: "real spend limits, merchant controls, and full visibility into every transaction" — [Ramp Labs on X](https://x.com/RampLabs/status/2031792565066891555); [stabledash](https://stabledash.com/news/2026-03-11-ramp-launches-agent-cards-to-enable-secure-autonomous-ai-spending). They use tokenized per-transaction credentials requested by the agent at checkout, with Ramp applying limits before approval. Early access, no public pricing. One listing says beta issuing in **US, Canada, UK and EEA** — [paymentscan](https://paymentscan.xyz/blog/best-agentic-card-issuing-platforms) (unverified).
- **Brex:** no confirmed agent-card product. It has card-level and per-vendor limits — [startupik](https://startupik.com/ai-agent-spending-limits-2026/) (secondary).
- **Lithic:** issuing platform with single-use cards, merchant locking and velocity limits. "Strata" adds network agent tokens. Sales-led access — [paymentscan](https://paymentscan.xyz/blog/best-agentic-card-issuing-platforms) (secondary).
- Earn: no. These are spend-only.

#### PayPal / Adyen / Worldpay / Worldline
- **PayPal** launched Agentic Commerce Services on **28 Oct 2025 [STALE]**:
  - **Agent Ready** (early 2026) lets existing PayPal/Braintree merchants accept payments from AI surfaces, with fraud and dispute tools.
  - **Store Sync** exposes catalog, inventory and orders to AI platforms. Partners include Wix, Cymbio, BigCommerce and Shopware. The merchant stays merchant of record — [PayPal newsroom](https://newsroom.paypal-corp.com/2025-10-28-PayPal-Launches-Agentic-Commerce-Services-to-Power-AI-Driven-Shopping); [Digital Commerce 360](https://www.digitalcommerce360.com/2025/10/28/paypal-agentic-commerce-ai-driven-shopping-services/).
  - PayPal is "coming" to Google UCP checkout — [Google blog](https://blog.google/products/ads-commerce/agentic-commerce-ai-tools-protocol-retailers-platforms/).
- **Adyen:** "Agentic Feed / Agentic Cart / Agentic Payments" introduced Jun 2026 (single secondary source). UCP endorser — [Tru Commerce](https://trucommerce.ai/insights/stripe-adyen-paypal-checkout-agentic-commerce).
- **Worldpay:** only found as an AP2 partner; no agentic product found — [ai2.work](https://ai2.work/blog/paypal-and-google-let-ai-agents-execute-purchases-end-to-end).
- **Worldline** (EU acquirer): live Visa agentic transaction with ING on 2 Jul 2026 — [Worldline](https://worldline.com/en/home/top-navigation/media-relations/press-release/pr-2026_07_02_01).

#### ERC-8004 (Trustless Agents)
- An Ethereum standard with Identity, Reputation and Validation registries. The registries have been on Ethereum mainnet since around Jan 2026 and are deployed at the same addresses on 20+ networks — [Alchemy](https://www.alchemy.com/overviews/erc-8004); [official spec](https://best-practices.8004scan.io/docs/official-specification/erc-8004-official.html).
- **It does not handle payments.** It is meant to pair with x402 (payment) and A2A (messaging) — [eco.com](https://eco.com/support/en/articles/13221214-what-is-erc-8004-the-ethereum-standard-enabling-trustless-ai-agents). The x402 extension for payment-based reputation is still an open issue/PR (#931) — [GitHub](https://github.com/x402-foundation/x402/issues/931). The x402 SDK ships no 8004 check — [Decipher Club](https://www.decipherclub.com/erc8004-aint-working/).
- An empirical study found only **3% / 4% / 15%** of registrations (Ethereum / BSC / Base) expose a valid registration file with a live endpoint, so most are placeholders — [arXiv 2606.26028](https://arxiv.org/pdf/2606.26028). Headline counts such as "618,776 agents registered" come from a vendor page — [agenteconomy.to](https://agenteconomy.to/erc-8004).

#### Market sizing (context)
- McKinsey: up to **$1T** of US B2C orchestrated revenue by 2030, and **$3–5T** globally (goods only) — [McKinsey](https://www.mckinsey.com/industries/retail/our-insights/the-agentic-commerce-opportunity-how-ai-agents-are-ushering-in-a-new-era-for-consumers-and-merchants) **[Oct 2025]**. McKinsey's Europe piece says discovery is scaling now and "execution is coming" — [McKinsey Europe](https://www.mckinsey.com/industries/retail/our-insights/europes-agentic-commerce-moment-decision-influence-is-here-execution-is-coming).
- Morgan Stanley: US agentic GMV of $190B (base) to $385B (bull) by 2030, 10–20% of US e-commerce — [Digital Commerce 360](https://www.digitalcommerce360.com/2025/12/09/morgan-stanley-ai-agentic-shoppers-385-billion-online-sales/) **[Dec 2025]**.

### Inferences
- **Earn vs spend:**
  - *Earning* natively is only possible on crypto/HTTP rails (x402, MPP) and seller-side tools (Nevermined, Skyfire seller side, Crossmint and Coinbase wallets).
  - Fiat earning still requires a human-owned, KYB-verified merchant account (Stripe, PayPal, Adyen).
  - All card-based agent products (Visa, Mastercard, Ramp, Lithic, Stripe Issuing) are spend-only from the agent's perspective.
- **The closest functional replacements for Conway's architecture** (an agent paying for compute and APIs autonomously) are:
  - x402 with a server-enforced, policy-bound wallet (Coinbase Agentic Wallet / CDP policies), instead of a raw private key; or
  - MPP sessions; or
  - a per-agent virtual card (Stripe Issuing for agents, Ramp, Crossmint, Lithic) for card-accepting vendors.

### Gaps
- Could not read primary pages directly (network blocks), so x402 adoption numbers, Stripe EU country lists and SPT pricing rely on search summaries.
- **Cloudflare "NET Dollar"** stablecoin did not appear in any 2026 search result; its status is unknown.
- **PayPal Agent Toolkit** (MCP/SDK for developers) was not specifically researched; only Agent Ready and Store Sync were confirmed.
- **Natural's** actual product, controls and availability were not found.
- **Coinbase CDP / Agentic Wallets availability for Spanish residents or businesses** was not confirmed.
- AP2's x402 extension is mentioned in general explainers but was not verified for v0.2.

---

## Q1. Which rails give a business owner hard, enforceable spending controls that an LLM cannot override?

### Takeaway
The strongest controls are those enforced **outside the agent, by a regulated third party at authorization time**:
- per-agent virtual or single-use cards from an issuer (Stripe Issuing for agents, Ramp Agent Cards, Lithic, Privacy.com), with per-transaction and period caps and merchant/MCC locks;
- Stripe Shared Payment Tokens (merchant + amount + expiry enforced by Stripe);
- custodial or server-side wallet policies (Coinbase Agentic Wallets' server-enforced 24h limit);
- per-purchase human authentication (Visa Payment Passkeys / SCA, AP2 human-present mandates).

Raw x402 with an agent-held key (Conway's design) has **no payer-side enforcement in the protocol**. The price comes from the server, and any cap lives in client code the agent runs.

### Cited Findings
- **x402 has no payer-side budget.** `maxAmountRequired` is the server's price. "Payer-side caps must live in the client or wallet." In the "upto" scheme, `amount` is the authorised maximum at verification and the amount charged at settlement — [GitHub crosswalk](https://github.com/Pink-Agentic-Payments/agent-spending-controls-crosswalk).
- **The x402 SDK flaw that matches Conway's issue:**
  - Agents using x402 SDKs could sign a payment for their **full balance** of a token if a malicious API asked. Fixed silently in the 18 Aug 2026 releases — [CSA research note](https://labs.cloudsecurityalliance.org/research/csa-research-note-x402-agent-payment-sdk-flaws-20261025-csa/); [The Hacker News](https://thehackernews.com/2026/10/critical-x402-sdk-flaw-could-let.html).
  - CSA's recommendation is that "the payment authorization decision needs an independent price expectation set outside the agent's reasoning" — [CSA](https://labs.cloudsecurityalliance.org/research/csa-research-note-x402-agent-payment-sdk-flaws-20261026-csa/).
- **Coinbase server-side limits:**
  - Agent wallet rolling 24h spend limit, reserved before CDP signs. Order and x402 payment limits are "enforced on Coinbase's servers" — [CDP docs](https://docs.cdp.coinbase.com/ai-agents/coinbase-for-agents/let-your-agent-pay).
  - The x402 client adds per-payment caps, rolling-window caps, and network/asset/**payee allowlists**, but these are TypeScript-only — [CDP FAQ](https://docs.cdp.coinbase.com/x402/support/faq).
  - A secondary source says the policy engine checks caps before the enclave signs, so "the agent can be compromised without breaching the wallet's bounded authority" — [eco.com](https://eco.com/support/en/articles/14845485-coinbase-agentic-wallets-explained).
- **Circle agent wallet:** CLI enforces per-tx ≤ daily ≤ weekly ≤ monthly limits. **Raising or resetting a limit requires a human-entered OTP the agent must not see** — [GitHub crosswalk](https://github.com/Pink-Agentic-Payments/agent-spending-controls-crosswalk). Note this enforcement is client-side.
- **Stripe Issuing for agents:** per-agent limits and merchant-category controls, with "real-time authorization decisions" (the business's webhook can approve or decline each authorization) — [Stripe docs](https://docs.stripe.com/issuing/agents).
- **Stripe SPT:** one merchant, an amount ceiling and an expiry, all enforced by Stripe — [bankingnewsai](https://www.bankingnewsai.com/fintech/stripe/agentic-commerce).
- **Stripe gap:** no cumulative per-agent budget across transactions — [pinkwallet](https://pinkwallet.com/agentic/learn/ai-agent-spend-governance-tools-compared/).
- **Ramp Agent Cards:** spend limits and merchant controls. Ramp applies the limits before approving each tokenized per-transaction credential — [stabledash](https://stabledash.com/news/2026-03-11-ramp-launches-agent-cards-to-enable-secure-autonomous-ai-spending).
- **Crosswalk control matrix (fetched directly)** — [GitHub crosswalk](https://github.com/Pink-Agentic-Payments/agent-spending-controls-crosswalk):
  - Privacy.com: per-tx, per-period, allowlist, single-use.
  - Lithic: per-period, allowlist, category block.
  - AgentCard: per-tx, per-period, allowlist, single-use, human approval.
  - Payman: per-tx, per-period, human approval.
  - Skyfire: per-tx and expiry.
  - Tempo: per-tx, per-period, single-use, expiry.
  - Visa Intelligent Commerce and Mastercard Agent Pay: **no spend-limit field documented** as of 29 Sep 2026.
  - Crossmint: revocation only documented.
  - The crosswalk mostly does **not** state enforcement points (server vs client).
- **Human-in-the-loop by authentication:** every Visa Agentic Ready transaction in Europe used Visa Payment Passkeys, tying each agent payment to a verified user instruction — [Visa UK](https://www.visa.co.uk/about-visa/newsroom/press-releases.3457328.html).
- **AP2:** offers human-present closed mandates, or Human-Not-Present payments within signed open-mandate constraints — [vozai](https://www.vozai.net/en/tool-comparisons/ap2-v0-2-human-not-present-agent-payments/).
- **MPP sessions:** the agent authorizes a spending limit up front — [eco.com](https://eco.com/support/en/articles/14845486-stripe-machine-payments-protocol-mpp).
- **Catena:** spending limits, approved recipients and balance caps, in invite-only preview — [startupfinanceguide](https://startupfinanceguide.com/news/catena-labs-30m-series-a-national-trust-bank-charter-agentic-finance).

### Inferences
- **Ranking of control strength for a non-technical owner** (my synthesis):
  1. **Issuer-enforced virtual cards per agent with a low limit, a merchant lock, and optional real-time approval** (Stripe Issuing for agents, Ramp, Lithic). The card network declines out-of-policy charges no matter what the LLM "decides".
  2. **Stripe SPT / Visa or Mastercard tokens with passkey per purchase.** The human approves each purchase, so there is no autonomy for large spend.
  3. **Custodial or semi-custodial crypto wallets with server-side policy** (Coinbase Agentic Wallets, possibly Crossmint/Circle). Enforced outside the LLM, but stablecoin payments are irreversible.
  4. **Raw x402 with a self-custodied key.** Only as safe as the client code. This is the Conway model.
- The simplest hard control in any rail is **pre-funding with a small balance**: a prepaid card or a wallet topped up with only what you are willing to lose. Every source's emphasis on reservations and caps implies this, though no source states it as a recommendation.
- The protocol-level fix for Conway's "server dictates amount/recipient" problem is a **payee allowlist plus a per-payment cap enforced by the wallet provider's server**. Coinbase CDP offers this, and card-side merchant locks give the same effect.

### Gaps
- No primary source confirmed whether Coinbase's server-side policy covers **every** x402 signing path; it is documented for the wallet MCP.
- Enforcement points for Crossmint, Skyfire and Payman limits (server vs SDK) are undocumented.
- No independent audit of any provider's limit enforcement was found.

---

## Q2. Which are production-ready vs experimental in late 2026?

### Takeaway
"Live with real money" in late 2026 means:
- **card rails in pilots and limited rollouts** (Visa Agentic Ready with 30+ EU issuers including BBVA and CaixaBank; Mastercard Agent Pay; Google UCP checkout in US/CA/AU);
- **x402** (live protocol and Coinbase facilitator, but tiny real commerce volume);
- **Ramp Agent Cards** (early access/beta).

Most agent-specific products are still **preview, beta or waitlist**: Stripe Issuing for agents, MPP, SPTs in Europe, AP2 v0.2, Catena, Cloudflare pay-per-crawl and its Monetization Gateway. ChatGPT Instant Checkout, the flagship of 2025, was **wound down in March 2026**.

### Cited Findings
- **Live/production (with caveats):**
  - x402 protocol and Coinbase CDP facilitator with public pricing — [CDP FAQ](https://docs.cdp.coinbase.com/x402/support/faq). Real-commerce volume is about $28K/day per one tracker, and >95% of transactions are "protocol signaling" per Artemis — [forkast](https://forkast.news/the-x402-foundation-activated-a-27-year-old-internet-code-200-million-transactions-later-the-real-volume-is-still-tiny/).
  - Visa agentic purchases live in Europe since 2 Jul 2026, but a "pilot cohort, not coverage" — [Visa UK](https://www.visa.co.uk/about-visa/newsroom/press-releases.3457328.html); [agenticcommerceprotocol.info](https://agenticcommerceprotocol.info/analysis/visa-europe-agentic-commerce-tap-passkeys).
  - Mastercard Agent Pay live in the US and Asia. Europe was a controlled Santander test in Mar 2026, "not a commercial rollout" — [Shatale](https://shatale.com/blog/mastercard-agent-pay-visa-intelligent-commerce).
  - Google UCP checkout in "limited rollout", select merchants, US/CA/AU — [Google Merchant Center](https://support.google.com/merchants/answer/16837055?hl=en).
  - Stripe Agentic Commerce Suite live in US/Canada/parts of Europe on **preview API versions**; another source says waitlisted — [swell.is](https://www.swell.is/content/best-agentic-commerce-platforms).
- **Preview / beta / experimental:**
  - Stripe Issuing for agents: **private preview** — [Stripe docs](https://docs.stripe.com/issuing/agents).
  - MPP: "Frontier" docs and preview API — [atlas.merces.ai](https://atlas.merces.ai/p/stripe-mpp/).
  - AP2 v0.2: an evolving spec under FIDO, "not tested at meaningful card-network volume" — [DeepInspect](https://www.deepinspect.ai/blog/agent-payments-protocol-ap2).
  - Ramp Agent Cards: early access/beta — [paymentscan](https://paymentscan.xyz/blog/best-agentic-card-issuing-platforms).
  - Catena: invite-only developer preview, bank charter pending — [startupfinanceguide](https://startupfinanceguide.com/news/catena-labs-30m-series-a-national-trust-bank-charter-agentic-finance).
  - Cloudflare Pay Per Crawl: closed beta. Monetization Gateway: waitlist — [agenticplug](https://agenticplug.ai/blog/agent-payment-rails-have-no-buyer-yet-september-2026).
  - ERC-8004: contracts live, but most registrations are placeholders — [arXiv](https://arxiv.org/pdf/2606.26028).
- **Discontinued/changed:** ChatGPT Instant Checkout retired in Mar 2026. ACP lives on as a product feed, and in-chat checkout status is disputed — [Exploding Topics](https://explodingtopics.com/blog/agentic-commerce-protocol); [eseospace](https://eseospace.com/blog/what-happened-to-chatgpt-instant-checkout/).
- **Funding and maturity signals:**
  - Natural: $30M Series A (Jul 2026) — [TechCrunch](https://techcrunch.com/2026/07/20/natural-raises-30m-to-reinvent-payments-for-ai-agents-and-take-on-stripe).
  - Catena: $30M Series A — [PYMNTS](https://www.pymnts.com/artificial-intelligence-2/2026/circle-co-founder-raises-30-million-for-agentic-driven-finance/).
  - Payman pivot toward community banks — [BusinessWire](https://www.businesswire.com/news/home/20260520362081/en/Payman-AI-Selected-for-ICBA-ThinkTECH-Accelerator).

### Inferences
- For a small business in Dec 2026, the "production-ready" path for an agent that **spends** is a corporate card platform with agent cards, or a Stripe/PayPal merchant integration. The path for an agent that **sells API services** is x402 or MPP via a hosted facilitator (Coinbase CDP, Stripe).
- Everything protocol-level (AP2, ACP, UCP, TAP, MPP, ERC-8004) is still shifting. Building directly on these specs risks rework.

### Gaps
- No GA dates were found for Stripe Issuing for agents or Ramp Agent Cards.
- Whether Mastercard enabled all European issuers on 2 Jun 2026 is unverified.

---

## Q3. What fraud/abuse incidents or security analyses exist for agent payments?

### Takeaway
There are serious **disclosed vulnerabilities** (especially in x402 SDKs and facilitators) and **observed in-the-wild prompt-injection attempts** aimed at making agents pay. However, I found **no well-documented 2026 case of confirmed monetary loss** from an agent payment rail.

### Cited Findings
- **V12 disclosure on x402 SDKs (Oct 2026):**
  - 25 vulnerabilities, **3 critical**:
    1. A malicious API could make an agent sign a payment for its **full token balance**.
    2. The Solana facilitator accepted a transaction moving **no tokens** as valid payment.
    3. An agent could be made to sign a login message for a **different site**.
  - Fixed in the 18 Aug 2026 releases **with no security advisory** published. Upgrade to @x402/svm ≥ 2.23.0. V12 did not send live transactions.
  - Sources: [The Hacker News](https://thehackernews.com/2026/10/critical-x402-sdk-flaw-could-let.html); [CSA note 1](https://labs.cloudsecurityalliance.org/research/csa-research-note-x402-agent-payment-sdk-flaws-20261025-csa/); [CSA note 2 "Missing Advisory Trail"](https://labs.cloudsecurityalliance.org/research/csa-research-note-x402-agent-payment-sdk-flaws-20261026-csa/).
- **Academic study (USENIX Security; EPFL, Zhejiang and others):**
  - Tested **15 x402 facilitators** including Coinbase, Thirdweb, PayAI and Mogami. **All** violated at least one security rule, with 49 violations mapped to 31 distinct vulnerabilities.
  - Example: malicious metadata could make a facilitator fund and submit an arbitrary token-approval transaction.
  - Risks listed: "direct financial loss to merchants, theft of facilitator-held assets, unbounded sponsor-paid gas/fees."
  - Sources: [CryptoSlate](https://cryptoslate.com/coinbase-and-14-other-x402-facilitators-failed-security-tests-built-for-the-coming-ai-agent-economy/); [lemma brief](https://lemma.frame00.com/critical/briefs/136-x402-facilitator-verification-settlement-gap/).
  - Theme: x402 concentrates trust in the facilitator by design.
- **In-the-wild prompt injection:** Palo Alto Unit 42 observed 12 indirect prompt-injection cases against AI agents in live web traffic. One page had 24 injection attempts, and one tried to send **$5,000** to an attacker's payment page — [Unit 42](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/).
- **Lab demo:** Guardio's "Scamlexity" showed an AI browser buying from a **fake Walmart store** and auto-filling payment details without asking the user — [secure.com summary](https://www.secure.com/blog/cybersecurity/ai-shopping-agent-prompt-injection) (secondary).
- **Attack patterns:** a "deals" page hijacks checkout, an agent is redirected to a different merchant, or unauthorized gift cards are appended to the cart — [secure.com](https://www.secure.com/blog/cybersecurity/ai-shopping-agent-prompt-injection); [WorkOS](https://workos.com/blog/how-to-secure-agentic-commerce).
- **Threat signal:** Visa PERC reportedly saw a >450% increase in dark-web posts mentioning "AI Agent" in H1 2026. **Not verified** against Visa's own publication — [proof.com](https://www.proof.com/blog/the-fraud-files-agents-impersonation-and-the-identity-layer-nobody-built-july-2026).
- **x402 volume abuse:** Chainalysis linked the late-2025 x402 surge to meme-coin activity, and about half of tracked activity is classified as "gamified" — [forkast](https://forkast.news/the-x402-foundation-activated-a-27-year-old-internet-code-200-million-transactions-later-the-real-volume-is-still-tiny/).
- **ERC-8004 reputation weakness:** a developer critique calls the reputation system "broken" (Sybil-able, not wired into the x402 SDK) — [Decipher Club](https://www.decipherclub.com/erc8004-aint-working/). Most registrations are placeholders — [arXiv](https://arxiv.org/pdf/2606.26028).
- **Mitigation evidence (vendor):** Skyfire KYA + Forter reported "nearly 100%" checkout success at Jomashop without more chargebacks — [BusinessWire](https://www.financialcontent.com/article/bizwire-2026-10-19-skyfire-and-forter-enrich-trusted-agentic-commerce-decisions-at-checkout).

### Inferences
- The dominant agent-payment risk is **the agent being tricked**: prompt injection, malicious 402 responses, fake merchants. Protocol cryptography failing is not the main risk. Controls must therefore assume the LLM is compromised, which is the CSA conclusion.
- Card rails inherit chargeback and dispute rights and issuer fraud monitoring. x402 and stablecoin rails do not. This makes card-based agent spending materially safer for a business owner today.

### Gaps
- No confirmed public incident with quantified losses from an agent payment rail in 2026 was found.
- The Unit 42 report date and full details were not opened directly.
- No security analysis specific to AP2, ACP or TAP was found.

---

## Q4. Which are usable from Spain/EU today, and what EU rules apply (PSD2/PSD3 SCA, MiCA, AI Act)?

### Takeaway
From Spain, the realistic options today are:
- **card-network agent payments via Spanish banks** in the Visa Agentic Ready pilot (BBVA, CaixaBank, Bankinter, Abanca) and Mastercard Agent Pay (Santander tests). These are pilots, not something a business can sign up for directly;
- **Stripe's Agentic Commerce Suite / SPTs**, reportedly available in ~32 European countries on preview APIs;
- **crypto rails (x402/USDC, MPP)**, which work technically anywhere and have an EU-licensed intermediary in Crossmint (MiCA CASP, CNMV, Jun 2026).

Google UCP checkout (US/CA/AU) and ChatGPT Instant Checkout (US, discontinued) are **not** available in the EU. Stripe Issuing for agents (private preview) and Ramp Agent Cards (EEA claimed, unverified) are uncertain.

Regulation: PSD2 SCA still applies to agent-initiated card or bank payments, and passkeys are the industry's answer. PSD3/PSR is agreed but not yet applicable. MiCA governs stablecoin service providers but does not address agents. The AI Act's high-risk rules are delayed to Dec 2027 and do not specifically target agent spending.

### Cited Findings
- **Spanish banks live in pilots:** BBVA, CaixaBank, Bankinter and Abanca completed Visa agent transactions in the 2 Jul 2026 European rollout — [El Español](https://www.elespanol.com/invertia/empresas/banca/20260702/bbva-caixabank-bankinter-abanca-completan-visa-transaccion-agente-ia-piloto-europeo/1003744308386_0.html). CaixaBank used real card data with Visa tokenisation, ID verification and fraud monitoring — [FinTech Futures](https://www.fintechfutures.com/ai-in-fintech/caixabank-ai-agent-payment-visa). Santander completed Europe's first Mastercard Agent Pay transaction in Mar 2026 in a controlled environment — [Shatale](https://shatale.com/blog/mastercard-agent-pay-visa-intelligent-commerce). A Spanish regional article from 25 Nov 2026 covers "who controls the purchase" — [MiCiudadReal](https://www.miciudadreal.es/2026/11/25/los-pagos-con-agentes-de-ia-dan-sus-primeros-pasos-en-espana-quien-controla-la-compra/) (not read in full).
- **LatAm:** the Santander + Visa pilot ran in AR, BR, CL, MX and UY in Mar 2026 — [Santander](https://www.santander.com/en/press-room/press-releases/2026/03/santander-and-visa-deliver-latin-americas-first-end-to-end-payments-powered-by-ai-agents). Visa Agentic Ready extended to LatAm in Apr 2026 — [monocular](https://monocular.substack.com/p/visas-agentic-ready-expansion-to).
- **Stripe EU:** SPTs are available in "US, Canada and 32 European countries and territories, on preview API versions". Sources conflict — [swell.is](https://www.swell.is/content/best-agentic-commerce-platforms).
- **Not available in the EU:** Google UCP checkout is eligible in US, Canada and Australia only — [Google Merchant Center](https://support.google.com/merchants/answer/16837055?hl=en). ChatGPT Instant Checkout was US-only and is now retired — [OpenAI](https://openai.com/index/buy-it-in-chatgpt/); [Exploding Topics](https://explodingtopics.com/blog/agentic-commerce-protocol). The Crossmint Visa agentic card API covers US-issued cards only — [Crossmint](https://www.crossmint.com/announcement/agentic-cards-api-launch-visa-basistheory).
- **MiCA:** Crossmint Europe S.L. was authorised as a MiCA CASP by the CNMV on 26 Jun 2026 — [rootdata](https://www.rootdata.com/projects/detail/Crossmint?k=NTIzNw%3D%3D). EU-issued stablecoins are e-money tokens under MiCA — [eco.com](https://eco.com/support/en/articles/14839404-stablecoin-payments-for-ai-agents). About 98.6% of machine payments settle in USDC — [ChainUp](https://www.chainup.com/blog/visa-ai-agents-stablecoins-dual-rail-payments/). MiCA regulates CASPs but "does not address agents", and its single-accountable-CASP liability model sits awkwardly with agents deployed on top — [Cointegrity](https://cointegrity.substack.com/p/who-is-the-client-when-the-client). MiCA, the GENIUS Act and the AI Act do not directly address machine-to-machine payments (Keyrock, cited in) — [coininsider](https://www.coininsider.org/news/stablecoins-ai-agents-payment-rail/).
- **PSD2/PSD3 SCA:**
  - Agent-based payment models "remain subject to PSD2 and the RTS requirements concerning SCA", with no special regime — [Osborne Clarke](https://www.osborneclarke.com/insights/agentic-payments-new-challenge-europes-payments-ecosystem).
  - PSD3 and PSR were provisionally agreed on **27 Nov 2025**, with OJ publication expected in H1 2026 and application about 18 months later. Delegated Regulation 2018/389 stays the operative SCA text until then — [Chambers](https://chambers.com/articles/psd3-psr-eu-deal-on-harmonisation-and-consumer-transparency); [sixteenpillars](https://sixteenpillars.com/strong-customer-authentication-under-psd3-psr-what-changes-in-your-auth-sta/).
  - **Conflict:** one source claims PSD3 applied from Jan 2026, which looks wrong — [nhimg](https://nhimg.org/psd2-psd3-strong-customer-authentication-guide).
  - The PSR gives **delegated SCA** an express legal basis but classifies it as **outsourcing** (EBA guidelines and DORA apply), and PSPs stay liable for SCA failures — [Lexology on EBA opinion](https://www.lexology.com/library/detail.aspx?g=4f939dd3-26e0-45e8-9747-36daabafa935); [Okay](https://okaythis.com/blog/strong-customer-authentication-under-psd3-and-psr-key-discussions-to-watch).
  - Worldline says the industry must establish how SCA applies when an authorised agent acts for the customer — [Worldline](https://worldline.com/en/home/main-navigation/resources/blogs/2026/agentic-payments-the-next-evolution-of-commerce-and-a-new-role-for-financial-institutions).
  - Reply points to **A2A Variable Recurring Payments**: one SCA to set a scoped mandate, then later in-scope payments without fresh SCA — [Reply](https://www.reply.com/en/strategy-and-business-model-transformation/agentic-checkout-beyond-the-hype).
  - Visa positions **Payment Passkeys** as its SCA-compliant method for agent purchases — [Visa UK](https://www.visa.co.uk/about-visa/newsroom/press-releases.3457328.html).
- **EU AI Act:**
  - The Digital Omnibus delays Annex III high-risk obligations to **2 Dec 2027** and Annex I to **2 Aug 2028**. Parliament adopted it on 16 Jun 2026 and the Council on 29 Jun 2026; it entered into force on 27 Jul 2026 — [Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/); [CSA](https://labs.cloudsecurityalliance.org/research/csa-research-note-eu-ai-act-omnibus-vii-deadline-delay-20260/).
  - Article 50 transparency obligations apply from 2 Aug 2026 — [usercentrics](https://usercentrics.com/knowledge-hub/eu-ai-act-high-risk-delay-article-50-transparency-consent/).
  - No AI Act text specific to agents spending money was found. The deployer is generally responsible for outcomes (dev-blog reading, unverified) — [dev.to](https://dev.to/kavinkimcreator/when-your-agent-pays-who-is-liable-the-delegation-chain-is-the-only-legal-answer-3e5h).

### Inferences
- **For a Spanish SME owner today:** the safest compliant route for an agent that *spends* is a business card or virtual-card product from an EU-licensed issuer, or the business's own bank card in passkey-authenticated agentic flows as banks roll them out. Crypto x402 is technically usable but has no chargebacks, and the operator would carry MiCA/CASP and tax considerations.
- **Liability:** under PSD2 an agent payment authorised with the user's SCA is likely treated as the user's own authorised payment, so a business could have weak refund claims if its own agent overspends. This is an inference; no EU authority guidance on agent-initiated payments was found.
- The AI Act is **not** the binding constraint on agent payments in 2026–27. PSD2 SCA and MiCA are the binding constraints.

### Gaps
- No EBA, ECB or European Commission document **specifically** about AI-agent-initiated payments was found.
- No Banco de España or CNMV guidance on agents was found.
- Not confirmed:
  - whether Stripe Issuing for agents, Ramp Agent Cards, Coinbase Agentic Wallets, Skyfire, Payman or Nevermined accept Spanish businesses;
  - Circle/USDC's MiCA status (believed to be an EMT via Circle's French EMI licence, but not verified in this session).
- The final OJ publication date of PSD3/PSR could not be confirmed.
- No details were found on Spain's AESIA (AI supervisory agency) role regarding agents.
