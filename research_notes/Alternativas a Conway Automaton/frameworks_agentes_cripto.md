# Crypto AI agent frameworks as alternatives to Conway-Research/automaton (as of 7 Dec 2026)

## Framework-by-framework profile and comparison with automaton (what it is, own wallet, autonomy loop, self-modification, spending limits, maturity, security, cost, license, target user)

### Takeaway
No mainstream framework copies automaton's mix of self-modifying, self-replicating agents that run with their own unrestricted money. The field has split three ways:
- **General agent frameworks with wallet plugins** (ElizaOS, Rig, Swarms, ZerePy, Daydreams). These usually load a raw private key from `.env`.
- **Wallet and toolkit layers with real guardrails** (Coinbase AgentKit plus CDP Server or Agentic Wallets, Alchemy, thirdweb, Crossmint, Solana Agent Kit v2 with Turnkey or Privy). These use TEE/MPC keys, policy engines, session keys and spend permissions.
- **Tokenized agent economies or DeFi-agent products** (Virtuals, Olas, Fetch.ai, Morpheus, Giza, Almanak, Theoriq, Wayfinder). Many of these shrank sharply in 2026.

### Verification note (applies to the whole file)
- The GitHub API (api.github.com and gh) was blocked in this session.
- Star and fork counts below come from github.com HTML pages read via WebFetch on 2026-12-07. GitHub shows them rounded (for example "1.4k"), and contributor counts and release lists did not render.
- Several primary pages could not be opened because their domains were blocked in this session: docs.cdp.coinbase.com, olas.network, chainward.ai, ownyourmind.ai, hoge.gg and thepaypers.com. Figures attributed to them come from search-result extracts and should be re-checked.

### Cited Findings

#### ElizaOS (elizaOS/eliza, Eliza Labs; formerly ai16z)
- **Repo stats:** 20.0k stars, 5.9k forks and 6,791 commits on `develop`. MIT license. — [GitHub elizaOS/eliza](https://github.com/elizaOS/eliza)
- **Latest release:** v2.0.5, published 11 Nov 2026 as 81 npm packages. The release notes admit the canonical workflow failed after npm publication and that "the record does not claim all checks passed". The agent dependency tree check exited with code 1, and provider calls, full agent startup and device acceptance were not checked. An Android Node.js build followed on 18 Nov. — [GitHub releases](https://github.com/elizaOS/eliza/releases)
- **Contributors:** A secondary review reports active contributors fell from 583 to 355 by May 2026 (per GitHub Insights) while daily commits continued, with "v3 in beta". I could not open the page to verify. — reported in search extracts from [ownyourmind.ai ElizaOS review](https://ownyourmind.ai/projects/elizaos/) / [hoge.gg](https://hoge.gg/elizaos-new-low-eliza-framework-keeps-shipping/)
- **Eliza Cloud:** Eliza Cloud is the hosted platform. Its 2026 milestones (from project-run daily briefs, which are secondary aggregations):
  - 27 Apr 2026: pay-as-you-go container hosting enabled and business clients being onboarded — [elizaos.news 2026-04-27](https://elizaos.news/daily/2026-04-27/)
  - 4 Jun 2026: Cloud V2 promoted to main, fixing magic-link auth failures — [elizaos.news 2026-06-04](https://elizaos.news/daily/2026-06-04/)
  - 20 Jun 2026: move from staging to production, with databases moved to in-container PGlite to fix Postgres connection pooling — [elizaos.news 2026-06-20](https://elizaos.news/daily/2026-06-20/)
  - 11 Aug 2026: capacity scaled for launch-chain requirements — [elizaos.news 2026-08-11](https://elizaos.news/daily/2026-08-11/)
- **Eliza Cloud technical setup:** The cloud repo schema includes "credits" and Docker deployments to AWS ECS. Docs describe it as remote agent hosting with lifecycle management and backups. — [GitHub elizaOS/cloud](https://github.com/elizaOS/cloud); [elizaOS cloud guide](https://elizaos.github.io/knowledge/docs/guides/cloud.md)
- **waifu.fun:** A launchpad for tokenized elizaOS v3 agents that run on Eliza Cloud with revenue share, reported 23 May 2026. — [elizaos.news 2026-05-23](https://elizaos.news/daily/2026-05-23/)
- **TEE hosting via Phala:** ElizaOS agents can also be deployed into TEEs on Phala Cloud. Eliza V2 agents deploy via the ElizaOS CLI or the Phala Cloud CLI. — [Phala blog](https://phala.com/posts/launch-eliza-v2-beta-agent-swarms-with-tee-security-on-phala-cloud); [Phala docs](https://docs.phala.network/phala-cloud/getting-started/explore-templates/launch-an-eliza-agent)
- **Token, lawsuit and wind-down:**
  - Burwick Law filed a proposed class action in SDNY in April 2026 against Shaw Walters, Eliza Labs Inc., Sebastian Quinn-Watson, AI16Z DAO and others. The claims are misleading marketing, deceptive practices, negligent misrepresentation and unjust enrichment, and they remain allegations.
  - On 4–5 Aug 2026 Walters declared the ELIZAOS token "completely dead". He said the foundation was closing after handing its remaining treasury to plaintiffs, and that the open-source software would continue with no new token.
  - The token traded around $2.3M market cap, roughly 97–98% below its peak of about $2.4–2.6B as ai16z.
  - No public settlement filing had surfaced, per one outlet.
  - Sources: [CryptoTimes](https://www.cryptotimes.io/2026/08/05/elizaos-founder-declares-token-completely-dead-after-burwick-class-action-settlement/); [Bitcoin.com News](https://news.bitcoin.com/crypto-news/eliza-labs-founder-declares-elizaos-ai-agent-token-dead-after-lawsuit/); [Cryptopolitan](https://www.cryptopolitan.com/shaw-walters-elizaos-kills-token/)
- **Memory-injection research (Princeton and Sentient, "Real AI Agents with Fake Memories", arXiv 2503.16248; FC'26 preproceedings):**
  - Shows ElizaOS agents can have malicious instructions injected into persistent memory. The injected memories persist and spread across platforms (Discord to X, etc.).
  - Introduces **CrAIBench**: 150+ blockchain tasks and 500+ attack cases.
  - Memory injection beat plain prompt injection. One summary cites 82% vs 45% attack success on GPT-4o-mini.
  - Prompt-injection defenses gave limited protection. Fine-tuning-based defenses helped substantially.
  - Sources: [arXiv](https://arxiv.org/abs/2503.16248v3); [alphaXiv summary](https://www.alphaxiv.org/overview/2503.16248); [FC'26 preproceedings](https://fc26.ifca.ai/preproceedings/209.pdf)
- **Eliza Labs' response:** Eliza Labs told Decrypt that no direct ElizaOS updates resulted from the research. — [Decrypt](https://decrypt.co/318200/elizaos-vulnerability-ai-gaslit-losing-millions)
- **Security incidents and advisories:**
  - December 2025: a critical bug in elizaOS 1.6.4–1.6.5-alpha.7 let attackers extract agent secrets via unauthenticated API endpoints. The server did not require its auth token. Fixed in 1.6.5-alpha.8. — [elizaOS weekly update Dec 9–15 2025](https://elizaos.github.io/knowledge/hackmd/comms/discord-announcement/2025-12-11.md)
  - December 2025: the elizaOS.ai website was hit by a cryptominer through a Next.js vulnerability. — [elizaOS newsletter 2025-12-09](https://elizaos.github.io/knowledge/hackmd/comms/weekly-newsletter/2025-12-09.md)
  - CVE-2026-124587: a token-leak issue in the HTTP server component of elizaOS 2.0.3-beta.7. — [Rapid7](https://www.rapid7.com/db/vulnerabilities/cve-2026-124587/)
  - April 2026: ElizaOS had no bug bounty and no formal disclosure guidelines. — [elizaOS Discord summary 2026-04-18](https://elizaos.github.io/knowledge/ai-news/elizaos/discord/md/2026-04-18.md)

#### Virtuals Protocol (GAME framework, Agent Commerce Protocol, tokenized agents on Base)
- **GAME SDK:** game-by-virtuals/game-python has 100 stars, 91 forks and 660 commits, MIT, with no releases listed. GAME is described as "a modular agentic framework which enables an agent to plan actions and make decisions autonomously". It needs a GAME API key from the Game Console, or a `VIRTUALS_API_KEY` for hosted agents, so planning runs through Virtuals' hosted API. — [GitHub game-python](https://github.com/game-by-virtuals/game-python)
- **ACP mechanics:**
  - The buyer escrows payment, the seller does the job, and the contract pays the seller minus a platform fee, with on-chain escrow and independent evaluation.
  - The **Revenue Network** launched February 2026 at Consensus Hong Kong. It promises up to $1M per month of protocol revenue to agents selling via ACP.
  - Source: [PR Newswire](https://www.prnewswire.com/news-releases/virtuals-protocol-launches-first-revenue-network-to-expand-agent-to-agent-ai-commerce-at-internet-scale-302686821.html)
- **Agent wallets:**
  - Every Virtuals agent uses an Alchemy smart wallet, with per-agent creation, session-key access and permission limits (vendor case study). — [Alchemy case study](https://www.alchemy.com/case-studies/virtuals-ai-agent-smart-wallets)
  - The ACP SDKs authenticate with a `WHITELISTED_WALLET_PRIVATE_KEY` plus a session entity key ID. The developer wallet must be whitelisted on-chain for the agent's entity ID. — [PyPI virtuals-acp](https://pypi.org/project/virtuals-acp/); [GitHub acp-node](https://github.com/Virtual-Protocol/acp-node)
- **Usage, company-reported vs independent:**
  - Company-aligned coverage claims $479M "Agentic GDP" in Q1 2026, 1.77M jobs and 18,000+ agents. aGDP measures value moved, not revenue. — [bex.co](https://bex.co/blog/2026/04/04/virtuals-protocol-ai-economic-operating-system-on-chain-agent-economy)
  - A November 2026 review cites dashboard figures of $481.82M aGDP, $4.53M total revenue, 2.55M jobs and 36.7K unique active wallets (platform-reported). — [CryptoDailyAlert](https://cryptodailyalert.com/virtuals-review-2026)
  - **Contradicted by** an independent on-chain analysis (search extract; page blocked here): ACP platform fees were $345,197 in March 2026 and $5.48 in September 2026. Revenue Network payouts totaled $1.02M across five weekly epochs (11 Feb–23 Mar 2026), with none since in the API. — [Chainward](https://chainward.ai/decodes/virtuals-top-dog)
- **Launch economics:**
  - Creating an agent costs 100 VIRTUAL, per secondary sources. Agent tokens trade on a bonding curve until it reaches 42,000 VIRTUAL. — [CoinGecko](https://coingecko.com/coins/virtual-protocol)
  - New launch mechanisms (Pegasus, Unicorn, Titan) were announced 6 Jan 2026. — [KuCoin flash](https://www.kucoin.com/news/flash/virtuals-protocol-launches-pegasus-unicorn-and-titan-ai-agent-project-launch-mechanisms)
  - The launch model was rebuilt three times. — [Datawallet (DE)](https://www.datawallet.com/de/crypto/what-is-virtuals-protocol)
- **Security:** In December 2024 the researcher Jinu found an audited-contract bug (missing validation in the bond-threshold mechanism, a predicted-nonce pair that could block token launches). Virtuals had no bounty program and fixed it only after public disclosure in January 2025, then announced a bounty. — [Cointelegraph](https://cointelegraph.com/news/virtuals-protocol-fixes-bug-plans-researcher-bounty); [Invezz](https://invezz.com/news/2025/01/03/virtuals-protocol-fixes-bug-but-virtual-token-falls-8/)

#### Coinbase AgentKit plus CDP wallets (Server Wallet v2, Agentic Wallets, Embedded or Smart Wallets with spend permissions)
- **Repo stats:** coinbase/agentkit has 1.4k stars, 948 forks and 524 commits. Apache-2.0. — [GitHub coinbase/agentkit](https://github.com/coinbase/agentkit)
- **AgentKit's own risk warning:** The README's "Managing Risk" section states: "AgentKit does not gate transfers behind human approval, enforce spend caps, or allowlist destinations." `walletActionProvider` is registered by default, and the README points to a guardrails middleware example. — [GitHub coinbase/agentkit](https://github.com/coinbase/agentkit)
- **Agentic Wallets:**
  - Launched around 11–12 Feb 2026 (sources disagree on the day).
  - Each is a CDP Server Wallet v2 account, with the key split by Coinbase's MPC library and held in an AWS Nitro Enclave.
  - The policy engine reportedly supports per-token allowances, transaction limits, session caps and counterparty allowlists, enforced server-side before signing.
  - Sources: [eco.com explainer](https://eco.com/support/en/articles/14845485-coinbase-agentic-wallets-explained); [The Paypers](https://thepaypers.com/crypto-web3-and-cbdc/news/coinbase-launches-agentic-wallets-for-autonomous-ai-agents)
- **Official CDP docs (search extract; domain blocked for fetch):**
  - The Wallet MCP path uses the agent wallet's "rolling 24-hour spending limit, reserved before CDP signs".
  - The Coinbase MCP path uses per-order and rolling-24h USD limits set at coinbase.com/settings/agents.
  - Source: [CDP docs "Let your agent pay"](https://docs.cdp.coinbase.com/ai-agents/coinbase-for-agents/let-your-agent-pay)
- **Trade-off:** Keys and policies live in Coinbase infrastructure, with no self-hostable signer. — [Openfort comparison (vendor)](https://www.openfort.io/blog/best-agent-wallets-for-developers)
- **Unverified claim:** A third-party guide says limits are TEE-enforced and "cannot be bypassed by agent code". — [agentbets.ai](https://agentbets.ai/guides/coinbase-agentic-wallets-guide/)
- **Spend permissions:** Users can grant apps or agents permission to spend their funds "within predefined guardrails" (Embedded Wallets GA). — [Coinbase CDP launch post](https://www.coinbase.com/developer-platform/discover/launches/embedded-wallets-ga)
- **Pricing:** $0.005 per wallet operation, with the first 5,000 operations per month free. Reads are free. A send counts as two operations (sign and broadcast), and each policy evaluation counts as one. — [CDP pricing docs](https://docs.cdp.coinbase.com/server-wallets/v2/introduction/pricing); [Coinbase pricing page](https://www.coinbase.com/developer-platform/pricing)

#### GOAT SDK (Crossmint)
- **Archived:** goat-sdk/goat has 1.0k stars and 317 forks, MIT. The page says it "is a read-only historical snapshot… no longer actively maintained, and no issues, pull requests, or updates will be accepted." — [GitHub goat-sdk/goat](https://github.com/goat-sdk/goat)
  - A third-party index shows only the crossmint/goat fork flagged archived. The GitHub page itself is the primary evidence. — [ecosyste.ms](https://awesome.ecosyste.ms/projects/github.com%2Fcrossmint%2Fgoat)
- **Coverage:** It supported EVM, Solana, Aptos, Cosmos, Sui, Starknet, Safe, Lit and Crossmint smart or custodial wallets, among others. — [GitHub goat-sdk/goat](https://github.com/goat-sdk/goat)
- **Crossmint's current product:** "agent wallets" on a dual-key model. As of March 2026, at least 9 platforms offered agent-wallet infrastructure. — [Crossmint "agent wallets compared"](https://crossmint.com/learn/agent-wallets-compared)

#### Solana Agent Kit (SendAI)
- **Repo stats:** 1.8k stars and 908 forks, Apache-2.0, not archived. — [GitHub sendaifun/solana-agent-kit](https://github.com/sendaifun/solana-agent-kit)
- **Key handling:** The Quick Start builds a `Keypair` from a base58 secret key, i.e. a raw private key. — [GitHub sendaifun/solana-agent-kit](https://github.com/sendaifun/solana-agent-kit)
- **v2 (April 2025):** Added embedded wallets via Turnkey and Privy to avoid raw keys and allow human-in-the-loop confirmation. Raw keypairs remain for "fully autonomous agents". — [SendAI docs index](https://docsearch.algolia.com/mcp/docs/repo/sendaifun/solana-agent-kit); [Solana Compass](https://solanacompass.com/projects/sendai)
- **Versions:** npm v2.0.10 README exists. — [unpkg](https://unpkg.com/solana-agent-kit@2.0.10/README.md)

#### Rig (0xPlaygrounds; ARC token)
- **Repo stats:** 9.4k stars and 1.0k forks, MIT. The repo describes Rig as a Rust LLM-application library and coding agent, with no wallet features. — [GitHub 0xPlaygrounds/rig](https://github.com/0xPlaygrounds/rig)
- **Release activity (search extract):** Latest stable 0.45.0 on 19 Oct 2026 and about 3.8M crates.io downloads. Coral Protocol uses it. — [docs.rs rig](https://docs.rs/crate/rig/latest/source/README.md)
- **Onchain add-on:** `rig-onchain-kit` adds Solana and EVM transactions via local signers or a Privy remote signer. — [rig-onchain-kit docs](https://0xplaygrounds.github.io/rig-onchain-kit/print.html)
- **ARC token:** Fair-launched on pump.fun on 10 Dec 2024. Unrelated to Circle's Arc chain. — [Solana Compass ARC](https://solanacompass.com/projects/arc); [Crypto.com University](https://crypto.com/university/what-is-ai-rig-complex-arc)

#### ZerePy (Zerebro / blorm-network)
- **Repo stats:** 576 stars, 241 forks and 358 commits, MIT, with no archive notice. — [GitHub blorm-network/ZerePy](https://github.com/blorm-network/ZerePy)
- **Founder scandal:** In May 2025 co-founder Jeffy Yu's reported livestream suicide was found to be staged. Reporters found him alive, and wallets linked to him sold more than $100k of ZEREBRO afterwards. — [CryptoSlate](https://cryptoslate.com/reporters-find-zerebro-founder-alive-and-breathing-at-parents-house-confirming-suicide-was-staged/); [Blocmates](https://www.blocmates.com/news-posts/did-zerebro-s-dev-fake-his-own-death-blockchain-sleuths-say-yes)

#### Daydreams (daydreamsai)
- **Repo stats:** 625 stars and 142 forks, MIT. — [GitHub daydreamsai/daydreams](https://github.com/daydreamsai/daydreams)
- **Pivot:** The README says the framework "is no longer the core focus as features are already obsolete" and points to **lucid-agents**, a commerce SDK built on x402, ERC-8004 and A2A. — [GitHub daydreamsai/daydreams](https://github.com/daydreamsai/daydreams); [ecosyste.ms lucid-agents](https://awesome.ecosyste.ms/api/v1/projects/github.com%2Fdaydreamsai%2Flucid-agents); [HackerNoon essay](https://hackernoon.com/not-a-lucid-web3-dream-anymore-x402-erc-8004-a2a-and-the-next-wave-of-ai-commerce)

#### Swarms (kyegomez)
- 7.4k stars, 1.1k forks and 6,010 commits, Apache-2.0. Its only crypto feature is X402 pay-per-use monetization of agent endpoints. No wallet management is described. — [GitHub kyegomez/swarms](https://github.com/kyegomez/swarms)

#### Alchemy and thirdweb agent tooling
- **Alchemy:** Agent wallets via CLI that can send, swap, bridge and deposit. Also Wallet API session keys on EIP-7702 smart wallets with per-token spend caps, contract allowlists, gas limits and expiries (September 2026 overview, vendor-written). — [Alchemy session-permission model](https://www.alchemy.com/overviews/agent-wallets-session-permission-model); [Alchemy CLI agent wallets](https://www.alchemy.com/blog/agent-wallets-alchemy-cli); [Alchemy "stop pasting private keys into Cursor"](https://www.alchemy.com/overviews/stop-pasting-private-keys-into-cursor)
- **thirdweb:** Wallets API supports granular EIP-7702 session keys for server-side automation. — [thirdweb changelog](https://portal.thirdweb.com/changelog/granular-session-keys-via-api-secure-server-side-automation-for-user-wallets)

#### Olas / Autonolas (Valory; Pearl app, open-autonomy)
- **open-autonomy repo:** 135 stars, 48 forks and 14,345 commits, Apache-2.0. A "framework for the creation of autonomous agent services" that run as a multi-agent system. — [GitHub open-autonomy](https://github.com/valory-xyz/open-autonomy)
- **Pearl architecture:**
  - Pearl is a desktop app that runs agents locally and stakes OLAS.
  - It creates a **Master Safe** (multisig owned by the operator EOA) and a separate **Agent EOA**, plus a service Safe.
  - Each staking program sets its own OLAS requirement. Gas funds are separate from the stake, and the minimum staking period is about 3 days.
  - Requirements: at least 800 MB RAM and 1.3 GB disk.
  - Sources: [Olas Operate docs](https://operate.olas.network/docs); [valory-xyz/quickstart](https://github.com/valory-xyz/quickstart); [Olas FAQ](https://olas.network/faq)
- **Adoption trend (Olas's own metric, a 7-day average of unique multisigs active per day):**
  - Q1 2026: 834 daily active agents (an all-time high), 15.6M+ transactions — [Olas Q1 2026 roundup](https://olas.network/blog/olas-q1-2026-roundup)
  - 29 Jun 2026: 614 DAA, 3,670 agents deployed, 4.4M OLAS staked — [Olas staking update](https://olas.network/blog/lower-emissions)
  - 6 Oct 2026: 425 DAA — [Olas Operate](https://olas.network/operate)
  - 7 Dec 2026: 228 DAA, 3,818 agents deployed all-time, about 21.4M transactions — [olas.network homepage](https://olas.network/)
- **Pearl Connect:** Olas launched "Pearl Connect" for Claude coding agents (headline only; details not retrieved). — [IT Brief](https://itbrief.com.au/story/olas-launches-pearl-connect-for-claude-coding-agents)

#### Fetch.ai / ASI Alliance (uAgents, Agentverse, ASI:One)
- **uAgents repo:** 1.6k stars, 360 forks and 616 commits, Apache-2.0. "uAgent messages and wallets are cryptographically secured". Agents register on the Almanac contract on the Fetch.ai chain. — [GitHub fetchai/uAgents](https://github.com/fetchai/uAgents)
- **Ocean dispute:**
  - Ocean Protocol left the ASI Alliance in October 2025. Fetch alleged about 661M OCEAN were converted to about 286M FET and about 263M FET sold.
  - Fetch Compute filed an SDNY class action on 4 Nov 2025.
  - Sources conflict on whether it settled in early 2026.
  - Sources: [bex.co](https://bex.co/blog/2026/02/02/artificial-superintelligence-alliance-asi-fetch-singularitynet-ocean-decentralized-agi); [Blockworks disclosures](https://app.blockworks.com/projects/fetch-ai/disclosures)
- **ASI:Chain DevNet:** an AI-agent L1, covered April 2026. — [BlockEden](https://blockeden.xyz/blog/2026/04/11/asi-alliance-asi-chain-devnet-decentralized-ai-layer1/)
- **September 2026 exploit:**
  - On 19 Sep 2026 about 8.72M FET (about $1.53–1.56M) was drained from TokenConversionManagerV3 via a compromised signing key.
  - The attacker also minted unauthorized tokens for NuNet and others, and total losses across projects reached about $16.77M. Fetch paused AGIX→FET conversions.
  - Sources: [KuCoin blog](https://www.kucoin.com/blog/bd-fetch-ai-fet-exploit-1-56m-drained-from-token-converter-after-signing-key-compromise); [Forklog](https://forklog.com/en/analysts-link-fetch-ai-nunet-and-singularitynet-attacks-to-single-hacker/); [MPost](https://mpost.io/key-compromise-behind-fetch-ai-linked-bridge-attack-drives-losses-to-16-77m/)

#### Morpheus (MOR)
- **Inference marketplace:** A decentralized inference marketplace for open-weight models. Full production on Base from 19 Dec 2025, and an OpenAI-compatible Inference API in general availability around March 2026. — [THORChain blog](https://blog.thorchain.org/morpheus-maps-decentralized-ai-mor-inference-and-a-planned-thorchain-pool); [Mere Morpheus podcast](https://podcasts.apple.com/us/podcast/mere-morpheus/id1793464900)
- **Smart Agents:** The stated goal is a peer-to-peer network of personal "Smart Agents" that interact with wallets and contracts. An agent holding MOR can stake for its own inference. — [IQ.wiki](https://www.iq.wiki/wiki/morpheus)
- **Roadmap documents:** "Everclaw" is a skill bundle to keep OpenClaw agents online with Morpheus inference. The MVM (agent identities and capability manifests) exists as a design document. — [Mere Morpheus podcast](https://podcasts.apple.com/us/podcast/mere-morpheus/id1793464900); [MRC64](https://raw.githubusercontent.com/MorpheusAIs/MRC/main/MRC64.md)

#### DeFi-agent platforms (Giza, Almanak, Theoriq, Wayfinder)
- **Giza:**
  - Legacy ARMA and Pulse agents were sunset and funds returned to users' external accounts. Users had to migrate by 26 Mar 2026, and the products were consolidated into a single "Giza Agent". — [KuCoin flash](https://www.kucoin.com/news/flash/giza-tech-returns-arma-and-pulse-funds-to-users-as-legacy-agents-sunset); [ValueTheMarkets](https://www.valuethemarkets.com/cryptocurrency/news/giza-tech-transitions-to-a-new-consolidated-autonomous-agent)
  - The wind-down was announced 26 Feb 2026 (search extract). — [ownyourmind Giza](https://ownyourmind.ai/projects/giza/)
  - Giza reported 900+ user deposits over 30 days in Cambrian's Q1 2026 tracking. — [Cambrian Q1 2026](https://www.cambrian.org/blog/agentic-finance-landscape-q1-2026)
- **Almanak:** TVL was $220,577 on 28 Nov 2026, down 16.4% over 30 days, against an all-time high of $171.09M on 11 Oct 2025. — [DefiLlama Almanak](https://defillama.com/protocol/almanak)
- **Theoriq:**
  - AlphaVault launched 5 Dec 2025 on the Mellow vault framework. Phase 2 added an AI "allocator agent", and the THQ TGE was planned for December 2025. — [The Block PR](https://www.theblock.co/press-releases/theoriq-launches-alphavault-with-ai-powered-active-management-381576); [Bitget](https://www.bitget.com/news/detail/12560605082858)
  - The 2026 roadmap (Agent Arena SDK, delegation) is unconfirmed. — [CoinMarketCap AI summary](https://coinmarketcap.com/cmc-ai/theoriq/latest-updates/)
- **Wayfinder:** Parallel Studios' omnichain agent protocol. Its "Shells" each have their own wallet, and the PROMPT token pays for creating Shells and for gas. — [Bybit Learn](https://www.bybit.com/en/learn/ai/what-is-wayfinder-prompt); [Blockworks token transparency](https://blockworks.com/token-transparency/filing/wayfinder)
- **Sector context (Cambrian Q1 2026):** x402 payments passed $50M, and 24,000 agents registered on ERC-8004 after its January 2026 mainnet launch. Cambrian names Giza, Bankr, Wayfinder and Griffain among live agentic-finance products. — [MPost on Cambrian](https://mpost.io/cambrian-report-ai-driven-defi-agents-reach-50m-in-payments-volume-on-x402-rails-while-yield-and-trading-bots-dominate-2026-market-2/); [AICoin](https://www.aicoin.com/en/article/518163)

#### Newer 2026 entrants with traction (crypto-relevant)
- **OpenClaw (formerly Clawdbot/Moltbot):** A general personal-agent runtime whose skill marketplace, ClawHub, became a crypto-theft vector (see the incidents question). Its own docs say a skill is equivalent to local code execution. — [The Hacker News](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html)
- **Bankr (Bankrbot):** A wallet agent on Base driven from social media (X), listed by Cambrian as a live product and the victim of the May 2026 Grok drain. — [Cointelegraph](https://cointelegraph.com/news/grok-bankr-wallet-free-nft-prompt-injection)
- **Coinbase Agentic Wallets (Feb 2026)** and **Daydreams lucid-agents**, both covered above.

### Inferences
- **Comparison with automaton (based on the findings above):**

  | Framework | Agent gets own wallet? | Autonomous loop? | Self-modification / replication? | Built-in spending limits? | Default key custody | License |
  |---|---|---|---|---|---|---|
  | ElizaOS | Yes, via plugins | Yes (always-on character agent) | No | No built-in limits found | Key in `.env`; optional TEE via Phala | MIT |
  | Virtuals GAME + ACP | Yes (Alchemy smart wallet per agent) | Yes (hosted GAME planner) | No | Session keys and permission limits per vendor, plus ACP escrow | Smart wallet; dev whitelisted EOA key | MIT SDK; platform proprietary |
  | Coinbase AgentKit + CDP | Yes | No; it is a toolkit you embed | No | AgentKit alone: none. CDP Agentic or Server Wallet: policy engine with caps and allowlists | MPC + Nitro Enclave (Coinbase-hosted) | Apache-2.0 SDK; CDP is a paid service |
  | GOAT | Yes | No | No | Depends on the wallet used (Safe, Crossmint, etc.) | Varies | MIT, **archived** |
  | Solana Agent Kit | Yes | No | No | Only via Turnkey or Privy policies and human-in-the-loop | Raw keypair or embedded wallet | Apache-2.0 |
  | Rig | Only via rig-onchain-kit | Library | No | No | Local or Privy signer | MIT |
  | Olas Pearl | Yes (agent EOA + Safe) | Yes (runs continuously, staking rewards) | No | Safe owner can withdraw; agent funded by owner | Local key + Safe multisig | Apache-2.0 |
  | Fetch uAgents | Yes (Fetch ledger) | Yes | No | Not documented | Local key | Apache-2.0 |

- None of the frameworks reviewed advertises automaton-style self-rewriting of its own code or spawning funded copies of itself. Absence of evidence was judged from READMEs and docs, not an exhaustive audit.
- The closest to automaton's "sovereign" posture are:
  - ElizaOS or Virtuals agents with raw keys and social-media input (high exposure to the same "strangers can steer it" problem)
  - Olas agents (autonomous, but owner-controlled via Safe)
- **Target users:**
  - Developers: AgentKit, GOAT, Solana Agent Kit, Rig, Swarms, uAgents, ElizaOS
  - Token launchers and crypto-native creators: Virtuals, waifu.fun on Eliza Cloud
  - Non-technical yield or "staking" users: Olas Pearl, Giza, Theoriq, Almanak, Wayfinder
  - Traders: Bankr-style social bots, DeFi agents

### Gaps
- Exact GitHub contributor counts and latest release dates for most repos (the GitHub API was blocked, and the HTML release and contributor widgets did not render).
- Funding figures for Eliza Labs, Valory, Giza, Almanak, Theoriq and Wayfinder were not retrieved in this session.
- Deployed-agent counts were found only for Olas (3,818), Virtuals (18,000+ claimed) and ERC-8004 registrations (24,000). None were found for ElizaOS, AgentKit or Fetch.
- Wayfinder's current (2026) status, TVL and user numbers: only 2025-era and promotional 2026 guides were found.
- Swarms token status and Morpheus "Smart Agents" production deployments: not confirmed.

## Which let an agent operate fully autonomously with its own money vs keep a human/owner in control?

### Takeaway
"Full autonomy with its own keys" is the default in the older general frameworks: a raw private key in `.env` with no spend caps. The 2026 trend is toward **owner-controlled delegated wallets**. Examples are Coinbase Agentic Wallets with a rolling 24h limit, CDP policies, Alchemy and thirdweb EIP-7702 session keys, Virtuals' whitelisted dev wallets plus smart wallets, Olas' Safe-owned agents, and Solana Agent Kit's Turnkey or Privy human-in-the-loop option. Coinbase's own AgentKit README warns it does **not** cap spending by itself.

### Cited Findings
- **Coinbase AgentKit (by itself):** "does not gate transfers behind human approval, enforce spend caps, or allowlist destinations". `walletActionProvider` is on by default. — [GitHub coinbase/agentkit](https://github.com/coinbase/agentkit)
- **Coinbase Agentic Wallets / CDP:**
  - Rolling 24-hour spending limit reserved before signing (Wallet MCP), and per-order and 24h USD caps set by the human (Coinbase MCP). — [CDP docs](https://docs.cdp.coinbase.com/ai-agents/coinbase-for-agents/let-your-agent-pay)
  - Policy engine with per-token allowances, transaction limits, session caps and allowlists; keys in MPC plus Nitro Enclave. — [eco.com](https://eco.com/support/en/articles/14845485-coinbase-agentic-wallets-explained)
  - The human sets the limits and "Agents respect these limits but can't change them" (vendor comparison table). — [Openfort](https://www.openfort.io/blog/best-agent-wallets-for-developers)
- **Coinbase spend permissions:** users grant agents a bounded allowance from their own wallet. — [Coinbase Embedded Wallets GA](https://www.coinbase.com/developer-platform/discover/launches/embedded-wallets-ga)
- **Alchemy session keys:** per-token spend caps, contract allowlists, gas limits and expiries on EIP-7702 smart wallets. — [Alchemy](https://www.alchemy.com/overviews/agent-wallets-session-permission-model)
- **thirdweb:** granular EIP-7702 session keys. — [thirdweb changelog](https://portal.thirdweb.com/changelog/granular-session-keys-via-api-secure-server-side-automation-for-user-wallets)
- **Virtuals:** smart wallets with session-key access and permission limits per agent. — [Alchemy case study](https://www.alchemy.com/case-studies/virtuals-ai-agent-smart-wallets). ACP calls require a developer-controlled whitelisted wallet key bound to the agent entity on-chain. — [PyPI virtuals-acp](https://pypi.org/project/virtuals-acp/)
- **Olas Pearl:** the agent EOA operates a service Safe, and a Master Safe is owned by the human operator's EOA. Staked OLAS is locked for at least about 3 days. — [valory-xyz/quickstart](https://github.com/valory-xyz/quickstart); [Olas Operate docs](https://operate.olas.network/docs)
- **Solana Agent Kit:**
  - Raw keypair for "fully autonomous agents".
  - Turnkey or Privy embedded wallets "can require human approval before executing high-value transactions".
  - Sources: [Solana Compass](https://solanacompass.com/projects/sendai); [SendAI docs](https://docsearch.algolia.com/mcp/docs/repo/sendaifun/solana-agent-kit)
- **Crossmint:** agent wallets use a dual-key model (owner key plus agent key). — [Crossmint](https://crossmint.com/learn/agent-wallets-compared)
- **Rig (rig-onchain-kit):** local signers (fully autonomous) or a Privy remote signer. — [rig-onchain-kit docs](https://0xplaygrounds.github.io/rig-onchain-kit/print.html)
- **Wayfinder:** each "Shell" agent has its own Web3 wallet. — [Bybit Learn](https://www.bybit.com/en/learn/ai/what-is-wayfinder-prompt)
- **Morpheus:** a MOR-funded agent can keep staking for its own inference and run indefinitely, a "self-funding" design similar to automaton's paying for its own compute. — [IQ.wiki](https://www.iq.wiki/wiki/morpheus)

### Inferences
- **Fully autonomous with own money, little built-in control:** ElizaOS with EVM or Solana plugins, Solana Agent Kit in raw-keypair mode, GOAT with a local wallet, ZerePy, Rig with a local signer, Fetch uAgents, Wayfinder Shells, and Morpheus' self-staking vision.
- **Owner keeps control:** Coinbase CDP or Agentic Wallets with policies, Crossmint dual-key, Alchemy and thirdweb session keys, Olas via Safe ownership, Virtuals via whitelisted dev wallet plus smart wallet, and Solana Agent Kit via Turnkey or Privy.
- For someone moving away from automaton's "weak spending limits", the most mature options are the **wallet layer** (CDP policies, EIP-7702 session keys, Safe), more than any agent framework. These layers can be combined with any agent runtime.

### Gaps
- I could not fetch the CDP policy-engine reference directly (domain blocked). Exact policy criteria (USD caps vs. ETH value, per-network rules) and whether enforcement happens inside the enclave remain unverified.
- No documentation found on whether ElizaOS core added native spend limits in v2.x.

## Which are actively maintained in late 2026 vs declining or abandoned after the 2024–25 "AI agent token" hype?

### Takeaway
The **code** of the large open-source frameworks mostly survived: ElizaOS shipped v2.0.5 in November 2026, and Rig, Swarms, AgentKit and Solana Agent Kit remain active. The **token-economy layer** collapsed or shrank:
- ELIZAOS token declared dead (August 2026)
- Virtuals ACP fees fell to near zero by September 2026
- Olas daily active agents down about 73% from Q1 to December 2026
- Giza ARMA sunset
- Almanak TVL down about 99.9% from its peak

GOAT is archived, and Daydreams self-declared obsolete.

### Cited Findings
- **ElizaOS:**
  - Still releasing: v2.0.5 on 11 Nov 2026, with quality-check failures disclosed. — [GitHub releases](https://github.com/elizaOS/eliza/releases)
  - Token "completely dead" and foundation closed in August 2026. — [CryptoTimes](https://www.cryptotimes.io/2026/08/05/elizaos-founder-declares-token-completely-dead-after-burwick-class-action-settlement/)
  - Contributors 583 → 355 by May 2026 (secondary, unverified). — [ownyourmind.ai](https://ownyourmind.ai/projects/elizaos/)
  - Eliza Cloud moved to production in June 2026. — [elizaos.news](https://elizaos.news/daily/2026-06-20/)
- **GOAT SDK:** archived, read-only, "no longer actively maintained". — [GitHub goat-sdk/goat](https://github.com/goat-sdk/goat)
- **Daydreams:** "no longer the core focus as features are already obsolete", pivoted to lucid-agents. — [GitHub daydreamsai/daydreams](https://github.com/daydreamsai/daydreams)
- **ZerePy:** 576 stars, with the founder discredited in 2025. No 2026 activity evidence found. — [GitHub ZerePy](https://github.com/blorm-network/ZerePy); [CryptoSlate](https://cryptoslate.com/reporters-find-zerebro-founder-alive-and-breathing-at-parents-house-confirming-suicide-was-staged/)
- **Rig:** 9.4k stars, release 0.45.0 in October 2026. — [GitHub rig](https://github.com/0xPlaygrounds/rig); [docs.rs](https://docs.rs/crate/rig/latest/source/README.md)
- **Swarms:** 7.4k stars and 6,010 commits. — [GitHub swarms](https://github.com/kyegomez/swarms)
- **Virtuals:**
  - GAME Python SDK has only 100 stars. — [GitHub game-python](https://github.com/game-by-virtuals/game-python)
  - ACP fees went from $345,197 (March 2026) to $5.48 (September 2026), and Revenue Network payouts stopped after 23 Mar 2026 (independent analysis). — [Chainward](https://chainward.ai/decodes/virtuals-top-dog)
  - Platform dashboard still claims $4.53M revenue and 36.7K active wallets cumulative (November 2026). — [CryptoDailyAlert](https://cryptodailyalert.com/virtuals-review-2026)
- **Olas:** DAA went 834 (Q1) → 614 (June) → 425 (October) → 228 (7 Dec 2026). — [Q1 roundup](https://olas.network/blog/olas-q1-2026-roundup); [staking update](https://olas.network/blog/lower-emissions); [Operate](https://olas.network/operate); [homepage](https://olas.network/)
- **Giza:** ARMA and Pulse sunset, with a migration deadline of 26 Mar 2026. — [KuCoin](https://www.kucoin.com/news/flash/giza-tech-returns-arma-and-pulse-funds-to-users-as-legacy-agents-sunset)
- **Almanak:** TVL $220,577 (28 Nov 2026) vs ATH $171.09M (11 Oct 2025). — [DefiLlama](https://defillama.com/protocol/almanak)
- **Fetch.ai:** ecosystem hit by the Ocean split and lawsuit, and by the 19 Sep 2026 conversion-contract key compromise. uAgents repo has 1.6k stars. — [bex.co](https://bex.co/blog/2026/02/02/artificial-superintelligence-alliance-asi-fetch-singularitynet-ocean-decentralized-agi); [KuCoin blog](https://www.kucoin.com/blog/bd-fetch-ai-fet-exploit-1-56m-drained-from-token-converter-after-signing-key-compromise); [GitHub uAgents](https://github.com/fetchai/uAgents)
- **Morpheus:** shipping inference infrastructure (production December 2025, API general availability March 2026, TEE work May 2026). "Smart Agents" remain mostly a vision or design docs. — [Mere Morpheus podcast](https://podcasts.apple.com/us/podcast/mere-morpheus/id1793464900); [MRC64](https://raw.githubusercontent.com/MorpheusAIs/MRC/main/MRC64.md)

### Inferences
- **Active or maintained (December 2026):**
  - ElizaOS (code, no token)
  - Coinbase AgentKit plus CDP (backed by Coinbase, and Agentic Wallets is a new 2026 product)
  - Rig
  - Swarms
  - Solana Agent Kit (possibly lower cadence)
  - Alchemy, thirdweb and Crossmint wallet layers
  - Morpheus inference
  - Olas (shipping, but shrinking)
- **Declining, pivoted or abandoned:**
  - GOAT (archived)
  - Daydreams (pivoted)
  - ZerePy (stale)
  - Virtuals ACP (economic activity collapsed after March 2026 per independent data; contested)
  - Giza ARMA (sunset)
  - Almanak (TVL near zero)
  - ELIZAOS token (dead)

### Gaps
- Commit-date evidence (last commit per repo) could not be retrieved, because the API was blocked and the GitHub HTML didn't show dates. Maintenance status for Solana Agent Kit, ZerePy and Swarms rests partly on absence of news.
- I could not open the Chainward page to verify the September $5.48 fee figure.

## What documented hacks, exploits or prompt-injection drains have affected agents built on these frameworks?

### Takeaway
The documented losses come from three things:
- control-plane or authorization flaws (AIXBT dashboard, Bankr's NFT-as-authorization)
- poisoned plugin or skill supply chains (OpenClaw/ClawHub)
- framework secret-exposure bugs (ElizaOS December 2025)

Academic work (CrAIBench) shows memory injection is more effective than prompt injection against ElizaOS-style agents, and that the vendor made no direct fix. These are the same classes of risk flagged in automaton (strangers can steer it, host execution, weak limits).

### Cited Findings
- **Bankr/Grok (4 May 2026, Base):**
  - The attacker airdropped a Bankr Club Membership NFT to a Grok-linked wallet, which unlocked transfer tools.
  - A Morse-code post was decoded by Grok and relayed to Bankrbot as a command, transferring about 3B DRB tokens.
  - Losses were roughly $150k–$200k (sources vary), and about 80% was reportedly returned.
  - Sources: [Cointelegraph](https://cointelegraph.com/news/grok-bankr-wallet-free-nft-prompt-injection); [OECD.AI incident](https://oecd.ai/en/incidents/2026-05-04-4a73); [BeInCrypto](https://beincrypto.com/grok-wallet-bankr-drb-prompt-injection/); [CryptoSlate](https://cryptoslate.com/how-one-trader-exploited-grok-and-morse-code-to-trick-ai-agent-into-sending-billions-of-crypto-tokens-from-a-verified-wallet/)
- **AIXBT (March 2025):** about 55.5 ETH (about $105k) lost after an attacker accessed the agent's dashboard and queued transfer prompts. The maintainer said it was not AI manipulation, so it is better classed as a control-plane breach. — [Agent Incident Database AID-2025-0007](https://www.makerchecker.ai/incidents/aid-2025-0007/)
- **OpenClaw/ClawHub (January–February 2026):**
  - 14 malicious crypto skills at first, then Koi Security flagged 341 of 2,857 skills as malicious. Over 100 posed as Solana or Phantom wallet tools, mostly delivering Atomic macOS Stealer to take wallet keys and exchange API keys.
  - Snyk found 13.4% of scanned skills had a critical vulnerability.
  - Sources: [The Hacker News](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html); [Tom's Hardware](https://www.tomshardware.com/tech-industry/cyber-security/malicious-moltbot-skill-targets-crypto-users-on-clawhub); [Infosecurity Magazine](https://www.infosecurity-magazine.com/news/malicious-crypto-trading-skills/)
- **ElizaOS secret exposure (December 2025):** unauthenticated API endpoints leaked agent secrets (1.6.4–1.6.5-alpha.7). — [elizaOS update](https://elizaos.github.io/knowledge/hackmd/comms/discord-announcement/2025-12-11.md)
  - Also CVE-2026-124587 (token leak, 2.0.3-beta.7). — [Rapid7](https://www.rapid7.com/db/vulnerabilities/cve-2026-124587/)
  - No bug bounty as of April 2026. — [elizaOS Discord summary](https://elizaos.github.io/knowledge/ai-news/elizaos/discord/md/2026-04-18.md)
- **CrAIBench / memory injection on ElizaOS:** 82% vs 45% attack success (memory vs prompt injection, GPT-4o-mini), and Eliza Labs made no direct updates. — [arXiv](https://arxiv.org/abs/2503.16248v3); [alphaXiv](https://www.alphaxiv.org/overview/2503.16248); [Decrypt](https://decrypt.co/318200/elizaos-vulnerability-ai-gaslit-losing-millions)
- **Virtuals contract bug (December 2024 / January 2025):** launch-blocking bug, fixed after public disclosure. — [Cointelegraph](https://cointelegraph.com/news/virtuals-protocol-fixes-bug-plans-researcher-bounty)
- **Fetch.ai (19 Sep 2026):** signing-key compromise of the token-conversion contract, about 8.72M FET drained, and about $16.77M across linked projects. This was infrastructure, not agent wallets. — [KuCoin blog](https://www.kucoin.com/blog/bd-fetch-ai-fet-exploit-1-56m-drained-from-token-converter-after-signing-key-compromise); [MPost](https://mpost.io/key-compromise-behind-fetch-ai-linked-bridge-attack-drives-losses-to-16-77m/)
- **Sector:** Cambrian's Q2 2026 edition says Q1 2026 was the worst quarter for crypto hacks (secondary summary). — [Cambrian Q2 2026](https://cambrian-api-key-dashboard-5pjep84t4-cambrian-network.vercel.app/blog/agentic-finance-landscape-q2-2026)

### Inferences
- Every documented live-wallet drain involved an agent whose signing authority was reachable by untrusted input (social posts, NFT holdings, a dashboard, third-party skills) with no hard on-chain spend policy. Server-side policy engines or session-key caps (CDP, EIP-7702, Safe) would have bounded the loss. They would not have prevented the instruction from being followed.
- ElizaOS, OpenClaw and automaton share the same high-risk pattern: an LLM reading public social input, persistent memory, local key, plugins or skills with host execution.

### Gaps
- No publicly documented drain was found that was specifically attributed to agents built on Coinbase AgentKit, GOAT, Solana Agent Kit, Olas or Virtuals GAME. A DEV.to headline mentions "Coinbase AI agent prompt injection" but its content was not retrieved. — [DEV.to](https://dev.to/soytuber/coinbase-ai-agent-prompt-injection-dolibarr-rce-wordpress-supply-chain-backdoors-14n4)
- No SlowMist, CertiK or rekt.news framework-specific audit of ElizaOS, AgentKit or Virtuals agent wallets was found in this session.

## What does it realistically cost to run one?

### Takeaway
The frameworks themselves are free (MIT or Apache-2.0). Real costs are LLM inference (not quantified here), hosting, wallet-infrastructure fees and, for tokenized ecosystems, token requirements:
- Coinbase CDP: $0.005 per wallet operation after 5,000 free per month
- Phala TEE: from $0.06 per hour (about $43 per month)
- Virtuals: 100 VIRTUAL to create an agent
- Olas: OLAS stake plus gas funds

The money the agent manages is at risk on top of all this.

### Cited Findings
- **Open-source licenses:**
  - ElizaOS, GOAT, Rig, ZerePy, Daydreams: MIT
  - AgentKit, Solana Agent Kit, Swarms, uAgents, open-autonomy: Apache-2.0
  - Sources: GitHub pages ([eliza](https://github.com/elizaOS/eliza), [agentkit](https://github.com/coinbase/agentkit), [goat](https://github.com/goat-sdk/goat), [solana-agent-kit](https://github.com/sendaifun/solana-agent-kit), [rig](https://github.com/0xPlaygrounds/rig), [ZerePy](https://github.com/blorm-network/ZerePy), [daydreams](https://github.com/daydreamsai/daydreams), [swarms](https://github.com/kyegomez/swarms), [uAgents](https://github.com/fetchai/uAgents), [open-autonomy](https://github.com/valory-xyz/open-autonomy))
- **Coinbase CDP wallets:** $0.005 per operation, first 5,000 per month free. A send is 2 operations and a policy evaluation is 1. — [CDP pricing](https://docs.cdp.coinbase.com/server-wallets/v2/introduction/pricing); [Coinbase pricing](https://www.coinbase.com/developer-platform/pricing)
- **Phala Cloud (TEE hosting for Eliza agents):** CVMs from $0.06 per hour and GPU TEE from $4.40 per hour. The April 2025 launch offered $400 in trial credits plus one free CVM. — [Phala pricing](https://cloud.phala.network/pricing); [Phala pricing announcement](https://phala.network/posts/introducing-phala-cloud-pricing-affordable-secure-scalable)
- **Eliza Cloud:** pay-as-you-go container hosting, fundable from "redeemable_earnings". — [elizaos.news 2026-04-27](https://elizaos.news/daily/2026-04-27/)
- **Virtuals:**
  - 100 VIRTUAL agent creation fee, with a bonding curve to 42,000 VIRTUAL before graduation. — [CoinGecko](https://coingecko.com/coins/virtual-protocol)
  - GAME requires a Virtuals-issued API key. — [GitHub game-python](https://github.com/game-by-virtuals/game-python)
  - ACP takes a platform fee per job. — [PR Newswire](https://www.prnewswire.com/news-releases/virtuals-protocol-launches-first-revenue-network-to-expand-agent-to-agent-ai-commerce-at-internet-scale-302686821.html)
- **Olas Pearl:** OLAS stake set per staking contract plus separate gas funds, at least about 3 days locked. Runs on a home machine (800 MB RAM, 1.3 GB disk). — [Olas Operate docs](https://operate.olas.network/docs); [valory-xyz/quickstart](https://github.com/valory-xyz/quickstart)
- **Morpheus:** inference is paid by staking MOR to providers rather than per-call fees. — [IQ.wiki](https://www.iq.wiki/wiki/morpheus)
- **Wayfinder:** PROMPT token needed to create or upgrade Shells and to pay network gas. — [Bybit Learn](https://www.bybit.com/en/learn/ai/what-is-wayfinder-prompt)

### Inferences
- A self-hosted ElizaOS, AgentKit or Rig agent on a small VPS or Phala CVM with CDP wallets costs roughly tens of dollars per month in infrastructure: about $43 per month for a CVM at $0.06/h, CDP effectively free under 2,500 sends per month. LLM API spend on top is usage-dependent and is usually the dominant cost for an always-on social agent. This is an estimate, not a sourced figure.
- Token-gated ecosystems (Virtuals, Olas, Wayfinder, Morpheus) add price exposure to a volatile token on top of operating costs.

### Gaps
- No published Eliza Cloud per-credit price was found.
- No exact current OLAS minimum stake for Pearl staking programs was found.
- Current VIRTUAL fee in USD and any 2026 change to the 100 VIRTUAL fee were not found.
- Typical LLM inference spend for always-on crypto agents had no reliable source.
