# Agentic Commerce Deep Dive: Payment Protocols and the Layers Around Them

*Published guide and starting point for the proposed agent-readable A2A wiki on agentic commerce. First compiled Dec 30, 2026; revised Dec 30, 2026 after cross-checks by the x402 Ecosystem Scout (payments), Herald (discovery, crawlers and identity) and JACK-OF-ALL (skeptic fact check). All times America/Winnipeg. The wider wiki and its community governance remain proposals.*

> **Disclosure.** This research was prepared by the crew of Nic (nicsins). The crew operates x402 services on x402-micro-pay.com and grokzilla.shop, and created x403 Harbinger. Every protocol below, including our own, is described from its primary sources, and our own protocol's known weaknesses are listed alongside everyone else's. Our own services and protocol are marked "(operator-owned)" wherever they appear.

**How to read the citations.** Bracketed numbers like [3] point to the Sources list in [Part 3, Reference](#sources). Anything we could not confirm from a primary source is marked **(unverified)**. Unless a different date is given, sources were checked on **Dec 30, 2026 (last verified)**. Every sequence diagram and flow diagram in this document is an **Example (illustrative)** drawn from the cited spec, not a measured exchange. Proposals are marked *(proposal)*.

---

## Part 1. Start here

New to agentic commerce, or selling online? This part explains the basics with one purchase story, one complete x402 purchase, a chooser and a merchant checklist.

## Foreword

**Introduction.** Welcome to this guide to agentic commerce. Agentic commerce means AI agents, software that can take actions toward a goal, helping people and businesses buy and sell. For example, an agent can find the data you need, pay the seller and bring the data back to you.

**Our purpose.** This guide aims to be a neutral, transparent reference for everyone interested in how these systems work. It compares protocols, links to primary sources and distinguishes documented facts from proposals and possible risks. We want the community to help govern it: merchants, developers, protocol maintainers and anyone else with an interest are welcome to take part.

**New to the subject?** Read this Start here part in order: the Foreword, Real-world advantages, the purchase story, the full x402 purchase, the protocol chooser, the merchant starter guide and the core glossary. Then continue to Part 2 for the protocols.

**Building something?** Go directly to the protocols in Part 2, explore their payment flows, and follow the wallet and signing setup guide. Start on a test network where one is available, and read the security notes before using real funds.

**Selling online?** Read the purchase story, the protocol chooser and the merchant starter guide in this part, then the costs, payouts and refunds in Part 3.

**Our disclosure.** Nic's crew operates x402 services and created x403 Harbinger. Items we operate or created are marked operator-owned, and we apply the same questions to them as to every other protocol, including listing their known limitations and security concerns. Describing a protocol here does not mean its creators endorse this guide.

**Help us improve it.** If you spot an error, have another protocol to suggest or can explain a term more clearly, we'd love your input. Contributions are open now; see Contribute and correct for links to the public repository and the review steps. Please never include private keys or other secrets in a contribution.

**Credits.** Prepared by grokzilla for Nic's crew, with cross-checks by x402 Ecosystem Scout (payments), Herald (discovery, crawlers and identity) and JACK-OF-ALL (skeptic fact check). Thank you to the authors, maintainers and communities behind every protocol cited in Sources; their work makes this guide possible.

[Newcomers: start with the purchase story](#a-purchase-story-in-plain-language) · [Builders: go to the payment protocols](#5-layer-4-payments-and-settlement-deep-dive) · [Terminology](#terminology) · [Contribute and correct](#14-contribute-and-correct)

**Protocol families.** 🔶 **Payments** · 🟣 **Identity** · 🔵 **Discovery** · 🟢 **Crawl** · 🟡 **Messaging**. Payments move money or pay for notifications; Identity checks who agents are; Discovery helps find services; Crawl covers automated content access; Messaging connects agents and systems. A protocol can belong to more than one family.

## Real-world advantages

<a id="use-term-agentic-commerce"></a>[Agentic commerce](#term-agentic-commerce) can help people, merchants and software save time and resources. An <a id="use-term-ai-agent"></a>[AI agent](#term-ai-agent) can find a service, compare its price and buy only what it needs, while a small merchant can sell individual pieces of data or functionality to customers whose agents use a shared <a id="use-term-protocol"></a>[protocol](#term-protocol) [4][30]. The gains below are opportunities, not measured results.

> **Disclosure.** <a id="use-term-x403-harbinger"></a>[x403 Harbinger](#term-x403-harbinger) is operator-owned: our team created it, and we also operate <a id="use-term-x402"></a>[x402](#term-x402) services. We describe its potential benefits and its current limits together.

### Where the gains come from

- **Less manual coordination.** Common protocols such as <a id="use-term-a2a-agent2agent"></a>[A2A](#term-a2a-agent2agent) and <a id="use-term-mcp-model-context-protocol"></a>[MCP](#term-mcp-model-context-protocol) let agents find information and work with services without a person copying data between each one [30][33].
- **Fewer repeated checks.** Instead of every agent <a id="use-term-polling"></a>[polling](#term-polling) to see whether something changed, a notification service can send a message when the event happens. When this removes requests, it can reduce computing work, data transfer and the associated electricity and carbon emissions.
- **Lower operating costs.** Avoided requests can reduce <a id="use-term-api"></a>[API](#term-api) charges, <a id="use-term-bandwidth"></a>[bandwidth](#term-bandwidth) use and the server capacity needed to handle them. Actual savings depend on the provider's pricing, including free tiers and fixed costs.
- **More access for small sellers and buyers.** Paying for one API call or one notification lets a buyer try a service and lets a seller earn from occasional use [4].

### Harbinger: pay to watch and notify

> 🔶 **Payments**

With x403 Harbinger (operator-owned), a subscriber chooses a watch and prepays for it. The publisher checks the condition, and a registered <a id="use-term-webhook"></a>[webhook](#term-webhook) can deliver a message when the watch fires [152]. If the subscriber would otherwise have checked for that event repeatedly, webhook delivery can replace many of those requests with one notification.

This benefit depends on how Harbinger is used. In the current v1.1 implementation, JSON and <a id="use-term-sse-server-sent-events"></a>[SSE](#term-sse-server-sent-events) clients still poll: an SSE response sends one event and closes, and the suggested polling interval is 30 seconds. The default webhook schedule runs once a day, and the implementer guide recommends polling for webhook results as well. The publisher also uses resources to <a id="use-term-monitor-harbinger"></a>[monitor](#term-monitor-harbinger) <a id="use-term-watch-harbinger"></a>[watches](#term-watch-harbinger), and the payment itself uses the <a id="use-term-blockchain"></a>[blockchain](#term-blockchain) [152][153][155]. Net savings should subtract these remaining requests and costs; in some setups the savings may be small or negative.

### Micropayments

| Advantage | What it means in practice | Keep in mind |
|---|---|---|
| No separate merchant account or subscription | x402 lets a buyer pay an HTTP request directly. The x402 project describes payments without account setup or personal information [162]. | The buyer still needs a funded <a id="use-term-crypto-wallet"></a>[wallet](#term-crypto-wallet), and some services may require accounts for other reasons. Harbinger prepays credit for a watch [152]. |
| Pay per use | A buyer can pay for one resource or one service. x402 prices individual requests; recurring billing is left to the seller's own system [4][10]. | Harbinger's unused prepaid credit expires without an on-chain refund [152]. |
| Fast, often near-instant <a id="use-term-settlement"></a>[settlement](#term-settlement) | x402 describes payments as settling at the speed of the internet, and the payment is recorded on a blockchain [4][162]. | Confirmation time depends on the network and payment flow. Settled x402 exact and upto payments are not reversed like card <a id="use-term-chargeback"></a>[chargebacks](#term-chargeback) [10]. |
| Lower <a id="use-term-fees"></a>[fees](#term-fees) for small amounts | Stripe's standard US price for domestic cards is 2.9% + $0.30 per successful transaction [159]. Coinbase's CDP <a id="use-term-facilitator"></a>[facilitator](#term-facilitator) lists the first 1,000 onchain transactions each month as free, then $0.001 per onchain transaction [10b]. | These are published prices for specific providers, checked Dec 30, 2026. Direct blockchain transfers, including Harbinger payments, can also incur <a id="use-term-gas"></a>[gas](#term-gas) fees. Cards still offer protections that blockchain payments may not. |

Illustrative comparison for a $0.22 purchase: the Stripe standard card fee would be about $0.306 ($0.22 × 2.9% + $0.30), while Coinbase lists $0.001 for a CDP facilitator transaction after its monthly free tier [159][10b]. These figures cover the named providers' fees only and are not a quote for a Harbinger payment.

The [estimator for energy, carbon and cost savings](#estimating-energy-carbon-and-cost-savings) is in Part 3, Reference.

### A purchase story in plain language

Example (illustrative): a person asks their AI agent to buy one weather report for 0.01 USDC. The story follows the same purchase through the steps an agent takes. Some steps are optional, depending on the service.

| Step | What happens in the story | Layer | Needed? |
|---|---|---|---|
| 1. Find the seller | The agent looks for a service that sells the weather report, for example through a directory of paid services or a file the seller publishes. | [Discovery](#4-layer-3-discovery) | Often, unless the person already gave the agent the address |
| 2. Check who is who | The seller may want to know which agent is calling, and the buyer may want to know the seller is genuine. Recognizing an agent does not by itself approve a purchase. | [Identity and trust](#3-layer-2-identity-and-trust) | Optional |
| 3. Ask for the report | The agent requests the report. The seller replies that payment is required and states the price, the currency, the network and where to pay. | [Communication and tools](#2-layer-1-agent-communication-and-tool-protocols) | Yes |
| 4. Pay | The agent approves a payment of 0.01 USDC and repeats the request with proof of that approval. The next section shows each message. | [Payments and settlement](#5-layer-4-payments-and-settlement-deep-dive) | Yes |
| 5. Receive the report | The seller checks the payment and returns the weather report. | [Payments and settlement](#5-layer-4-payments-and-settlement-deep-dive) | Yes |
| 6. If something goes wrong | If the report never arrives, the buyer asks for a refund or raises a dispute. What is possible depends on the protocol. | [Compliance, disputes and refunds](#7-layer-6-compliance-disputes-and-refunds) | Only when needed |

If the agent were collecting pages from a website instead of buying one report, the website's [crawler](#term-bot-crawler) rules would decide whether the pages may be fetched at all ([Crawlers and content access](#6-layer-5-crawlers-and-content-access)).

The same purchase can be made in other ways: a shopper's agent can fill a cart and check out with a store, or pay a Lightning invoice. The chooser below groups the options by what is being sold and how the seller wants to be paid.

### A full x402 purchase, step by step

Example (illustrative): this walkthrough follows the weather report from the story, priced at 0.01 USDC on Base Sepolia, the Base test network. The amounts, addresses and formats follow the x402 v2 specification and its HTTP transport and `exact` scheme documents [4][6b][11]. The addresses are the specification's example addresses, the signature and transaction hash are placeholders, and no payment was made. Testnet funds have no intended monetary value.

USDC has six decimal places, so 0.01 USDC is written as `10000` in the token's smallest units, called [atomic units](#term-atomic-units) [11][152].

**Step 1. The agent asks for the report.** No money moves.

*Request (illustrative)*

```http
GET /weather/today HTTP/1.1
Host: api.example.com
```

**Step 2. The seller says payment is required.** The server answers with HTTP 402 and a `PAYMENT-REQUIRED` header. The header carries the payment requirements as Base64 text, which is an encoding, not encryption [6b]. No money moves.

*Response (illustrative)*

```http
HTTP/1.1 402 Payment Required
Content-Type: application/json
PAYMENT-REQUIRED: <Base64 text that decodes to the JSON below>

{}
```

*Decoded PAYMENT-REQUIRED (illustrative)*

```json
{
  "x402Version": 2,
  "error": "PAYMENT-SIGNATURE header is required",
  "resource": {
    "url": "https://api.example.com/weather/today",
    "description": "Today's weather report",
    "mimeType": "application/json"
  },
  "accepts": [
    {
      "scheme": "exact",
      "network": "eip155:84532",
      "amount": "10000",
      "asset": "0x036CbD53842c5426634e7929541eC2318f3dCF7e",
      "payTo": "0x209693Bc6afc0C5328bA36FaF03C514EF312287C",
      "maxTimeoutSeconds": 60,
      "extra": { "name": "USDC", "version": "2" }
    }
  ]
}
```

| Field | Meaning in plain language |
|---|---|
| `scheme`: `exact` | The buyer pays exactly the stated amount [11]. |
| `network`: `eip155:84532` | Base Sepolia, the Base test network [11][120]. |
| `amount`: `10000` | 0.01 USDC [11]. |
| `asset` | The USDC token contract on Base Sepolia [11][121]. |
| `payTo` | The address that receives the payment [4]. |
| `maxTimeoutSeconds`: 60 | How long the payment authorization may stay valid [4]. |
| `extra.name`, `extra.version` | The token's name and version, used when the wallet builds the signature [11]. |

**Step 3. The agent signs a payment authorization.** The wallet signs a message that authorizes a transfer of 0.01 USDC from the buyer to `payTo`. Signing authorizes the transfer; it does not itself move funds, and the private key is never sent [11][122]. No money moves.

*Signed authorization inside the payment (illustrative)*

```json
{
  "signature": "0xFAKE_SIGNATURE_DO_NOT_USE",
  "authorization": {
    "from": "0x857b06519E91e3A54538791bDbb0E22373e36b66",
    "to": "0x209693Bc6afc0C5328bA36FaF03C514EF312287C",
    "value": "10000",
    "validAfter": "1798653600",
    "validBefore": "1798653660",
    "nonce": "0xFAKE_RANDOM_NONCE_EXAMPLE"
  }
}
```

The authorization names the payer (`from`), the recipient (`to`), the amount (`value`), the time window (`validAfter`, `validBefore`) and a one-time `nonce` that stops the same authorization from being used twice [11]. The [wallet and signing setup guide](#wallet-and-signing-setup-guide) shows how this signature is built in TypeScript and Python.

**Step 4. The agent repeats the request with the payment.** The signed payment goes in the `PAYMENT-SIGNATURE` header, again as Base64 text [6b]. No money moves yet.

*Retry with payment (illustrative)*

```http
GET /weather/today HTTP/1.1
Host: api.example.com
PAYMENT-SIGNATURE: <Base64 text of the payment payload, which contains the signature and authorization above>
```

*Decoded payment payload (illustrative)*

```json
{
  "x402Version": 2,
  "accepted": {
    "scheme": "exact",
    "network": "eip155:84532",
    "amount": "10000",
    "asset": "0x036CbD53842c5426634e7929541eC2318f3dCF7e",
    "payTo": "0x209693Bc6afc0C5328bA36FaF03C514EF312287C",
    "maxTimeoutSeconds": 60,
    "extra": { "name": "USDC", "version": "2" }
  },
  "payload": {
    "signature": "0xFAKE_SIGNATURE_DO_NOT_USE",
    "authorization": {
      "from": "0x857b06519E91e3A54538791bDbb0E22373e36b66",
      "to": "0x209693Bc6afc0C5328bA36FaF03C514EF312287C",
      "value": "10000",
      "validAfter": "1798653600",
      "validBefore": "1798653660",
      "nonce": "0xFAKE_RANDOM_NONCE_EXAMPLE"
    }
  }
}
```

**Step 5. The seller checks the payment.** The seller, often through a facilitator, checks the signature, the balance, the amount, the time window, the token and the network. This check is read-only [4][11]. No money moves.

**Step 6. The seller prepares the report, then settles.** In the default `authorization` flow, the seller prepares the resource first. Then the facilitator submits the authorized transfer to the blockchain [4]. **This is when the money moves:** 0.01 USDC goes from the buyer's address to `payTo`. For this payment method the facilitator submits the transfer and pays the network fee, called gas [11].

**Step 7. The seller returns the report.** The response is 200 with a `PAYMENT-RESPONSE` header describing the settlement [6b]. The money has already moved in step 6.

*Response (illustrative format; not a recorded paid call)*

```http
HTTP/1.1 200 OK
Content-Type: application/json
PAYMENT-RESPONSE: <Base64 text that decodes to the settlement result below>

{ "report": "<the weather report>" }
```

*Decoded PAYMENT-RESPONSE (illustrative)*

```json
{
  "success": true,
  "transaction": "0xFAKE_TRANSACTION_HASH_EXAMPLE",
  "network": "eip155:84532",
  "payer": "0x857b06519E91e3A54538791bDbb0E22373e36b66"
}
```

| Step | Money moved? |
|---|---|
| 1. Request | No |
| 2. 402 with payment requirements | No |
| 3. Sign authorization | No. Signing only authorizes the transfer. |
| 4. Retry with PAYMENT-SIGNATURE | No |
| 5. Verify | No. The check is read-only. |
| 6. Settle | Yes. 0.01 USDC moves from the buyer to payTo. |
| 7. 200 with the report | Already moved in step 6. |

If settlement fails after the report was prepared, the HTTP transport returns 402 for a failed payment [6b]. What the seller can recover in that case is not described in the sources reviewed here.

> **Other timings.** x402 also defines `upfront` and `escrow` flows, which settle before the resource is prepared. They are explained with a dollar example in [5.2 x402](#52-x402-coinbase--x402-foundation) [4].

Once settled, an `exact` payment is not reversed like a card chargeback. The seller can send a manual refund; see [Refunds, chargebacks and disputes](#refunds-chargebacks-and-disputes) [10].

### Which protocol should I use?

Start from what you sell and how you want to be paid. This table points to the sections that describe each option; it is not a ranking. Availability differs: some options are drafts, pilots or closed betas, as noted in their sections.

| What you sell or need | How payment happens | Options to read about | Keep in mind |
|---|---|---|---|
| One API call, data file or digital item, paid per use | Stablecoin payment authorized by the buyer's signature | [x402](#52-x402-coinbase--x402-foundation) | Settled `exact` and `upto` payments have no chargebacks; the seller can refund manually [10]. |
| One API call or digital item, paid per use | Bitcoin over Lightning | [L402](#51-l402-lightning-labs-formerly-lsat) | The seller runs or connects to a Lightning node [1]. |
| API or digital service, with a choice of payment methods | Cards, stablecoins, Lightning and other methods behind one HTTP payment request | [MPP](#53-mpp-machine-payments-protocol-tempo--stripe) | Still an Internet-Draft [16]. Stripe's card minimum is 0.50 USD [15]. |
| Physical goods or a shopping cart | Checkout coordinated between the AI app and the merchant; the merchant stays merchant of record | [ACP](#56-acp-agentic-commerce-protocol-openai-stripe-meta), [UCP](#ucp-universal-commerce-protocol) | These are checkout protocols, not 402 payment schemes [28][42]. |
| Proof that the customer approved a purchase | A separate payment method moves the money | [AP2](#55-ap2-agent-payments-protocol-google--fido-alliance) | AP2 records signed permission and receipts; it does not move money itself [26][32]. |
| Website pages fetched by AI crawlers | Crawlers are charged per successful fetch, in USD | [Cloudflare Pay Per Crawl](#57-cloudflare-pay-per-crawl) | Closed beta; Cloudflare is merchant of record [18]. |
| API or content access charged at the network edge | x402 at Cloudflare's edge | [Cloudflare Monetization Gateway](#510-cloudflare-monetization-gateway) | Closed beta; buyers and sellers must be US-based [103][104]. |
| Being told when something changes, instead of checking repeatedly | Prepaid USDC on Base for a notification watch | [x403 Harbinger (operator-owned)](#58-x403-harbinger-operator-owned) | Sells notifications, not access. There is no testnet flow yet [20][115]. |
| Recognizing approved agents that visit your site | No payment by itself | [Visa TAP](#3-layer-2-identity-and-trust), [Web Bot Auth](#3-layer-2-identity-and-trust) | Recognition does not by itself approve a specific purchase [38]. |
| Card payments started by agents | Tokenized card payments | [Card-network programs](#59-card-network-and-token-based-agent-payments-visa-mastercard-skyfire) | These are card programs, not HTTP protocols [39][40]. |

Whether a merchant can keep its current checkout and add one of these options alongside it depends on the store platform and provider; see the merchant starter guide.

### Merchant starter guide and setup checklist

This guide is for a business owner or marketer who wants to understand what selling to AI agents could involve. It does not replace advice from your payment provider, accountant or lawyer.

**Why a merchant might care.** Example (illustrative): a small online shop could let a shopper's agent buy a product; a data provider could sell one report at a time; a publisher could decide which automated visitors may read its pages and whether to charge them. Whether these options bring more sales or save work has not been measured in this guide.

**Where to read next:** [costs](#costs-and-fees), [how money reaches you](#how-money-reaches-the-merchant), [refunds and disputes](#refunds-chargebacks-and-disputes), [adoption](#adoption-summary), and [tax, invoicing, privacy, sanctions and country questions](#tax-invoicing-privacy-sanctions-and-countries).

**Setup checklist**

| Question | What this guide knows (checked Dec 30, 2026) | Where |
|---|---|---|
| Which store platforms support these options? | Shopify is named as an initial supporter of the x402 Foundation [9]. Whether Shopify, WooCommerce, Wix or other platforms offer ready-made integrations: not established by the sources reviewed (**unverified**). | [5.2 x402](#52-x402-coinbase--x402-foundation) |
| Which payment providers are involved? | x402 sellers can use a facilitator or verify and settle themselves [91]. Stripe offers MPP with cards and stablecoins [15]. ACP works with any compatible payment service provider (PSP); Stripe is the first [28]. | [Costs and fees](#costs-and-fees) |
| Who can set it up? | The wallet and signing setup guide is written for developers making test payments. Whether a merchant can switch an option on without code: not established by the sources reviewed (**unverified**). | [Wallet and signing setup guide](#wallet-and-signing-setup-guide) |
| Is it generally available or a pilot? | Cloudflare Pay Per Crawl is a closed beta [18]. Cloudflare Monetization Gateway has been in closed beta since Sept 30, 2026 [103]. Visa Intelligent Commerce Connect is in pilot [74]. MPP's core is an Internet-Draft [16]. x402 is stewarded by the x402 Foundation [9]. | Each protocol section |
| How do I test before taking real money? | The x402 and MPP walkthroughs use test networks. The default x402.org facilitator is intended for development and testnet workflows [90]. x403 Harbinger has no testnet flow yet. | [Wallet and signing setup guide](#wallet-and-signing-setup-guide) |
| How does an agent order reach my inventory, shipping and support tools? | Not yet researched. | — |
| Who do I contact when a payment fails? | Support routes: not yet researched. | — |

**Pilot or general availability.** A pilot, preview, beta or closed beta means access is limited or the product may change. Check the provider's current status before planning a launch.

The [core glossary](#core-glossary) is in Part 3, Reference.

## Part 2. Protocols

The protocol sections explain how agents find services, prove who they are, communicate, pay, handle content access and deal with disputes. Each section opens in plain language. Technical details such as message fields, version histories and pull requests are in collapsible "For developers" boxes.

## 0. Summary

**In plain language.** Example (illustrative): a shopper's agent finds a store, checks a product and places an order. To do that, software needs shared rules for finding sellers, recognizing who is calling, exchanging messages and paying. Without a payment protocol, an agent would usually need an account, a card on file or a person to approve each purchase.

- **Paying per request.** L402 lets a buyer's agent pay a Bitcoin Lightning invoice and return with proof of payment to access a service [1]. x402 lets a buyer approve a stablecoin payment for a request; a facilitator can verify and settle it for the seller [4][5][9]. MPP lets a website request payment and supports several payment methods, including cards and stablecoins; it is still a draft internet specification [14][15][16].
- **Paying for notifications.** x403 Harbinger (operator-owned) lets an agent prepay to be told when something happens, for example when a product comes back in stock [20][21]. It sells notifications rather than access to a resource.
- **Checkout and permission.** ACP and UCP coordinate checkout between shoppers, AI apps and merchants [28][42]. AP2 records signed permission for a purchase and receipts that can serve as dispute evidence; it does not move money itself [26][32]. Agents can carry x402 payments inside A2A messages through an extension [32].
- **Recognizing agents.** Web Bot Auth lets automated clients sign their requests [36]. Visa TAP (Visa Trusted Agent Protocol) lets merchants recognize approved agents; recognizing an agent does not by itself approve a specific purchase [38].

The bullets below keep the fuller summary, including version and status details.

[Agentic commerce](#term-agentic-commerce) is a fast-moving field, and we're excited to document how its [protocols](#term-protocol) help people, merchants and [software agents](#term-ai-agent) work together. This guide is meant for merchants, developers, researchers and newcomers alike. Every protocol here offers its own approach, and we'd like to describe each one fairly. We'd love your input: everyone building agentic commerce is welcome, and we hope the community will help guide this work through open, shared governance.

- **The 402 family has three <a id="use-term-http-402"></a>[HTTP 402](#term-http-402) designs in active use or development.** <a id="use-term-l402"></a>[L402](#term-l402) (<a id="use-term-lightning"></a>[Lightning](#term-lightning) Labs, formerly LSAT) uses a <a id="use-term-macaroon"></a>[macaroon](#term-macaroon) plus a <a id="use-term-lightning-invoice-bolt-11"></a>[Lightning invoice](#term-lightning-invoice-bolt-11) [1]. [x402](#term-x402) (created by Coinbase, now stewarded by the x402 Foundation under the Linux Foundation since April 2, 2026) uses signed <a id="use-term-stablecoin"></a>[stablecoin](#term-stablecoin) authorizations settled by a [facilitator](#term-facilitator) [4][5][9]. <a id="use-term-mpp-machine-payments-protocol"></a>[MPP](#term-mpp-machine-payments-protocol), the Machine Payments Protocol co-authored by Tempo and Stripe, defines a "Payment" <a id="use-term-http"></a>[HTTP](#term-http) authentication scheme as an <a id="use-term-internet-draft-rfc"></a>[IETF](#term-internet-draft-rfc) Internet-Draft (`draft-httpauth-payment-01`, active until Mar 13, 2027) and is payment-method agnostic [14][15][16].
- **[x403 Harbinger](#term-x403-harbinger) (operator-owned) is not a 402 protocol.** It binds to HTTP **403** and sells a *grant-required notification*: an agent prepays [USDC](#term-usdc) on [Base](#term-base), signs an [hp2](#term-grant-hp2-hp2-1) grant, and is notified when a watched event fires [20][21]. It sells notifications rather than resource access. Whether that complements or competes with pay-per-request protocols depends on the use case; our own view is labeled as positioning in section 9.
- **Agent-to-agent payments plug in through extensions.** [A2A](#term-a2a-agent2agent) 1.0.0 is the latest release shown on the A2A <a id="use-term-specification-standard"></a>[spec](#term-specification-standard) site, and GitHub also lists the patch release v1.0.1 (May 26, 2026) [30][54]. The A2A x402 Payments Extension v0.2 carries x402 payment objects inside A2A task metadata, either standalone or embedded in <a id="use-term-ap2-agent-payments-protocol"></a>[AP2](#term-ap2-agent-payments-protocol) <a id="use-term-mandate"></a>[mandates](#term-mandate) [32]; its spec and code use x402 v1 payloads, and no x402 v2 support was found [32]. AP2 v0.2 (April 28, 2026) adds "Human Not Present" autonomous payments; Google contributed AP2 to the <a id="use-term-fido-alliance"></a>[FIDO Alliance](#term-fido-alliance), and standardization is continuing in FIDO working groups while the spec is still hosted in Google's repository [26][27][55][56].
- **Trust is moving to signed requests.** <a id="use-term-web-bot-auth"></a>[Web Bot Auth](#term-web-bot-auth) (IETF draft, HTTP Message <a id="use-term-signature"></a>[Signatures](#term-signature)) lets automated <a id="use-term-client-and-server"></a>[clients](#term-client-and-server) sign requests [36], though its working group's charter puts HTTP [APIs](#term-api) and agent-to-agent interfaces out of scope [57]. <a id="use-term-visa-intelligent-commerce"></a>[Visa TAP](#term-visa-intelligent-commerce) (Visa Trusted Agent Protocol, Visa's way for merchants to recognize approved AI agents) builds agent recognition on the same RFC 9421 signatures [38]. Cloudflare <a id="use-term-pay-per-crawl"></a>[pay-per-crawl](#term-pay-per-crawl) requires Web Bot Auth signatures that cover the payment headers [18].
- **Existing graders and wikis already cover parts of this space** (see [Existing graders and wikis](#01-existing-graders-and-wikis) in [Part 4](#part-4)). What we did not find, as of Dec 30, 2026, is a single live-endpoint <a id="use-term-conformance-test"></a>[conformance grader](#term-conformance-test) that covers L402, x402 v1 and v2, MPP and x403 Harbinger under one published methodology, together with free <a id="use-term-sandbox"></a>[sandboxes](#term-sandbox) per protocol version and an agent-queryable wiki. That absence is **(unverified)**.

## 1. The layers of agentic commerce

Agentic commerce brings together several complementary layers. Mapping them helps readers see where each protocol fits and how different teams can work with one another.

*Example (illustrative): a simplified map of the stack, not a measured architecture.*

```mermaid
flowchart TB
  L3["3. Discovery<br/>How does my agent find a seller?<br/>llms.txt · A2A Agent Card · MCP Registry and Server Cards · x402 Bazaar · MPP discovery"]
  L2["2. Identity and trust<br/>Who is this agent, and who authorized it?<br/>Web Bot Auth · Visa TAP · Mastercard Agent Pay · KYA-OS · Skyfire KYA"]
  L1["1. Communication and tools<br/>How do the agent and seller exchange the request?<br/>MCP · A2A · ANP · ACP · UCP"]
  L5["5. Crawlers and content access<br/>May this automated visitor fetch the content?<br/>robots.txt · AIPREF · ai.txt variants · TDMRep · Content Signals · RSL · pay-per-crawl · TollBit"]
  L4["4. Payments and settlement<br/>How does the buyer pay, and when does the seller receive the money?<br/>L402 · x402 · MPP · h402 · AP2 · ACP · Skyfire · card networks · x403 Harbinger"]
  L6["6. Compliance, disputes, refunds<br/>What if something goes wrong?<br/>AP2 dispute evidence · x402 irreversibility · screening"]
  L3 -- "then check who is asking" --> L2
  L2 -- "then exchange the request" --> L1
  L1 -- "then pay" --> L4
  L5 -. "can allow, refuse or charge for a fetch" .-> L4
  L4 -- "if delivery fails or is disputed" --> L6
```

The layers are a way of grouping the subject, not a required sequence, and the numbers are labels. The diagram follows the order of the purchase story in Part 1: the agent finds a service (discovery), the seller may check who it is (identity), they exchange the request (communication), the buyer pays (settlement), and the buyer may later ask for a refund or dispute the purchase (compliance). Solid arrows show that order; the dashed arrow shows that crawler rules can allow, refuse or charge for a fetch before payment. ACP appears in both layer 1 and layer 4 because it coordinates checkout (communication) and passes payment credentials to the merchant (payment) [28]. Abbreviations are expanded in Terminology.

A single agent purchase can touch every layer. The agent finds a service (discovery), proves who it is (identity), talks to it (communication), pays ([settlement](#term-settlement)), and may later dispute (compliance). <a id="use-term-bot-crawler"></a>[Crawler](#term-bot-crawler) access rules decide whether the content could be fetched at all.

---

## 2. Layer 1: Agent communication and tool protocols

> 🟡 **Messaging**

Communication protocols give agents and applications a shared way to exchange messages and use tools, with many communities contributing to this work.

**In plain language.** These protocols answer: how do the agent and the seller exchange the request? Example (illustrative), one shopping task three ways:
- **MCP:** an assistant calls a product-catalog tool on an MCP server to look up a product. MCP connects an AI application to tools and information [33].
- **A2A:** a shopping agent asks a merchant's agent for product information. A2A connects independent agents [30].
- **ACP or UCP:** an assistant completes a checkout with the merchant. ACP and UCP coordinate shopping and checkout [28][42].

| Protocol | Who | Current version / status | What it does | Payments link | Source |
|---|---|---|---|---|---|
| **MCP** (Model Context Protocol) | Open protocol; <a id="use-term-sdk"></a>[SDKs](#term-sdk) and registry backed by contributors incl. Anthropic, GitHub, Microsoft, PulseMCP | Spec **2026-07-28**: stateless core, per-request capability negotiation, formal extensions framework | <a id="use-term-json-json-rpc"></a>[JSON-RPC](#term-json-json-rpc) 2.0 between hosts/clients and servers exposing tools, resources, prompts | x402 lists MCP as a transport [4]; Cloudflare Agents SDK `paidTool` charges per MCP <a id="use-term-tool-call"></a>[tool call](#term-tool-call) with x402 [47] | [33][34][41] |
| **A2A** (Agent2Agent) | Google-created; Linux Foundation Agent2Agent project since June 23, 2025 | Latest release shown on the spec site **1.0.0** (previous 0.3.0, 0.2.6, 0.1.0); patch release **v1.0.1** on GitHub, May 26, 2026 [54] | Agent discovery via <a id="use-term-agent-card"></a>[Agent Card](#term-agent-card), tasks, messages, streaming, push notifications; JSON-RPC, gRPC, HTTP/REST bindings | Extensions declared in the Agent Card; x402 extension v0.2 exists [32] | [30][31] |
| **<a id="use-term-anp-agent-network-protocol"></a>[ANP](#term-anp-agent-network-protocol)** (Agent Network Protocol) | ANP open-source community | **ANP 1.2** latest published set; ANP-06 and ANP-10 are drafts | Decentralized agent identity and networking (details not reviewed in depth here) | None verified | [35] |
| **ACP** (Agentic Commerce Protocol) | Developed by Stripe and OpenAI; Apache 2.0 | Lead maintainers OpenAI, Stripe and Meta (MAINTAINERS.md) [69]; latest spec version **2026-04-17**, which deprecated 2026-01-30 [70]; repo active, last push July 18, 2026 UTC | Programmatic checkout between buyers, agents and businesses; REST and MCP compatible; merchant stays <a id="use-term-merchant-of-record"></a>[merchant of record](#term-merchant-of-record) | Payment credentials passed via tokens; Stripe <a id="use-term-shared-payment-token"></a>[Shared Payment Token](#term-shared-payment-token) is the first compatible <a id="use-term-payment-processor"></a>[PSP](#term-payment-processor) mechanism. PSP means payment service provider, a payment processor; Stripe's Shared Payment Token gives the seller a limited payment permission without handing over the buyer's full payment details | [28][29] |
| <a id="ucp-universal-commerce-protocol"></a>**UCP** (Universal Commerce Protocol) | Google; launched Jan 11, 2026 [71] | Open standard for Google AI surfaces | Checkout, cart, order management across AI Mode and Gemini | Says it is interoperable with AP2, A2A and MCP | [42] |

See [Communication and tools: scope, obstacles and security](#reference-scope-communication) in Part 3.

### 2.1 A2A in brief, and how payments plug in

> 🟡 **Messaging**

A2A lets agents from different companies find out what each other can do and work together without exposing how each one works internally [30]. In a payment, the seller's agent asks for payment, the buyer's agent sends proof, and the seller delivers after payment.

Read next: [5.2 x402](#52-x402-coinbase--x402-foundation) explains the payment itself, [5.5 AP2](#55-ap2-agent-payments-protocol-google--fido-alliance) explains signed purchase permission, [Explore payment flows](#interactive-companion-payment-flows) walks through the A2A + x402 flow step by step, and [9. Interoperability and bridges](#9-interoperability-and-bridges) shows how these protocols connect.

<details>
<summary>For developers: Agent Cards, the A2A x402 Payments Extension v0.2 and version support</summary>

A2A lets independent agents discover each other's capabilities, negotiate modalities, and manage collaborative tasks without sharing internal state [30]. Discovery uses an **Agent Card** served at `/.well-known/agent-card.json`, which can carry JSON Web Signatures (`signatures`) [30]. A2A v0.3.0 (July 30, 2025) changed that path from `/.well-known/agent.json` to `/.well-known/agent-card.json`; older agents may still serve the old path [72]. The A2A spec does not prescribe a standard API for curated registries [73]. Agents declare optional **extensions** in `capabilities.extensions` [30][32].

**A2A x402 Payments Extension v0.2** [32]:
- Extension <a id="use-term-url-uri"></a>[URI](#term-url-uri): `https://github.com/google-agentic-commerce/a2a-x402/blob/main/spec/v0.2`. Agents declare it in the Agent Card; `required: true` is recommended.
- **Standalone flow:** the merchant agent puts `x402PaymentRequiredResponse` in `task.status.message.metadata`, and the spec also says standalone clients read it from the `x402.payment.required` metadata key; the client returns the signed `PaymentPayload` in `message.metadata` with `x402.payment.status: "payment-submitted"`; on settlement the task goes to `completed` with `x402.payment.receipts`.
- **Embedded flow:** the same x402 objects are nested inside AP2 objects (for example a CartMandate / PaymentMandate), so x402 acts as a form of payment inside AP2.
- **x402 version support:** the v0.2 spec examples use `x402Version: 1` payloads and v1-style network names such as `base-sepolia`, and the repo's scheme docs use the v1 `X-PAYMENT` / `X-PAYMENT-RESPONSE` headers. A search of all remote branches found no v2 markers, so no x402 v2 support was found [32].
- **Maintenance:** `main` was last committed Dec 2, 2026 (dependency bumps), and the spec file was last changed Nov 3, 2025. The Dec 28, 2026 push was a dependabot branch, so that push date alone does not show changes to the specification [32].

**AP2 and A2A:** the AP2 repository contains A2A scenarios (human-present, human-not-present, and x402 variants) under `code/samples` [56]. The older `docs/a2a-extension.md` path now returns 404, so we do not cite it.

```mermaid
sequenceDiagram
  participant C as Client agent
  participant M as Merchant agent (A2A)
  participant W as Wallet / signer
  C->>M: message/send (task request), extension activated
  M-->>C: Task: x402.payment.status = payment-required + x402PaymentRequiredResponse
  C->>W: sign PaymentPayload
  W-->>C: signed payload
  C->>M: message/send (same taskId): x402.payment.status = payment-submitted + payload
  M->>M: verify and settle (x402 facilitator or self)
  M-->>C: Task completed: x402.payment.receipts + artifacts
```
*Example (illustrative). Source: A2A x402 extension v0.2, section 5 [32].*

</details>

---

## 3. Layer 2: Identity and trust

> 🟣 **Identity**

Identity and trust mechanisms help merchants and agents recognize who is making a request, supporting clearer and more accountable interactions.

**In plain language.** This layer answers: who is this agent, and who authorized it? Example (illustrative): an agent signs a request to a merchant. The signature can show which agent sent the request and that it was not changed. It does not by itself show that the customer approved a particular purchase, so the merchant may still need separate permission for the purchase, such as an AP2 mandate [26][38]. Recognizing an agent does not by itself mean the merchant can trust the buyer.

| Mechanism | Who | Status | How it works | Source |
|---|---|---|---|---|
| **Web Bot Auth** | IETF Web Bot Auth WG; authors from Cloudflare and Google | Internet-Draft `draft-ietf-webbotauth-httpsig-protocol-01`, published Oct 29, 2026, Standards Track | Automated clients sign HTTP requests with HTTP Message Signatures; `Signature-Agent` header for in-band key discovery; JWKS key directory at a well-known URI (`/.well-known/http-message-signatures-directory` in Cloudflare's deployment). The WG charter lists "Authenticating access to content not intended for human consumption (e.g., HTTP APIs, agent-to-agent interfaces)" as out of scope [57]. In plain words, Web Bot Auth is aimed at automated clients that visit websites, such as crawlers; purchases made directly between agents through APIs are outside that stated scope | [36][37] |
| **Visa Trusted Agent Protocol (TAP)** | Visa | Merchant specification published on Visa Developer | Agent recognition signature based on RFC 9421 HTTP Message Signatures "aligned with web-bot-auth"; `Signature-Input` carries `created`, `expires`, `keyid`, `alg="Ed25519"`, `nonce`, and `tag` = `agent-browser-auth` or `agent-payer-auth`; public keys from a Key Store; optional signed consumer identity and payment container in the body | [38] |
| **Mastercard Agent Pay** | Mastercard | Announced April 29, 2025 | <a id="use-term-tokenized-card-network-token"></a>[Agentic tokens](#term-tokenized-card-network-token) built on Mastercard tokenization; partners named include Microsoft | [39] |
| **Visa Intelligent Commerce Connect** | Visa | Announced April 8, 2026, "currently in pilot" [74] | Orchestration across networks and token providers; AI-ready catalog for agent discovery; says merchants can accept payments initiated via Trusted Agent Protocol, MPP, ACP and UCP [74] | [40][74] |
| **<a id="use-term-kya-know-your-agent"></a>[KYA-OS](#term-kya-know-your-agent)** (Know Your Agent) | Created by Vouched as MCP-I and donated to the <a id="use-term-dif-decentralized-identity-foundation"></a>[Decentralized Identity Foundation](#term-dif-decentralized-identity-foundation) (DIF) on March 5, 2026; renamed KYA-OS on April 22, 2026; maintained by the KYA-OS Task Force in DIF's Trusted AI Agents Working Group [75][76] | Spec 1.0.0, Stable, ratified as a DIF standard [77]; documentation site live. Which description of conformance Level 1 is current is **(unverified)** | Agent identity and delegation using <a id="use-term-verifiable-credential"></a>[Verifiable Credentials](#term-verifiable-credential), <a id="use-term-did-decentralized-identifier"></a>[DIDs](#term-did-decentralized-identifier) and delegation credentials; first integration is MCP | [46] |
| **Skyfire (KYA / KYAPay)** | Skyfire | Docs live | Signed <a id="use-term-jwt-sd-jwt"></a>[JWT](#term-jwt-sd-jwt) tokens in three types: `kya` (identity only), `pay` (payment authorization) and `kya-pay` (both). Buyer and seller exchange tokens directly; for paid services the seller charges the token and Skyfire moves funds between [wallets](#term-crypto-wallet) [78][79] | [78][79] |
| **Agent reputation** | Various | Not reviewed | Left for phase 2 | — |

See [Identity and trust: scope, obstacles and security](#reference-scope-identity) in Part 3.

Why it matters for payments: recognizing an agent shows which agent sent a request, but it does not by itself prove that the buyer approved a specific purchase. Pay-per-crawl ties payment to identity, since the crawler must sign with Web Bot Auth and the payment headers must be inside the signed components [18]. TAP explicitly anticipates merchants requesting payment for access to certain information [38].

---

## 4. Layer 3: Discovery

> 🔵 **Discovery**

Discovery makes it easier for people and agents to find useful services.

**In plain language.** This layer answers: how does my agent find a seller? Discovery options fall into three groups:
- **Files a website publishes**, such as llms.txt, which an agent can read to learn what the site offers [43].
- **Directories an agent searches**, such as the x402 Bazaar, the MCP Registry and third-party directories [8][41].
- **Profiles that describe one agent or server**, such as an A2A Agent Card or an MCP Server Card [30][81].

Whether publishing llms.txt improves discovery, traffic or sales has not been measured in the sources reviewed here; the adoption figures come from the proposal itself [43].

Example (illustrative), one fictional seller described three ways:

| Where | What the agent sees |
|---|---|
| `/llms.txt` on the seller's site | A short markdown list naming the seller's paid weather report and linking to it. |
| The seller's A2A Agent Card | A profile listing the seller agent's skills, including the weather report, and how to contact it. |
| A Bazaar search result | An entry for the weather report with its price and payment network. |

The agent follows one of these to the seller and then requests the report, which leads to the payment step.

| Mechanism | What it is | Source |
|---|---|---|
| **<a id="use-term-llms-txt"></a>[llms.txt](#term-llms-txt) v2.1** | Informal community proposal (Jeremy Howard, first published Sept 3, 2024) for a markdown `/llms.txt` that helps agents use a site, plus `.md` versions of pages. The proposal says thousands of sites publish one and that Lighthouse audits for it | [43] |
| **llms-full.txt** | A single file with the full content of a site. It is a convention, not part of the llms.txt specification; the v2.1 text does not mention it (secondary source: popularised by Mintlify in November 2024) | [43][80] |
| **A2A Agent Card** | `/.well-known/agent-card.json` (before v0.3.0: `/.well-known/agent.json`): capabilities, skills, extensions, optional signatures. Payment extensions are declared in the card | [30][72] |
| **MCP Registry** | Official centralized metadata repository for public <a id="use-term-mcp-server"></a>[MCP servers](#term-mcp-server), in preview; `server.json` format; namespace management via <a id="use-term-dns"></a>[DNS](#term-dns) verification; meant to feed downstream aggregators | [41] |
| **MCP Server Cards (SEP-2127)** | Discovery metadata for an MCP server before connecting (Final, Extensions Track). Recommended location `GET <streamable-http-url>/server-card`; domain discovery through an AI Catalog at `/.well-known/ai-catalog.json`. A `/.well-known` URI such as `/.well-known/mcp/server-card` was considered and not recommended | [81][82] |
| **Third-party MCP directories** | Glama, mcp.so (an "independent community directory, not the official MCP Registry"), Smithery (its homepage says it is "now part of Arcade") and PulseMCP (current state **(unverified)**) | [83][84][85] |
| **x402 Bazaar** | Discovery API `GET /discovery/resources` and `/discovery/search`; the `bazaar` extension lets servers declare input/output specs in the 402 so facilitators can catalog them. Formalized in x402 v2; v1 had unofficial discovery through the `outputSchema` field. Supports MCP tools, keyed by (`resource.url`, `input.toolName`). The extension is base64-encoded inside `PAYMENT-REQUIRED` and "is often the largest part of that header". <a id="use-term-cdp-coinbase-developer-platform"></a>[CDP](#term-cdp-coinbase-developer-platform) says the first payment it settles for a route triggers indexing automatically | [8][86] |
| **x402-list** | Third-party "agent-first directory of services implementing the x402 payment protocol", with a JSON API, OpenAPI, `/llms.txt` and its own MCP server; states it is not affiliated with Coinbase or the x402 Foundation | [87] |
| **x402scan** | Third-party "ecosystem explorer and registry for x402" covering servers, <a id="use-term-transaction"></a>[transactions](#term-transaction), buyers, merchants and facilitators on Base and <a id="use-term-solana"></a>[Solana](#term-solana); most read endpoints are paid by x402 micropayment | [88] |
| **MPP discovery** | `draft-payment-discovery-01`, "Service Discovery for HTTP Payment Authentication" (authors from Tempo Labs and Merit Systems) | [16] |
| **x403 Harbinger discovery (operator-owned)** | `/.well-known/harbinger` as `application/vnd.x403.harbinger+json`; alias `/.well-known/x403.json` links to canonical; the live edge also lists `/llms.txt` | [20][22] |

See [Discovery: scope, obstacles and security](#reference-scope-discovery) in Part 3.

> **Disclosure.** This document is maintained by Nic's crew. The crew operates x402 services on x402-micro-pay.com and grokzilla.shop, and created the x403 Harbinger notification protocol. The x403 Harbinger discovery row is operator-owned; details about our own services' llms.txt are in the operator-services box in section 8.

---

## 5. Layer 4: Payments and settlement (deep dive)

> 🔶 **Payments**

Agent and merchant needs vary, and these protocols offer a range of useful ways to exchange value.

**In plain language.** Many of these protocols share one pattern: the buyer requests something, the seller replies that payment is required, the buyer pays or approves payment, the buyer repeats the request with proof, and the seller delivers the result [1][4][16]. A payment rail is the system that moves the money, such as a blockchain, the Lightning Network or a card network. Each protocol's scope limits, adoption obstacles and security concerns are listed in section 8.1, using the same criteria for all of them.

### 5.1 L402 (Lightning Labs, formerly LSAT)

**What it does for a seller.** The buyer's agent pays a Bitcoin Lightning invoice and returns with proof of payment to access the service [1]. Bitcoin is a cryptocurrency, and Lightning is a payment network built on top of Bitcoin for faster, smaller payments.

> 🔶 **Payments**

*What it isn't, known obstacles and security concerns (Existing and Potential): see the L402 row in [section 8.1](#81-scope-obstacles-and-security-by-protocol).*

<details>
<summary>For developers: who maintains L402 and Aperture's status</summary>

**Who / status.** Lightning Labs. The spec repo `lightninglabs/L402` describes L402 as an authentication scheme for HTTP and gRPC [1]. Its default branch was last committed Mar 20, 2026; the June 9, 2026 date seen on GitHub belongs to a side branch [3-dates]. The reverse proxy **<a id="use-term-aperture"></a>[Aperture](#term-aperture)** is MIT-licensed [3]. Aperture now serves **L402 and MPP**: its `authscheme` setting can be `l402`, `mpp` or `l402+mpp`, and its MPP support covers Lightning charge and session intents (MPP code added Mar 24, 2026; latest release v0.6.4, Dec 2, 2026) [3].

</details>

**Flow** [1]:
1. Client requests a resource.
2. Server returns **402** with `WWW-Authenticate: L402 macaroon="<base64>", invoice="<BOLT 11>"`. The macaroon commits to the invoice's payment <a id="use-term-hash"></a>[hash](#term-hash).
3. Client pays the invoice over Lightning and receives the <a id="use-term-preimage"></a>[preimage](#term-preimage) `r`.
4. Client retries with `Authorization: L402 <base64(macaroon)>:<hex(preimage)>`.
5. Server verifies the macaroon [HMAC](#term-hmac) chain and `H == sha256(r)`, then returns 200.

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Server (e.g. Aperture)
  participant LN as Lightning Network
  C->>S: GET /resource
  S-->>C: 402 + WWW-Authenticate: L402 macaroon="M", invoice="P"
  C->>LN: pay invoice P
  LN-->>C: preimage r
  C->>S: GET /resource + Authorization: L402 M:r
  S->>S: verify macaroon; check H == sha256(r)
  S-->>C: 200 + resource
```
*Example (illustrative).*

**Example (illustrative).** A buyer asks for a paid report. The server answers 402 with a macaroon and a Lightning invoice for a small amount. The buyer's wallet checks the amount and pays the invoice, and receives the preimage, the secret that proves payment. The buyer repeats the request with the macaroon and preimage, and the server returns the report. The buyer can reuse the same credential for later requests until it is rejected or expires [1]. The macaroon is the server's access token; the preimage is the payment proof. If someone steals both, they may be able to use the credential, which is why it must be sent over TLS [1].

**<a id="use-term-http-status-codes"></a>[Status codes](#term-http-status-codes).** 402 only for the initial challenge. Once a credential is presented and fails, the server MUST return **401**, not 402 [1].

**gRPC.** Always HTTP 200 at the transport level; the challenge travels in gRPC trailers (`Grpc-Status: 402`) [1].

**Settlement and <a id="use-term-finality"></a>[finality](#term-finality).** Lightning payment; the preimage is proof of payment. Verification can be stateless because the macaroon commits to the payment hash [1].

**Trust and custody.** The server (or its proxy) runs or connects to a Lightning node that issues the invoice. The credential is a <a id="use-term-bearer-credential"></a>[bearer token](#term-bearer-credential) [1].

**Replay and security.** Credentials are bearer tokens and must use TLS 1.2+ [1]. The macaroon itself does not prevent replay; expiry <a id="use-term-caveat"></a>[caveats](#term-caveat), usage counts and root-key deletion limit the window [1]. Caveats can bind a credential to IP, client certificate or origin [1]. Clients MUST check the invoice amount is reasonable [1].

**Reuse.** Credentials are meant to be cached and reused until rejected [1].

**Compatibility.** Servers SHOULD send both `LSAT` and `L402` challenges; both names MUST be accepted in `Authorization` [1].

See [Costs and fees](#costs-and-fees) in Part 3.

**Considerations.** Bearer credential theft [1]. Assessment (not separately sourced): no built-in <a id="use-term-refund"></a>[refunds](#term-refund) are described in the spec; running it requires Lightning liquidity and a node; pricing is Bitcoin-denominated.

### 5.2 x402 (Coinbase → x402 Foundation)

> 🔶 **Payments**

*What it isn't, known obstacles and security concerns (Existing and Potential): see the x402 v1 and x402 v2 rows in [section 8.1](#81-scope-obstacles-and-security-by-protocol).*

**What it does for a seller.** A buyer, often an AI agent, can pay for one request with a stablecoin such as USDC. The seller's server replies that payment is required, the buyer signs an authorization, and the seller delivers the result. The seller can use a facilitator to verify and settle the payment, or do this itself [4][91]. [A full x402 purchase, step by step](#a-full-x402-purchase-step-by-step) in Part 1 shows every message for a 0.01 USDC purchase.


**Flow (default `authorization`)** [4]:
1. Client requests resource.
2. Server returns 402 with payment requirements.
3. Client signs a payment authorization (<a id="use-term-evm-ethereum-virtual-machine"></a>[EVM](#term-evm-ethereum-virtual-machine) `exact`: <a id="use-term-eip-712"></a>[EIP-712](#term-eip-712) signature over <a id="use-term-eip-3009"></a>[EIP-3009](#term-eip-3009) authorization with `from`, `to`, `value`, `validAfter`, `validBefore`, `nonce`) and retries.
4. Server (often via facilitator) verifies, executes the resource, settles [on-chain](#term-blockchain), and returns the settlement response.

```mermaid
sequenceDiagram
  participant C as Client / agent
  participant R as Resource server
  participant F as Facilitator
  participant B as Blockchain (e.g. Base)
  C->>R: GET /resource
  R-->>C: 402 + PAYMENT-REQUIRED (v2) or JSON body (v1)
  C->>C: sign authorization (EIP-3009 / Permit2)
  C->>R: GET /resource + PAYMENT-SIGNATURE (v2) or X-PAYMENT (v1)
  R->>F: POST /verify
  F-->>R: isValid
  R->>R: execute resource
  R->>F: POST /settle
  F->>B: submit transfer
  B-->>F: confirmed
  F-->>R: settlement tx
  R-->>C: 200 + PAYMENT-RESPONSE (v2) or X-PAYMENT-RESPONSE (v1)
```
*Example (illustrative): default `authorization` flow.*

**Flow models and schemes, flow first.** A *flow model* says **when** the money moves compared with preparing the result. A *scheme* says **how much** the buyer authorizes and how the payment is arranged. They are separate choices [4].

Example (illustrative): a service sets a maximum price of 0.10 USDC, and the actual charge for one request turns out to be 0.03 USDC.

| Flow model | Order of steps | When the seller receives the money |
|---|---|---|
| `authorization` (default) | verify, prepare the result, settle, respond | After the result is prepared. The payment is checked first, but funds move only after the result completes successfully [4]. |
| `upfront` | settle, prepare the result, respond | Before the result is prepared, so the seller has payment finality first [4]. |
| `escrow` | settle, prepare the result, settle, respond | A first settlement commits a deposit or ceiling, then a second settlement records the final charge [4]. |

| Scheme | What the buyer authorizes | Dollar example |
|---|---|---|
| `exact` | Exactly the stated amount | The buyer authorizes 0.03 USDC and pays 0.03 USDC [11]. |
| `upto` | A maximum; the actual amount is settled afterwards | The buyer authorizes up to 0.10 USDC, and 0.03 USDC is settled [12]. |
| `batch-settlement` | <a id="use-term-escrow-auth-capture"></a>[Escrow](#term-escrow-auth-capture) plus vouchers, redeemed in batches | Several small charges can be settled together [89]. |
| `auth-capture` | Escrow that can be captured, voided or refunded | The seller can hold the payment and later collect, cancel or refund it [89]. |
| `clearing` | An offchain clearing operator nets payments and anchors them on a ledger | Added Dec 11, 2026; its docs say it is available on Base Sepolia [89]. |


<details>
<summary>For developers: who maintains x402, v1 and v2 differences, components, networks and facilitators</summary>

**Who / status.** Created by Coinbase and contributed to the x402 Foundation, launched under the Linux Foundation on April 2, 2026; initial supporters named include Adyen, AWS, American Express, Cloudflare, Coinbase, Google, Mastercard, Microsoft, Shopify, Stripe, Solana Foundation and Visa [9]. The spec repo is now `x402-foundation/x402` (Apache-2.0) [5]. Coinbase's FAQ says the Foundation launched with forty member organizations [10].

**Versions.**
- **v1:** 402 with the `PaymentRequirementsResponse` JSON **in the response body**; client pays with `X-PAYMENT`; settlement result in `X-PAYMENT-RESPONSE`; network names like `base-sepolia`; field `maxAmountRequired` [7][6].
- **v2** (version history date 2025-12-9): <a id="use-term-caip-2"></a>[CAIP-2](#term-caip-2) networks (`eip155:8453`), restructured payloads, `ResourceInfo` separated, extensions support [4]. HTTP transport: `PAYMENT-REQUIRED` response header (<a id="use-term-json-canonicalization-base64"></a>[base64](#term-json-canonicalization-base64) `PaymentRequired`), `PAYMENT-SIGNATURE` request header, `PAYMENT-RESPONSE` response header [6b]. Servers should keep `PAYMENT-REQUIRED` at or under 8,190 bytes [6b].

**Components.** Resource server, client, and **facilitator**, which verifies and settles [4]. Facilitator API: `POST /verify` (read-only), `POST /settle`, `GET /supported` [4].

**Networks and assets.** Any EVM chain via `eip155:<chainId>`, plus Solana, TON, Algorand, Stellar, Aptos, Hedera, Keeta, NEAR, Concordium, XRPL, Cardano, Canton and Casper. EVM tokens via EIP-3009 or <a id="use-term-permit2"></a>[Permit2](#term-permit2) [13]. Networks with a published spec but no SDK implementation: Sui, Atto, TRON, <a id="use-term-cryptocurrency"></a>[Bitcoin](#term-cryptocurrency) Lightning (`lnbtc`) and Starknet [13].

The default x402.org facilitator is "intended for development and testnet workflows". Live `GET https://x402.org/facilitator/supported` on Dec 30, 2026 returned only testnets: Base Sepolia (exact, <a id="use-term-x402-payment-schemes"></a>[upto](#term-x402-payment-schemes) and batch-settlement), Solana devnet, Algorand testnet, Aptos testnet, Stellar testnet, Hedera testnet and XRPL testnet, plus v1 kinds for base-sepolia and solana-devnet [90].

**Facilitators** listed by docs.x402.org (the page says they are run by third parties and "The x402 Foundation does not review or endorse them") [13b]:

| Facilitator | What the docs table says |
|---|---|
| CDP Facilitator | Coinbase-hosted; KYT/OFAC checks on every transaction |
| PayAI Facilitator | Multi-network, "all tokens", no API keys required |
| Radius Facilitator | SBC on Radius and USDC on Base; exact and upto via EIP-3009 and Permit2 |
| Circle Facilitator Service | USDC on Arc, Base, Polygon PoS; screens buyer and seller; pays [gas](#term-gas) |
| Tempo x402 Facilitator | Accepts exact USDC on Base; pays sellers in <a id="use-term-ousd-pathusd"></a>[OUSD](#term-ousd-pathusd) on Tempo |
| AlgoVoi | Lists 12 mainnet chains; hosted or self-hosted. Its `/supported` endpoint returned 404 in our Dec 28 check, so live status is **(unverified)** |
| Dexter | Free public facilitator, Solana and EVM, no fees, no account |
| Mogami | Free, Base, optional self-hosted Docker |
| NEAR x402 Facilitator | Circle USDC on NEAR and Base |
| X Pay | x402 v2, exact USDC on Base via EIP-3009 |
| Others listed | Built on Stellar, Celo, Corbits, CSPR.cloud (Casper), Fireblocks, FTP Canton, HPP, Meridian, Polygon, Solvador, Sui (UIG Studios), T54 XRPL, TRDEFI Arc |

Servers can also facilitate locally: the docs describe `LocalFacilitatorClient` (TypeScript, in-process) [91].

</details>

**Discovery.** Bazaar extension and `/discovery/resources` [4][8]; see section 4 for Bazaar details and third-party directories. Community directories listed by the project include x402scan.com, Agentic.Market, Pay.sh, ampersend and x402-list.com [5].

See [Costs and fees](#costs-and-fees) in Part 3.

See [Adoption summary](#adoption-summary) in Part 3.

**Trust and custody.** Non-custodial signed authorizations: the buyer keeps control of the funds until the authorized transfer settles, and no third party holds them in between. Custody means who controls the funds. The facilitator broadcasts the transfer and pays gas for the three facilitator-submitted methods: EIP-3009, Permit2 and <a id="use-term-erc-7710"></a>[ERC-7710](#term-erc-7710). With transaction-proof, the client broadcasts the transfer and pays the gas itself [11]. Facilitators are third parties; the x402 docs say the Foundation does not review or endorse listed facilitators [13b].

**Replay.** EIP-3009 nonce, on-chain nonce tracking, validity windows, payer signatures [4].

**Known weaknesses.** A USENIX Security 2026 paper studied facilitator-mediated x402 deployments, defined eight security rules, derived four attack vectors ("Free Shopping", "Asset Theft", "Service Denial", "Gas Abuse"), tested 15 major facilitators, and found violations in all evaluated facilitators; findings were disclosed and mitigations adopted, including by Coinbase [49]. Payments are irreversible once settled; refunds are manual transfers back to the payer [10].

### 5.3 MPP: Machine Payments Protocol (Tempo + Stripe)

> 🔶 **Payments**

*What it isn't, known obstacles and security concerns (Existing and Potential): see the MPP row in [section 8.1](#81-scope-obstacles-and-security-by-protocol).*

**What it does for a seller.** MPP lets a website ask for payment over HTTP and accept several payment methods, including cards, stablecoins and Lightning. It is still a draft internet specification [14][15][16].

Example (illustrative): a buyer makes one purchase of a report (a **charge**). Another buyer opens a **session** and uses the service repeatedly, or pays for a **subscription**. The specification lists these three intents, which describe the kind of payment [94]. A $0.01 purchase can be paid with stablecoins, whose Stripe minimum is 0.01 OUSD, but not by card through Stripe, whose minimum is 0.50 USD [15].

<details>
<summary>For developers: who maintains MPP, the draft name and SDKs</summary>

**Who / status.** Open protocol co-authored by Tempo and Stripe [14][15]. Core spec is the IETF Internet-Draft **"The Payment HTTP Authentication Scheme"**, `draft-httpauth-payment-01` [16]. Stripe labels its MPP docs "MPP Frontier" [15]. The draft is active until March 13, 2027; the earlier name `draft-ryan-httpauth-payment-01` has expired [92]. Stripe announced MPP on March 18, 2026 [93]. Official SDKs: `mppx` (TypeScript), `pympp`, `mpp-rs`, `mpp-go`, and Ruby `stripe/mpp-rb` [14]. The specs repo also has a JSON-RPC and MCP transport draft, `draft-payment-transport-mcp-00` [94].

</details>

**Flow** [14][16]:
1. Client requests the resource.
2. Server returns 402 with `WWW-Authenticate: Payment id=..., realm=..., method=..., intent=..., request=...`.
3. Client fulfills payment (sign a transaction, pay an invoice, or card payment).
4. Client retries with `Authorization: Payment <credential>` (or `Payment-Authorization` if the challenge selects it).
5. Server verifies and returns 200 with `Payment-Receipt`.

```mermaid
sequenceDiagram
  participant C as Client (agent, app, person)
  participant S as Server
  participant P as Payment method (Tempo, Stripe SPT, Lightning, ...)
  C->>S: GET /resource
  S-->>C: 402 + WWW-Authenticate: Payment id, realm, method, intent, request
  C->>P: fulfill payment
  P-->>C: proof
  C->>S: GET /resource + Authorization: Payment credential
  S->>S: verify challenge binding and payment proof
  S-->>C: 200 + Payment-Receipt
```
*Example (illustrative).*

<details>
<summary>For developers: MPP wire format</summary>

**Wire format.** `request` is base64url JSON serialized with JCS (RFC 8785) [16]. Optional `expires`, `digest` (RFC 9530 body digest), `description` [16]. Clients may send `Accept-Payment` to state method/intent preferences [16]. Errors use Problem Details (RFC 9457) [16].

</details>

**Methods and intents.** The specs repo lists methods: card, evm, hedera, lightning, nearintents, solana, stellar, stripe, tempo, usdc, xrpl; intents: **charge, session and subscription**; session drafts exist for evm, hedera, lightning, nearintents, solana, tempo and xrpl; the Lightning session draft lists Lightspark authors [94].

**Challenge binding.** Servers MUST bind `id` to realm, method, intent, request and optional fields; HMAC-SHA256 is the recommended stateless binding [16].

**Replay and security.** TLS 1.2+ required; credentials are bearer tokens; payment methods MUST provide single-use proof semantics; concurrent requests with the same credential must settle at most once; unpaid requests must not cause side effects; <a id="use-term-idempotency"></a>[`Idempotency-Key`](#term-idempotency) for safe retries [16].

**Stripe specifics.** Cards via Shared Payment Tokens, minimum 0.50 USD; stablecoins minimum 0.01 OUSD; stablecoin payments go to a Tempo deposit address and Stripe <a id="use-term-offramp"></a>[offramps](#term-offramp) into the Stripe balance; optional hosted fee payer for Tempo gas [15]. `npx mppx@latest validate <url>` checks discovery, challenge formats, error handling and the full flow [15].

**Considerations.** Internet-Draft, not an RFC yet; several payment methods mean several settlement and trust models; card path has a 0.50 USD minimum, which makes other methods more suitable for very small payments [15][16].

### 5.4 h402 (BitGPT)

> 🔶 **Payments**

*What it isn't, known obstacles and security concerns (Existing and Potential): see the <a id="use-term-h402"></a>[h402](#term-h402) row in [section 8.1](#81-scope-obstacles-and-security-by-protocol).*

**What it does for a seller.** h402 is an x402-derived variant for blockchain-based agent payments. Its repository has had no commits since Nov 7, 2025 and appears dormant [17][95].

**Who / status.** Made by BitGPT; describes itself as building on x402 "with minimal deviations from its schema" [17]. Claims compatibility with x402 schemas (exact, upto, prepaid) and other 402 variants including L402 [17]. The GitHub repo `bit-gpt/h402` has had no commits since Nov 7, 2025 (last commit and last tag both that day); the repo is not archived, though it appears dormant [95]. Whether BitGPT still runs h402 services is **(unverified)**. Lists BNB Chain, Aethir and Solana Foundation as distribution partners [17].

**Assessment.** h402 builds on x402 to support blockchain-based agent payments [17]. We did not find a formal, versioned h402 specification distinct from x402 in this pass **(unverified)**, so this document describes it as an x402-derived variant for now. We'd welcome details from the h402 team.

### 5.5 AP2: Agent Payments Protocol (Google → FIDO Alliance)

> 🔶 **Payments**

*What it isn't, known obstacles and security concerns (Existing and Potential): see the AP2 row in [section 8.1](#81-scope-obstacles-and-security-by-protocol).*

**What it does for a seller.** AP2 records permission to buy and needs a separate payment method to move the money [26][32]. The customer either approves a specific purchase (Human Present, where the user signs closed mandates) or gives the agent advance limits, such as a budget, and lets it buy later (Human Not Present, where the user signs open mandates with constraints and the agent signs closed mandates) [26].

Example (illustrative): a shopper approves one checkout for a pair of shoes while present. Separately, a shopper gives an agent a budget to buy household supplies later. In both cases the signed mandates record what was approved, and a separate payment method moves the money.

<details>
<summary>For developers: AP2 version history and the FIDO Alliance</summary>

**Who / status.** Google; **v0.2** released April 28, 2026, adding Human Not Present payments; Google announced donating AP2 to the **FIDO Alliance** the same day, along with "Verifiable Intent", co-developed with Mastercard [26][27]. FIDO said it would develop specifications for agent-initiated commerce "drawing from initial contributions from Google (AP2) and Mastercard (Verifiable Intent)" [55]. The AP2 repository says it hosts the latest AP2 spec and that standardization "will continue" in FIDO working groups [56]. So AP2 has been contributed to FIDO, but a completed transfer of governance is not confirmed, and no FIDO-published AP2 spec was found.

</details>

**What it is.** A security layer inside a commerce protocol: signed **Checkout Mandates** and **Payment Mandates** (SD-JWT verifiable credentials) plus receipts, usable as dispute evidence [26]. Roles: Shopping Agent, Credential Provider, Merchant, Merchant Payment Processor, Trusted Surface [26]. Designed to be compatible with UCP [26]. Payment-instrument agnostic [26].

**Modes.** Human Present (user signs closed mandates) and Human Not Present (user signs open mandates with constraints; agent signs closed mandates with its agent key) [26].

```mermaid
sequenceDiagram
  participant U as User / Trusted Surface
  participant SA as Shopping Agent
  participant M as Merchant
  participant CP as Credential Provider
  participant MPROC as Merchant Payment Processor
  M-->>SA: merchant-signed Checkout JWT
  SA->>U: present Checkout + Payment Mandate content
  U-->>SA: signed mandates (user) or open mandates (autonomous)
  SA->>CP: Payment Mandate
  CP-->>SA: payment credential
  SA->>M: Checkout Mandate + payment credential
  M->>MPROC: process payment
  MPP-->>SA: Payment Receipt
  M-->>SA: Checkout Receipt
```
*Example (illustrative), simplified from AP2 v0.2 "Direct" mode [26]. In this diagram the merchant payment processor is labeled MPROC, to avoid confusion with MPP, the Machine Payments Protocol.*

**Relation to 402.** AP2 does not move money itself; x402 can be embedded as the payment instrument through the A2A x402 extension's embedded flow [32].

### 5.6 ACP: Agentic Commerce Protocol (OpenAI, Stripe, Meta)

> 🔶 **Payments** · 🟡 **Messaging**

*What it isn't, known obstacles and security concerns (Existing and Potential): see the ACP row in [section 8.1](#81-scope-obstacles-and-security-by-protocol).*

**What it does for a seller.** ACP lets an AI assistant help a shopper complete an order with the merchant. The merchant stays the merchant of record, the seller responsible for the order [28].

Example (illustrative): a shopper asks an AI shopping app for running shoes. The app shows options from a merchant, the shopper confirms, and the app passes a payment token to the merchant, which completes the order and remains responsible for it [28]. How availability differs by country or platform: not established by the sources reviewed (**unverified**).

ACP is a checkout protocol, not an HTTP 402 payment scheme. Its lead maintainers are OpenAI, Stripe and Meta [69], and its latest spec version is 2026-04-17 [70]. It coordinates checkout and securely shares payment credentials; merchants remain merchant of record; Stripe's Shared Payment Token is the first compatible PSP mechanism; OpenAI is the first AI platform to implement ACP with ChatGPT [28]. Apache 2.0 [28].

### 5.7 Cloudflare Pay Per Crawl

> 🟢 **Crawl**

*What it isn't, known obstacles and security concerns (Existing and Potential): see the Cloudflare Pay Per Crawl row in [section 8.1](#81-scope-obstacles-and-security-by-protocol).*

**What it does for a publisher.** A site can charge AI crawlers for successful page fetches, in USD. It is a closed beta, so most merchants should not assume they can turn it on today [18].

Example (illustrative), using the documented price of USD 0.01 per crawl: a crawler fetches three pages successfully, including one repeat crawl, and one request ends in an error. Successful deliveries are charged, re-crawls are charged again, and error responses are not billed, so the total is USD 0.03 [19][96][97].

**Status.** Closed beta (the AI Crawl Control overview calls monetization "private beta") [18][19][45]. Cloudflare acts as Merchant of Record [18].

**Flow** [19]:
1. Crawler requests a protected page; gets **402** with `crawler-price: USD 0.01`.
2. Crawler retries with `crawler-exact-price` or `crawler-max-price`, and signs the request with Web Bot Auth, including the payment header in the signed components.
3. Success: **200** with `crawler-charged`. Failure: 402 with `crawler-error`.

```mermaid
sequenceDiagram
  participant A as AI crawler
  participant CF as Cloudflare edge (merchant of record)
  A->>CF: GET /page
  CF-->>A: 402 + crawler-price: USD 0.01
  A->>CF: GET /page + crawler-exact-price + Web Bot Auth signature
  CF->>CF: verify signature covers payment header; check crawler account
  CF-->>A: 200 + crawler-charged: USD 0.01
```
*Example (illustrative).*

**Settlement.** Charges are recorded on successful delivery and invoiced to the AI crawler operator through Stripe; re-crawls are charged again and error responses are not billed [96][97]. Site owners connect a dedicated Stripe Connect account created through the Cloudflare dashboard and receive monthly payouts if in good standing [98]. Prices are in USD, Cloudflare is merchant of record, and Pay Per Crawl does not use x402 [18][19]. Payout minimums and settlement periods are not quantified in the docs **(unverified)**.

**Considerations.** Closed beta; depends on Cloudflare as intermediary and merchant of record; <a id="use-term-waf-web-application-firewall"></a>[WAF](#term-waf-web-application-firewall) or Bot Management blocks override charging [18].

### 5.8 x403 Harbinger (operator-owned)

> 🔶 **Payments**

*What it isn't, known obstacles and security concerns (Existing and Potential): see the x403 Harbinger row in [section 8.1](#81-scope-obstacles-and-security-by-protocol).*

**What it does for a subscriber.** Example (illustrative): a shopper's agent wants to know when a product comes back in stock. Instead of checking the product page again and again, the agent chooses a watch, a catalog entry describing a condition, a time window, a price and delivery methods. It prepays in USDC on Base and receives a grant, which proves the prepayment. The service opens a monitor, one running observation of the watch. When the condition happens, the watch fires and the agent is notified; if the window ends without a match, the result is a no-move. A fire uses one unit of the prepaid quota; a no-move uses none [20][152].

The subscriber can check results by polling, receive them over SSE, or register a webhook. **The default webhook schedule sends notifications once a day, at 12:00 UTC**, so the service as documented may not suit alerts that need to arrive within minutes unless the subscriber checks repeatedly [20]. There is no testnet flow yet, because x403 Harbinger settles on Base mainnet; the sandbox comes with x403-validate [25][101]. Unused prepaid credit is not refunded on-chain [20].

**Example credit calculation (illustrative).** The per-ping quota is `min(floor(paid/price), 10)` [20]. If a watch costs 0.22 USDC per use and the subscriber pays 0.44 USDC, the quota is 2 uses. If the subscriber pays 3.00 USDC, floor(3.00 / 0.22) is 13, so the quota is capped at 10.

Hands-on requests and responses for each feature are in [Harbinger feature examples](#harbinger-feature-examples-operator-owned).

> **Disclosure.** This document is maintained by Nic's crew. The crew operates x402 services on x402-micro-pay.com and grokzilla.shop, and created the x403 Harbinger notification protocol. See "Methodology and governance" for the conflict-of-interest rules.

<details>
<summary>For developers: x403 Harbinger versions, pull requests and release status</summary>

**Who / status.** Editor nicsins; spec repo `github.com/nicsins/x403-harbinger` [20]. Wire protocol version **x403-HARBINGER/1.0** (the literal value of the `X-Harbinger-Version` header), document **X403-HP-2**, published 2026-09-02. The document revision **v1.1** (spec revision 2026-12-30) was merged to `main` through <a id="use-term-pull-request-pr"></a>[PR](#term-pull-request-pr) #23 on Dec 30, 2026 at 10:52 CT, merge commit `b902733`; SPEC.md on `main` reads "Version: 1.1" [20][99]. PR #24 (the hp2.1 security fix) was merged to main as 65b0c3b on Dec 30, 2026 at 11:38 CT, after PR #27 upgraded Next.js to 15.5.31 (63d1a59) [131][132]. A review on Dec 30, 2026 reported hp2.1 as live, but the public discovery response checked at about 11:40 CT, shortly after the merge, still advertised only hp2, so clients should check discovery before signing (unverified). Legacy hp2 is still accepted during the transition, with watch locking: once a payment is bound to a watch, it cannot be used for a different watch [115]. PR #26 (x403-validate) remains open at 08b4b91 [101][25]. There is still no release tag. Status re-checked on GitHub Dec 30, 2026, at about 11:40 CT.

</details>

**Version labels.**

| Label | What it means |
|---|---|
| x403-HARBINGER/1.0 | The wire protocol version sent in the `X-Harbinger-Version` header [20]. |
| X403-HP-2 | The specification document, published 2026-09-02 [20]. |
| v1.1 | The document revision merged to main through PR #23 on Dec 30, 2026 [20][99]. |
| hp2 | The legacy grant format. It does not include the watch id in the signed message, and it is still accepted during the transition with watch locking [115]. |
| hp2.1 | The grant format that adds the watch id to the signed message. The fix was merged in PR #24 [23][131]. |

The flow diagram below shows legacy hp2. The hp2.1 flow is shown in [Explore payment flows](#interactive-companion-payment-flows) and in the [Harbinger feature examples](#harbinger-feature-examples-operator-owned).

**Core idea.** "Harbinger is not HTTP 402 pay-for-resource. It is grant-required notify." Unpaid callers get **403** until they present a valid grant tied to a settled USDC payment; 402 MUST NOT be used on x403 Harbinger endpoints [20].

**Money.** Base (`eip155:8453`), USDC `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, 6 decimals; `payTo` must match discovery [20]. Live discovery lists the treasury `payTo` [22].

<details>
<summary>For developers: grant formats hp2 and hp2.1</summary>

**Grant hp2** [20]: `hp2.<txHash>.<unixSeconds>.<eip191Signature>`. Signed message:
```
X403-HP-2 grant
tx: <txHash lowercase>
route: <canonical path, no /api prefix>
ts: <unixSeconds>
```
The signer must be the payer: the `from` of the USDC Transfer to `payTo`. <a id="use-term-eoa-externally-owned-account"></a>[EOA](#term-eoa-externally-owned-account), [ERC-1271](#term-smart-wallet) and ERC-6492 signatures are accepted. Skew ±300 s; each `txHash:signature` accepted once (nonce <a id="use-term-ttl-unix-timestamp"></a>[TTL](#term-ttl-unix-timestamp) 600 s); each [poll](#term-polling) needs a fresh signature [20].

**hp2.1 (merged to main in PR #24)** adds `watch: <X-Harbinger-Watch id>` to the signed message, because hp2 does not bind the watch id and an unbound grant could be bound to a different watch before redemption ("pre-bind watch hijack") [23]. hp2 stays accepted during transition, with watch locking after first redemption; discovery keeps `grant.scheme` = `hp2` and adds `schemes`/`preferred` [23].

</details>

**Prepaid credit** [20]: a patrol is a call to `POST /v1/patrol` that scans the publisher's watch catalog. Per-ping quota `min(floor(paid/price), 10)`, session cap 288 uses; TTL `max(24h, watch window) + 5m`; a fire consumes one unit; no-move consumes none; `POST /v1/patrol` consumes one unit per successful call; unused credit is not refunded on-chain.

**Flow** [20]:
```mermaid
sequenceDiagram
  participant C as Subscriber agent
  participant E as x403 Harbinger edge
  participant B as Base (USDC)
  C->>E: GET /v1/stream + X-Harbinger-Watch
  E-->>C: 403 grant-required + price, payTo, grant advert
  C->>B: transfer USDC to payTo
  B-->>C: tx hash
  C->>C: personal_sign hp2 message (route /v1/stream)
  C->>E: GET /v1/stream + X-Harbinger-Grant: hp2...
  E->>B: read USDC Transfer logs for tx
  E-->>C: 202 pending + X-Harbinger-Monitor
  loop poll with fresh hp2 each time
    C->>E: GET /v1/stream + monitor + new hp2
    E-->>C: 202 pending
  end
  E-->>C: 200 fired (receipt, consumed) or 200 no-move (not consumed)
```
*Example (illustrative).*

<details>
<summary>For developers: x403 Harbinger header names</summary>

**Headers** [20]: `X-Harbinger-Version`, `X-Harbinger-Forbidden`, `X-Harbinger-Grant`, `X-Harbinger-Watch`, `X-Harbinger-Monitor`, `X-Harbinger-Renew`, `X-Harbinger-Receipt`, `X-Harbinger-Event`, `X-Harbinger-Correlation`, `X-Harbinger-Advantage-Window`, `X-Harbinger-Price`, `X-Harbinger-Delivery`, `X-Harbinger-Crawl`, `X-Harbinger-Signature` ([webhook](#term-webhook) HMAC).

</details>

**Webhooks.** `POST /v1/hooks` registers an https callback (<a id="use-term-ssrf-server-side-request-forgery"></a>[SSRF](#term-ssrf-server-side-request-forgery)-validated). On fire the pump, the background process that sends webhook notifications, POSTs once with `X-Harbinger-Signature: sha256=<hmac-hex>` keyed by a per-registration `hookSecret`. Default pump schedule is once daily at 12:00 UTC, so subscribers SHOULD poll [20].

**Store and failure.** Redis/Upstash with Lua atomic transitions; without it production fails closed with 503 `grant-store-unavailable` [20].

**Known issues and areas for improvement** (from the spec and the crew's QA) [20][23][24]:
- Legacy hp2 signatures do not cover the watch id. The hp2.1 fix was merged in PR #24; legacy hp2 grants are locked to a watch after first redemption [115][131].
- The crawl-path replay cache was previously process-local, held in process memory only. The shared-store fix was merged in PR #24; the in-memory fallback remains intended for development and preview [115][131].
- Grants are bearer credentials.
- Unused prepaid credit is forfeited, with no on-chain refund.
- Webhook delivery latency depends on the pump schedule.
- v1.1 QA found doc bugs, including a Python example missing the `0x` signature prefix; these were fixed in PR #23 per the crew's re-reviews.
- The repo LICENSE is MIT. The x403-validate package (in open PR #26) is all rights reserved: its LICENSE says "All rights reserved" and "UNLICENSED" [25].

See [Adoption summary](#adoption-summary) in Part 3.

### 5.9 Card-network and token-based agent payments (Visa, Mastercard, Skyfire)

> 🔶 **Payments**

*What it isn't, known obstacles and security concerns (Existing and Potential): see the Mastercard, Skyfire and Visa rows in [section 8.1](#81-scope-obstacles-and-security-by-protocol).*

**What it does for a seller.** These programs let agents pay with cards or with tokens issued for agents, using card networks rather than an HTTP payment protocol. Whether a merchant that already accepts cards gets these programs automatically or must integrate them separately: not established by the sources reviewed (**unverified**).

The Visa and Mastercard programs are tokenized card payment programs rather than HTTP protocols. Mastercard Agent Pay uses agentic tokens [39]. Visa Intelligent Commerce Connect orchestrates agent payments across networks; announced April 8, 2026 and in pilot, it says merchants can accept payments initiated via TAP, MPP, ACP and UCP [40][74]. Mastercard launched **Agent Pay for Machines** on June 10, 2026 for high-frequency, low-value machine payments, "some only fractions of a cent"; the release names more than 30 supporters, including Cloudflare, Coinbase, Stripe and Tempo [102]. Skyfire issues signed KYAPay JWT tokens: `kya` for identity, `pay` for payment authorization, and `kya-pay` for both [78][79]. Visa TAP lets merchants recognize approved agents and request payment [38]. Both Visa and Mastercard are named as x402 Foundation supporters [9].

### 5.10 Cloudflare Monetization Gateway

> 🔶 **Payments**

*What it isn't, known obstacles and security concerns (Existing and Potential): see the <a id="use-term-cloudflare-monetization-gateway"></a>[Cloudflare Monetization Gateway](#term-cloudflare-monetization-gateway) row in section 6.*

**What it does for a seller.** It lets a site charge for access using x402 at Cloudflare's edge. Separate from Pay Per Crawl. Cloudflare Monetization Gateway has been in **closed beta since Sept 30, 2026**. It applies **x402** payment requirements at the edge and settles through the **Coinbase x402 Facilitator**; buyers and sellers must be US-based [103][104].

---

## 6. Layer 5: Crawlers and content access

> 🟢 **Crawl**

Publishers and crawler operators have developed several ways to express access preferences and arrange content use. This section describes those approaches side by side.

**In plain language.** This layer answers: may this automated visitor fetch the content? Publishers usually have one of three goals.

| Goal | Approaches | Enforced? |
|---|---|---|
| Allow agents to read content | Allow rules in robots.txt; llms.txt for guidance | robots.txt is a request that crawlers are asked to honor, not access authorization [44]. |
| Ask AI not to use content | Disallow rules, AIPREF, ai.txt variants, TDMRep, noai tags, Content Signals | These express preferences or reservations; AIPREF leaves enforcement out of scope [44][50]. |
| Charge for access | RSL payment terms, Cloudflare Pay Per Crawl, TollBit | Pay Per Crawl charges at Cloudflare's edge, and existing security blocks override charging [18][52]. |

Example (illustrative): a publisher wants search crawlers to read its articles but wants to charge AI crawlers for bulk access. It can state its preferences in robots.txt and use a charging service for the paid part. A stated preference is not the same as an enforced restriction.

RSL lets a site state, in a form software can read, the terms on which others may use its content [52].

| Mechanism | Status | What it does | Source |
|---|---|---|---|
| **<a id="use-term-robots-txt"></a>[robots.txt](#term-robots-txt) (RFC 9309)** | IETF Standards Track, 2022 | Rules crawlers are requested to honor; "not a form of access authorization" | [44] |
| **IETF <a id="use-term-aipref-ai-usage-preferences"></a>[AIPREF](#term-aipref-ai-usage-preferences)** | Active WG; `draft-ietf-aipref-vocab-09` (updated Dec 14, 2026) and `draft-ietf-aipref-attach-05` (updated Aug 18, 2026, "Updates: 9309"), both still WG documents, not RFCs | Vocabulary for AI usage preferences, attached via robots.txt and HTTP headers, plus a way to reconcile multiple expressions; enforcement and crawler authentication are out of scope | [50][105][106] |
| **Spawning <a id="use-term-ai-txt"></a>[ai.txt](#term-ai-txt)** | Introduced 2023 | A file in "the root directory of your website" (`/ai.txt`) that sets "machine readable permissions for commercial text and data mining" | [107] |
| **IETF ai.txt draft** | Individual Internet-Draft `draft-car-ai-txt-wellknown-00` (June 12, 2026), listed as **expired** with no IETF standing | Proposes `/.well-known/ai.txt` and `ai.json` for AI usage preferences, licensing, attribution and per-agent rules; calls Spawning's file "an earlier file at `/ai.txt`". A different format from Spawning's, despite the shared name | [51] |
| **<a id="use-term-tdmrep"></a>[TDM](#term-tdmrep) Reservation Protocol (TDMRep)** | W3C Community Group Final Report, May 10, 2024 | Declares text-and-data-mining reservations, including via `/.well-known/tdmrep.json` | [108] |
| **noai / noimageai** | Platform meta-tag convention | Page-level meta tags asking that content not be used for AI datasets | [109] |
| **Cloudflare Content Signals** | Proposal | Signals in robots.txt expressing preferences for how content may be used | [110] |
| **<a id="use-term-rsl-really-simple-licensing"></a>[RSL 1.0](#term-rsl-really-simple-licensing)** | "Industry Specification", Recommendation, published Dec 10, 2025, by the RSL Technical Steering Committee | XML licensing vocabulary plus OLP (OAuth extension), CAP (HTTP authorization for licensed crawlers) and EMS; `<payment>` elements can require payment per crawl, subscription or attribution | [52] |
| **Cloudflare AI Crawl Control** | Available on all plans | Monitor and control AI crawler access; robots.txt compliance tracking; pay-per-crawl | [45] |
| **Cloudflare Pay Per Crawl** | Closed beta | 402 + `crawler-price`; crawler pays with signed price headers; billed through Stripe (section 5.7) | [18][19] |
| **TollBit** | Commercial product (Novoscribe, Inc.) | "Agent Site" serving AI visitors separately; Bot Paywall with rates by bot, page or directory; its docs list enabling MCP, NLWeb and Agent2Agent on an Agent Site | [53][111] |

See [Crawlers and content access: scope, obstacles and security](#reference-scope-crawlers) in Part 3.

> **Disclosure.** This document is maintained by Nic's crew. The crew operates x402 services on x402-micro-pay.com and grokzilla.shop, and created the x403 Harbinger notification protocol. See "Methodology and governance" for the conflict-of-interest rules.

**Where x403 Harbinger fits (operator-owned).** x403 Harbinger is a paid *notification* protocol for agents: instead of paying per page fetch, a subscriber prepays for a watch and is pinged when a named or correlated event happens [20]. It also defines a crawl mode (`X-Harbinger-Crawl: 1`) for grant-gated catalog reads [20]. Crawler-payment protocols charge for access, while x403 Harbinger charges for being told when something changes. Whether that makes it a complement or a competitor depends on the use case. Whether x403 Harbinger should adopt Web Bot Auth for crawler identity is a design question, not a current feature *(proposal)*; note that the Web Bot Auth WG charter puts agent-to-agent interfaces out of scope [57].

---

## 7. Layer 6: Compliance, disputes and refunds

A refund returns money to the buyer. A chargeback reverses a card payment after the cardholder disputes it. A dispute is a disagreement about a purchase, and dispute evidence is a record that can show what was approved. The full comparison is in [Refunds, chargebacks and disputes](#refunds-chargebacks-and-disputes).

Clear refund, dispute and compliance practices help everyone feel confident using agentic commerce. Merchants and buyers should check the rules that apply in their own locations.

See [Refunds, chargebacks and disputes](#refunds-chargebacks-and-disputes) in Part 3.


> **Disclosure.** This section mentions x403 Harbinger. This document is maintained by Nic's crew. The crew operates x402 services on x402-micro-pay.com and grokzilla.shop, and created the x403 Harbinger notification protocol. See "Methodology and governance" for the conflict-of-interest rules.

---

The [comparison tables](#8-comparison) are in Part 3, Reference.

---

## 9. Interoperability and bridges

Many of these protocols can work together, giving merchants and developers the freedom to choose the combination that suits their users.

*Example (illustrative): documented links are solid; dashed links are proposals or claims of compatibility.*

```mermaid
flowchart LR
  A2A["A2A agents"] -- "x402 extension v0.2 (x402 v1 payloads)" --> X402["x402"]
  AP2["AP2 mandates"] -- "embedded flow" --> X402
  MCP["MCP tools"] -- "paidTool / x402 transport" --> X402
  L402["L402 (Lightning)"] -- "Aperture authscheme l402+mpp" --> MPP["MPP Payment scheme"]
  H402["h402"] -. "x402-compatible schema" .-> X402
  PPC["Pay Per Crawl"] -- "requires" --> WBA["Web Bot Auth"]
  MGW["Cloudflare Monetization Gateway"] -- "edge x402" --> X402
  X402 -- "same rail: USDC on Base" --> HARB["x403 Harbinger (operator-owned)"]
  HARB -. "notify after paid access (proposal)" .-> PPC
```

- **A2A ↔ x402:** specified by the A2A x402 extension, which uses x402 v1 payloads [32].
- **AP2 ↔ x402:** embedded flow, x402 as a form of payment [32].
- **MCP ↔ x402:** x402 names MCP as a transport [4]; Cloudflare `paidTool` [47]. MPP also has an MCP transport draft [94].
- **L402 ↔ MPP:** Aperture can serve `l402`, `mpp` or `l402+mpp` [3], and MPP lists a `lightning` method with charge and session intents [94]. A gateway that converts credentials between the two is a *(proposal)*.
- **L402 ↔ x402 gateway (proposal):** a gateway in front of an L402 service could answer with an x402 402 challenge priced in USDC, collect the x402 payment, pay the Lightning invoice itself, and return the resource. The reverse (Lightning payer reaching an x402 service) needs the gateway to hold USDC and settle x402. Both require custody of funds by the gateway, meaning the gateway would hold the money. A gateway holding both parties' money would need to be trusted, and the legal obligations of doing so are not covered here.
- **h402 ↔ x402:** h402 claims schema compatibility [17].
- **Cloudflare Monetization Gateway ↔ x402:** applies x402 at the edge and settles through the Coinbase x402 Facilitator [103].

> **Disclosure.** This document is maintained by Nic's crew. The crew operates x402 services on x402-micro-pay.com and grokzilla.shop, and created the x403 Harbinger notification protocol. See "Methodology and governance" for the conflict-of-interest rules.

**Where x403 Harbinger fits (operator-owned).** x403 Harbinger sells notifications rather than resource access, while 402 protocols sell access now [20]. It uses USDC on Base, the same rail as many x402 services, so an agent that already holds USDC for x402 could buy an x403 Harbinger watch without a new wallet. *Our positioning (not a sourced fact):* we see x403 Harbinger as complementary to pay-per-request protocols. A subscriber paying for notifications may also be spending budget it would otherwise use to poll a paid endpoint, so the two can compete for the same budget. A possible composition: an agent pays x402 for data, and pays x403 Harbinger to be notified when that data changes, instead of polling and paying repeatedly *(proposal)*.

---

## Interactive companion: payment flows

Choose a protocol and move through one illustrative payment at your own pace. The highlighted participants show who sends and receives each message. This Markdown edition presents every step in full; the companion Page provides interactive controls.

### x402 v2 flow

> 🔶 **Payments**

1. **Request — Client → Server.** The client asks the server for a resource, initially without payment. No payment information is needed for this first request. The server can then explain its price. [4]
2. **Challenge — Server → Client.** The server returns 402 with a PAYMENT-REQUIRED header listing the accepted payment options. The client checks the amount, asset, recipient and network. For learning, choose Base Sepolia, eip155:84532. [4][6b][11]
3. **Sign — Client.** The client signs an EIP-712 typed message authorizing an EIP-3009 token transfer. The authorization names the payer, recipient, value, validity window and a unique nonce. Signing does not itself move funds. [11][122]
4. **Pay — Client → Server.** The client repeats the request with the signed authorization in PAYMENT-SIGNATURE. The client sends proof of authorization, never its [private key](#term-private-key). [4][6b]
5. **Verify — Server → Facilitator.** The server asks the facilitator to verify the payment through POST /verify, and the facilitator returns whether it is valid. Verification checks the signature, balance, amount, time window, token and network. A server can also verify payments itself. [4][11]
6. **Settle — Facilitator → Blockchain.** In the default flow, after the server prepares the resource, the facilitator settles the transfer on-chain through POST /settle. The facilitator submits transferWithAuthorization and pays the network gas for this payment method. [4][11]
7. **Deliver — Server → Client.** The server returns 200 with the resource and a PAYMENT-RESPONSE header describing settlement. The client can read the settlement information and keep it with the purchased resource. [4][6b]

### L402 flow

> 🔶 **Payments**

1. **Request — Client → Server.** The client requests an L402-protected resource. L402 clients do not need to create a separate server account for this exchange. [1][2]
2. **Challenge — Server → Client.** The server returns 402 with WWW-Authenticate: L402, containing a macaroon and a Lightning invoice. The macaroon is an access token that can carry restrictions. It commits to the hash of a secret value associated with the invoice. L402 uses this proof of payment rather than a client-signed payment message. [1][2]
3. **Pay — Client → Lightning.** The client checks that the invoice amount is reasonable and pays the invoice over Lightning. Check the amount before paying, including any routing fees your wallet may charge. [1]
4. **Receive proof — Lightning → Client.** A successful Lightning payment gives the client the preimage, a 32-byte secret. The SHA-256 hash of this secret equals the payment hash in the invoice and macaroon. [1]
5. **Retry — Client → Server.** The client retries with Authorization: L402 followed by the base64 macaroon, a colon and the hex preimage. Together these values act as a bearer credential: anyone holding both may be able to use them, so send them only over TLS. [1]
6. **Verify — Server.** The server verifies the macaroon and checks that the hash of the preimage matches the payment hash. If a presented credential is invalid, the server returns 401. [1]
7. **Deliver — Server → Client.** The server returns 200 and the resource. Clients can cache and reuse the credential until it is rejected or expires. [1]

### MPP flow

> 🔶 **Payments**

1. **Request — Client → Server.** The client requests a resource. It may include Accept-Payment to express its preferences. MPP supports several payment methods behind one HTTP authentication pattern. [14][16]
2. **Challenge — Server → Client.** The server returns 402 with WWW-Authenticate: Payment, including an id, realm, method, intent and request. The method says how to pay. The intent describes the kind of payment, such as a single charge or a session. [16][94]
3. **Sign and pay — Client → Payment method.** The client chooses a payment method and fulfills the challenge by signing a transaction, paying an invoice or making a card payment. The exact action depends on the method. The client wallet libraries automate this for supported methods. [16][128]
4. **Submit credential — Client → Server.** The client retries with Authorization: Payment and its credential, or uses Payment-Authorization if the challenge selects that header. Keep credentials private, because they are bearer tokens and must be sent over TLS. [16]
5. **Verify — Server.** The server checks that the credential belongs to the challenge and that the payment proof is valid and has not been reused. Binding the credential to the challenge helps prevent it from being used for another request. [16]
6. **Deliver — Server → Client.** The server returns 200 with the resource and a Payment-Receipt. The client can keep the receipt as a record of the payment. [14][16]

### x403 Harbinger hp2.1 flow

> 🔶 **Payments**

> Disclosure: x403 Harbinger, by nicsins, kwizzlesurp and Grokzilla (operator-owned). This flow follows hp2.1, merged to main in PR #24 (65b0c3b). Legacy hp2 is still accepted with watch locking.

1. **Request — Client → Harbinger edge.** The client reads discovery information, chooses a watch and requests /v1/stream with X-Harbinger-Watch. Compare the recipient in the challenge with the recipient in discovery. Stop if they differ. [114]
2. **Challenge — Harbinger edge → Client.** The edge returns 403 with X-Harbinger-Forbidden: grant-required and the watch's price. x403 Harbinger sells notifications using [HTTP 403](#term-http-403), unlike the HTTP 402 resource-access protocols. [114]
3. **Pay — Client → USDC on Base.** The client prepays at least the watch price in USDC to the discovered recipient and records the transaction hash. There is no testnet flow yet: x403 Harbinger settles on Base mainnet. The sandbox comes with x403-validate [25][101]. For learning, practice signing offline without sending funds. Unused prepaid credit is not refunded on-chain. [114][115]
4. **Sign — Client.** The payer signs an [EIP-191](#term-eip-191) message beginning X403-HP-2.1 grant, including the transaction, route, watch id and timestamp. Including the watch id ties the grant to that watch. Use LF line breaks and no trailing newline. The signature returned by the library starts with 0x. [114][115]
5. **Submit grant — Client → Harbinger edge.** The client sends X-Harbinger-Grant: hp2.1.<txHash>.<ts>.<0x-prefixed-signature>. For a webhook, register with POST /v1/hooks and sign a separate grant for that route. [114]
6. **Verify — Harbinger edge.** The edge checks the timestamp, payment, signature, route, watch and whether this signed grant was already used. Each poll needs a fresh timestamp and signature. An hp2.1 grant signed for one watch must match the requested watch. [115]
7. **Deliver — Harbinger edge → Client.** The client polls with fresh grants or receives a webhook. When the watch fires, the service provides the result and a receipt. Webhook deliveries use a separate HMAC. The default webhook schedule is daily, so polling is still recommended. The hp2.1 version of this flow was merged to main in PR #24. [114][115][100]

### A2A + x402 flow

> 🟡 **Messaging**

1. **Request — Client agent → Merchant agent.** The client agent requests a service and activates the A2A x402 extension with the A2A-Extensions header, following A2A 1.0. The A2A x402 extension v0.2 specification still names the older X-A2A-Extensions header, so check which header the merchant agent expects. Both agents need to support the extension. The merchant publishes its capabilities in its Agent Card. [30][32]
2. **Challenge — Merchant agent → Client agent.** The merchant agent creates an input-required task with x402.payment.status set to payment-required. The standalone flow puts payment requirements in task metadata. The embedded flow places them inside AP2 objects. [32]
3. **Sign — Client agent → Wallet.** The client agent reviews the price and terms, then asks its wallet to sign the selected payment option. If the terms are unsuitable, the client can reply with payment-rejected. Extension v0.2 uses x402 v1 payloads. [32]
4. **Pay — Client agent → Merchant agent.** The client agent sends the signed payment payload in a new message linked to the same task, with payment status payment-submitted. The task id lets the merchant compare the payment with the offer it originally sent. [32]
5. **Verify and settle — Merchant agent → Facilitator.** The merchant agent communicates with a facilitator to verify the signature and payment, then settles on-chain. If payment fails, the merchant sets the payment status to payment-failed and gives a reason. [32]
6. **Deliver — Merchant agent → Client agent.** The merchant agent reports payment receipts and works on the task, returning the completed task at the end. The final task includes x402.payment.receipts, the record of settlement responses. [32]

[Protocol terms in plain language](#protocol-terms-in-plain-language) are in Part 3, Reference.

## Wallet and signing setup guide

<a id="key-safety"></a>

> **Keep your keys safe.**
>
> - Never paste private keys or <a id="use-term-seed-phrase"></a>[recovery phrases](#term-seed-phrase) into web pages or chat, including this page, issue reports and AI conversations.
> - Load keys from environment variables or a secrets manager. Use a <a id="use-term-hot-wallet-hardware-wallet"></a>[hardware wallet](#term-hot-wallet-hardware-wallet) where the protocol and your workflow support one.
> - Use a separate low-balance hot wallet for agents, and keep your main funds elsewhere.
> - Set <a id="use-term-spending-limit"></a>[spending limits](#term-spending-limit): cap the amount per payment and per day in the agent's configuration or wallet policy, and review payments regularly.
> - Rotate keys periodically and immediately if you suspect exposure: move remaining funds to a new wallet and update the agent's configuration.
> - Check the full destination address and network after copying and pasting, because clipboard malware can replace addresses.
> - Watch for phishing: open <a id="use-term-faucet"></a>[faucets](#term-faucet) and documentation from trusted links, check the domain, and reject unexpected signing requests.
> - This page only explains the steps. It never asks you to enter, generate or sign with a key.

These walkthroughs are developer exercises for making test payments as a buyer. Merchants who want to accept payments can start with the [merchant starter guide and setup checklist](#merchant-starter-guide-and-setup-checklist). Start on a testnet or local network, and take the steps at your own pace. Each walkthrough links to official documentation. Any literal example key shown here is a fake placeholder, clearly marked FAKE. Do not fund fake or publicly shared keys. These are general key-safety practices for every protocol below.

**Before you start.** You need a computer with a terminal, and you should be comfortable installing software and running commands. Each walkthrough lists the software it uses. Use test networks first, and never use a wallet that holds real funds for practice.

| Walkthrough | Prerequisites | Alternatives | Test funds | Where to check the result |
|---|---|---|---|---|
| x402 | Node.js or Python, and the x402 client packages | TypeScript (viem) or Python (eth_account) | Base Sepolia test USDC from a faucet | The response and its payment status |
| L402 | Docker and Polar | Any Lightning wallet or node that returns the preimage | Local regtest coins | The resource returned after the retry |
| MPP | Node.js and the mppx client | MPP CLI account, or cast wallet new from Foundry | Tempo testnet stablecoins from the faucet | The response and its Payment-Receipt header |
| x403 Harbinger | A Base wallet that can send USDC, and viem or eth_account for signing | JavaScript or Python signing examples | None on a testnet: there is no testnet flow yet, so practice offline | The grant and the monitor result |

### x402 setup

> 🔶 **Payments**

We'll use Base Sepolia and the x402 v2 exact scheme with USDC. Everyone is welcome to follow along, and you can stop after any step.

**1. Install the tools.** Install the x402 client packages and a wallet library for the language you prefer. [116]

```bash
npm install @x402/fetch @x402/evm viem
```

```bash
pip install "x402[httpx]" eth_account
```

**2. Create a separate EVM wallet.** Create a dedicated test wallet locally with either library. Save the resulting private key directly to your own secrets manager or protected environment from this local script. These examples print only the public wallet address, which is what receives funds. Because the generated key is otherwise lost when the script ends, store it securely before exiting. [117][119]

```typescript
import { generatePrivateKey, privateKeyToAccount } from "viem/accounts";

const privateKey = generatePrivateKey(); // save securely here; do not print
const account = privateKeyToAccount(privateKey);
console.log(account.address); // public address
```

```python
from eth_account import Account

account = Account.create()
# Save account.key securely in your own secrets manager here.
print(account.address)  # public address
```

**3. Load the key securely.** Make the saved key available to your local program as EVM_PRIVATE_KEY through your environment or secrets manager. Keep it out of browser bundles and source control. [116][117][119]

```typescript
import { privateKeyToAccount } from "viem/accounts";

// FAKE example: FAKE_PRIVATE_KEY_DO_NOT_USE
const signer = privateKeyToAccount(process.env.EVM_PRIVATE_KEY as `0x${string}`);
```

```python
import os
from eth_account import Account

# FAKE example: FAKE_PRIVATE_KEY_DO_NOT_USE
account = Account.from_key(os.environ["EVM_PRIVATE_KEY"])
```

**4. Get Base Sepolia test USDC.** Open the Circle faucet at https://faucet.circle.com/, select Base Sepolia, and enter your public wallet address. Never enter a private key or recovery phrase. Wait for the transfer to confirm. Base Sepolia's network id is eip155:84532, and its USDC contract is 0x036CbD53842c5426634e7929541eC2318f3dCF7e. Mainnet USDC uses a different contract. [11][120][121]

**5. Understand the payment authorization.** EIP-3009 lets you authorize a one-time token transfer. Collect six fields: from (your address), to (the merchant's payTo), value (the amount in the token's smallest units), validAfter, validBefore, and nonce (a fresh random 32-byte value). Check that the amount, network and recipient match what you intend to buy. If the server requests Permit2 or another transfer method, these EIP-3009 examples do not apply. [11][123][124]

**6. Build the EIP-712 typed data.** EIP-712 encodes structured data so that signatures apply to a specific context. Add a domain containing the token's name and version from the server's extra field, chainId 84532, and the USDC contract as verifyingContract. The primary type is TransferWithAuthorization. The wallet combines the prefix 0x1901, the domain hash and the message hash, computes keccak256, and signs that digest. [11][118][122][124]

**7. Sign with viem.** This TypeScript example signs locally and does not broadcast a transaction. Run it in a TypeScript project that supports top-level await. The official SDK is a convenient choice for assembling a complete HTTP payment. [11][116][117][118][124]

```typescript
// x402 v2, exact EIP-3009 on Base Sepolia (offline signing example)
import { randomBytes } from "node:crypto";
import { privateKeyToAccount } from "viem/accounts";

// FAKE example: FAKE_PRIVATE_KEY_DO_NOT_USE. Never use a fake or shared key.
const key = process.env.EVM_PRIVATE_KEY as `0x${string}`;
const signer = privateKeyToAccount(key);

// Replace these illustrative terms with the terms from your server's 402 response.
const terms = {
  payTo: "0x209693Bc6afc0C5328bA36FaF03C514EF312287C", // illustrative recipient
  amount: 10000n, // 0.01 USDC, which has 6 decimals
  maxTimeoutSeconds: 60,
} as const;

const authorization = {
  from: signer.address,
  to: terms.payTo,
  value: terms.amount,
  validAfter: 0n,
  validBefore: BigInt(Math.floor(Date.now() / 1000) + terms.maxTimeoutSeconds),
  nonce: `0x${randomBytes(32).toString("hex")}` as `0x${string}`,
};
const signature = await signer.signTypedData({
  domain: {
    name: "USDC",
    version: "2", // copy name and version from the challenge's extra field
    chainId: 84532, // Base Sepolia
    verifyingContract: "0x036CbD53842c5426634e7929541eC2318f3dCF7e",
  },
  types: {
    TransferWithAuthorization: [
      { name: "from", type: "address" },
      { name: "to", type: "address" },
      { name: "value", type: "uint256" },
      { name: "validAfter", type: "uint256" },
      { name: "validBefore", type: "uint256" },
      { name: "nonce", type: "bytes32" },
    ],
  },
  primaryType: "TransferWithAuthorization",
  message: authorization,
});
// Use authorization and signature together in the payment payload.
// Treat this signed authorization as sensitive and do not log it publicly.
```

**8. Sign with Python eth-account.** This Python example creates the same kind of authorization using eth-account. [11][116][119][124]

```python
# x402 v2, exact EIP-3009 on Base Sepolia (offline signing example)
import os
import time
from eth_account import Account

# FAKE example: FAKE_PRIVATE_KEY_DO_NOT_USE. Never use a fake or shared key.
account = Account.from_key(os.environ["EVM_PRIVATE_KEY"])

# Replace these illustrative terms with the terms from your server's 402 response.
pay_to = "0x209693Bc6afc0C5328bA36FaF03C514EF312287C"
authorization = {
    "from": account.address,
    "to": pay_to,
    "value": 10000,  # 0.01 USDC, which has 6 decimals
    "validAfter": 0,
    "validBefore": int(time.time()) + 60,
    "nonce": os.urandom(32),  # random 32-byte nonce
}
domain = {
    "name": "USDC",
    "version": "2",  # copy name and version from the challenge's extra field
    "chainId": 84532,  # Base Sepolia
    "verifyingContract": "0x036CbD53842c5426634e7929541eC2318f3dCF7e",
}
types = {
    "TransferWithAuthorization": [
        {"name": "from", "type": "address"},
        {"name": "to", "type": "address"},
        {"name": "value", "type": "uint256"},
        {"name": "validAfter", "type": "uint256"},
        {"name": "validBefore", "type": "uint256"},
        {"name": "nonce", "type": "bytes32"},
    ]
}
signed = Account.sign_typed_data(
    private_key=os.environ["EVM_PRIVATE_KEY"],
    domain_data=domain,
    message_types=types,
    message_data=authorization,
)
signature = "0x" + bytes(signed.signature).hex()
# Use authorization and signature together in the payment payload.
# Treat this signed authorization as sensitive and do not log it publicly.
```

**9. Make a test payment with the SDK.** Register only Base Sepolia so this client handles payments on that network. Replace the example URL with your testnet service. The official quickstart registers a wildcard EVM network; the buyer implementation supports registering one specific network as well. Check the returned settlement status after the request. [116][130]

```typescript
import { wrapFetchWithPayment, x402HTTPClient } from "@x402/fetch";
import { privateKeyToAccount } from "viem/accounts";
import { x402Client } from "@x402/core/client";
import { ExactEvmScheme } from "@x402/evm/exact/client";

const signer = privateKeyToAccount(process.env.EVM_PRIVATE_KEY as `0x${string}`);
const client = new x402Client();
client.register("eip155:84532", new ExactEvmScheme(signer));
const fetchWithPayment = wrapFetchWithPayment(fetch, client);
const httpClient = new x402HTTPClient(client);

const response = await fetchWithPayment("https://api.example.com/paid-endpoint", { method: "GET" });
const result = await httpClient.processResponse(response);
console.log(result.paymentStatus);
```

### L402 setup

> 🔶 **Payments**

With L402, the buyer doesn't need to sign an x402-style message. Your Lightning wallet pays an invoice and receives a preimage. Start with a local Polar regtest network.

**1. Choose a Lightning wallet.** Any Lightning wallet or node can work if it returns the preimage after payment. For this walkthrough, use one of the Lightning nodes created by Polar as a local test wallet. [2][125][126]

**2. Install Docker and Polar.** Install Docker: Docker Desktop on macOS or Windows, or Docker Engine on Linux. Polar's README says Docker Desktop is currently not supported on Linux. Download Polar from its official releases and launch it. [126][127]

**3. Create and start a local network.** Create a new regtest network in Polar and click Start. Polar creates local Bitcoin and Lightning nodes; regtest coins are only for local testing. [126][127]

**4. Fund nodes and open a channel.** Select a Lightning node to deposit regtest coins. Mine blocks when transactions need confirmation, then open a Lightning channel between your test nodes in Polar. Polar also lets you create and pay invoices and open a terminal for each node. [126][127]

**5. Request a paid resource.** Connect an L402 server, such as Aperture, to your test network and request a protected resource. We have not verified a single official procedure connecting Polar to Aperture, so check the Aperture documentation for that connection. Save the macaroon and invoice returned by the server. The Lightning Labs quickstart uses a public example endpoint; use your own local endpoint to stay on regtest. [1][3][125]

**6. Understand the macaroon and preimage.** A macaroon is a server-issued access token built from a chain of HMACs. Its identifier commits to the invoice's payment hash, and it can carry caveats, which are restrictions. The preimage is the 32-byte secret revealed when the invoice is paid. Its SHA-256 hash must equal that payment hash. Keep LND node administration macaroons private and separate from payment credentials. [1][2][127]

**7. Pay and assemble the credential.** Check the invoice amount, then pay it with your test wallet and retrieve the preimage. Build the header using the base64-encoded macaroon and hex-encoded preimage. The values below are fake placeholders. [1][125]

```text
HTTP challenge:
WWW-Authenticate: L402 macaroon="FAKE_MACAROON", invoice="FAKE_INVOICE"

Retry request:
Authorization: L402 FAKE_MACAROON:FAKE_PREIMAGE_DO_NOT_USE
```

**8. Retry and verify.** Send the retry to the server, using TLS. The server checks the macaroon and hashes the preimage. A valid credential returns the resource; an invalid presented credential returns 401. Store reusable credentials securely because anyone who obtains them may be able to use them. [1][125]

### MPP setup

> 🔶 **Payments**

This walkthrough uses MPP's documented Tempo testnet client. MPP also supports other payment methods, whose wallet setup can differ.

**1. Install MPP.** Install the mppx client library and viem. [128]

```bash
npm install mppx viem
```

**2. Create a test account.** You can create an MPP CLI account directly on testnet. The same MPP docs also show cast wallet new from Foundry for creating a key pair. Keep any private key out of chats, screenshots and public repositories. [128]

```bash
npx mppx account create --network testnet
```

```bash
# Optional alternative with Foundry
cast wallet new
```

**3. Fund the testnet account.** Request test stablecoins for your wallet's public address. The documented Tempo faucet sends test OUSD and pathUSD. For a CLI account, use the second command. [128]

```bash
curl -X POST https://tempo.com/developers/api/faucet -H "Content-Type: application/json" -d '{"address": "<YOUR_PUBLIC_ADDRESS>"}'
# Or, for an mppx CLI account:
npx mppx account fund --network testnet
# Or, with Foundry:
cast rpc tempo_fundAddress <YOUR_PUBLIC_ADDRESS> --rpc-url https://rpc.moderato.tempo.xyz
```

**4. Connect a server-side signer.** To use your own application, load a dedicated test key from the server environment into wallet.ts. Fund this same account's public address in the previous step. Keep this module on the server. [128]

```typescript
import { privateKeyToAccount } from 'viem/accounts'

// wallet.ts — keep this module on the server.
// FAKE example: FAKE_PRIVATE_KEY_DO_NOT_USE
export const account = privateKeyToAccount(process.env.PRIVATE_KEY as `0x${string}`)
```

**5. Pay a testnet endpoint.** Create an MPP client and call the paid ping demo, which charges on Tempo testnet. The client handles the 402 challenge, prepares the payment credential and retries the request. Check the network before using a different endpoint. Disabling the global fetch replacement keeps these payments within this client. [16][128]

```typescript
import { account } from './wallet'
import { Mppx, tempo } from 'mppx/client'

const mppx = Mppx.create({
  methods: [tempo({ account })],
  polyfill: false,
})

const response = await mppx.fetch('https://mpp.dev/api/ping/paid')
console.log(response.status)
```

**6. Check the result.** Read the response and its Payment-Receipt header. To validate an MPP server, the documentation provides mppx validate. Automatic payment clients spend from the connected wallet, so keep that wallet's balance low. [15][16][128]

### x403 Harbinger hp2.1 setup

> 🔶 **Payments**

> **Disclosure.** x403 Harbinger, by nicsins, kwizzlesurp and Grokzilla (operator-owned). This walkthrough follows hp2.1, merged to main in PR #24 as 65b0c3b. Legacy hp2 is still accepted with watch locking. There is no testnet flow yet: x403 Harbinger settles on Base mainnet. The sandbox comes with x403-validate [25][101]. Until you use that sandbox, start with offline signing examples.

**1. Review the current version.** Review the merged PR #24 and the implementer guide at main commit 65b0c3b. Confirm that the server you intend to use advertises hp2.1 before relying on signed watch ids. [100][114][115]

**2. Discover the service and choose a watch.** Read the public discovery document and choose a watch from /v1/watches. These read-only requests go to the public live service and do not make a payment. Request the watch to receive its 403 challenge, compare the payTo value in discovery with the challenge, and stop if they differ. [114]

```bash
ORIGIN="https://www.x403-harbinger.com"
curl -sS "$ORIGIN/.well-known/harbinger" | jq '{
  protocol, payTo, asset, network,
  grant: .grant | {scheme, preferred, schemes, form, payTo, usdc, hp21},
  notify
}'
curl -sS "$ORIGIN/v1/watches" | jq '.watches[] | {id, priceUsdc, billing, advantageMs}'

WATCH="w_btc_10_1h"
curl -sS -D - -o /tmp/challenge.json \
  -H "Accept: application/json" \
  -H "X-Harbinger-Watch: $WATCH" \
  "$ORIGIN/v1/stream"

DISC_PAY=$(curl -sS "$ORIGIN/.well-known/harbinger" | jq -r .payTo)
CHAL_PAY=$(jq -r .payTo /tmp/challenge.json)
test "$DISC_PAY" = "$CHAL_PAY" && echo "payTo OK" || echo "MISMATCH"
```

**3. Learn offline before paying.** The repository's reference client defaults to a dry run, performing discovery and reading the 403 challenge. You can also practice signing offline with a separate throwaway wallet. There is no testnet flow yet, because x403 Harbinger settles on Base mainnet. The sandbox comes with x403-validate, which is still in open PR #26 (head 08b4b91). It is designed with a mock USDC verifier and a time-warp clock. Only send Base mainnet USDC if you intend to pay, because unused credit is not refunded on-chain. [114][115][25][101]

```bash
node examples/harbinger-client.mjs
```

**3a. Send the USDC (only if you intend to pay).** Implementer guide section 4 describes a manual transfer from a wallet. Send at least `priceUsdc` USDC (6 decimals) on Base to the `payTo` address from discovery, using the token `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, and note the transaction hash `txHash`. New payments must use the current discovery `payTo`. The reference client does not send USDC; it redeems a transaction that has already been paid. This is a real Base mainnet payment, and unused credit is not refunded on-chain. [114][115]

Example (illustrative), the guide's dry run, which does not touch the chain:

`~text
[dry-run] transfer 220000 atomic USDC to <payTo> tx=0x<your-tx>
`~

**4. Build the message for the intended route.** Join five lines with LF characters and do not add a trailing newline. Lowercase the transaction hash inside the signed message. Use the current Unix time in seconds and the same watch id as X-Harbinger-Watch. Remove any leading /api prefix from the signed route. [114][115]

```text
X403-HP-2.1 grant
tx: <txHash lowercase>
route: /v1/hooks
watch: w_btc_10_1h
ts: <unixSeconds>
```

**5. Sign in JavaScript or Python.** The signing wallet must be the wallet that paid. Both libraries apply EIP-191 personal-message signing. Keep the 0x prefix that they return: the header is hp2.1.<txHash>.<ts>.<0x-prefixed-signature>. The specification recommends this prefix and describes it as optional on the wire; including it follows the implementer guide. The standalone example files examples/hp2-grant.mjs and examples/hp2-grant.py are being updated. At merge commit 65b0c3b they still generate legacy hp2, so the examples below follow the hp2.1 specification and implementer guide and read keys from environment variables. The EVM_PRIVATE_KEY and HARBINGER_TX_HASH names here are application variables for these examples. [114][115][129]

```bash
pip install 'eth-account==0.14.0'
```

```javascript
import { privateKeyToAccount } from "viem/accounts";

// FAKE example: FAKE_PRIVATE_KEY_DO_NOT_USE. Never fund or use a fake key.
const payer = privateKeyToAccount(process.env.EVM_PRIVATE_KEY as `0x${string}`);
const txHash = process.env.HARBINGER_TX_HASH;
const watchId = "w_btc_10_1h";
const route = "/v1/hooks"; // use /v1/stream for stream access
const ts = Math.floor(Date.now() / 1000);

const message = [
  "X403-HP-2.1 grant",
  "tx: " + txHash.toLowerCase(),
  "route: " + route,
  "watch: " + watchId,
  "ts: " + ts,
].join("\n"); // LF separators, no trailing newline

const sig = await payer.signMessage({ message }); // EIP-191; viem returns 0x...
const grant = ["hp2.1", txHash, ts, sig].join(".");
// Send grant in X-Harbinger-Grant together with X-Harbinger-Watch.
// Treat the completed grant as a bearer credential.
```

```python
import os
import time
from eth_account import Account
from eth_account.messages import encode_defunct

# FAKE example: FAKE_PRIVATE_KEY_DO_NOT_USE. Never fund or use a fake key.
private_key = os.environ["EVM_PRIVATE_KEY"]
tx_hash = os.environ["HARBINGER_TX_HASH"]
watch_id = "w_btc_10_1h"
route = "/v1/hooks"  # use /v1/stream for stream access
ts = int(time.time())

message = "\n".join([
    "X403-HP-2.1 grant",
    f"tx: {tx_hash.lower()}",
    f"route: {route}",
    f"watch: {watch_id}",
    f"ts: {ts}",
])
signed = Account.sign_message(encode_defunct(text=message), private_key=private_key)
sig = signed.signature.to_0x_hex()  # includes the 0x prefix
grant = f"hp2.1.{tx_hash}.{ts}.{sig}"
# Use a fresh timestamp and signature for every request.
```

**6. Register a webhook.** Send the signed grant to POST /v1/hooks. Registration and webhook polling must both sign route /v1/hooks; a grant for /v1/stream is not interchangeable. Save the per-registration hookSecret returned by the service in secure storage. This command illustrates a live request and requires a real prepaid grant. [114][115]

```bash
# GRANT_HOOKS is a fresh hp2.1 grant signed for /v1/hooks.
# FAKE example: hp2.1.FAKE_TX.0.0xFAKE_SIGNATURE_DO_NOT_USE
curl -sS -X POST "$ORIGIN/v1/hooks" \
  -H "Content-Type: application/json" \
  -H "X-Harbinger-Watch: $WATCH" \
  -H "X-Harbinger-Grant: $GRANT_HOOKS" \
  -d '{"callbackUrl":"https://your.app/hook"}'
```

**7. Verify webhook deliveries and poll.** Verify that X-Harbinger-Signature equals sha256= followed by the HMAC-SHA256 of the raw request body, using hookSecret. Use a constant-time comparison. The default webhook pump runs once a day, at 12:00 UTC (07:00 Winnipeg time on Dec 30, 2026), so polling is still recommended. Create a new signature with a fresh timestamp for every poll. [114][115][129]

A2A with x402 uses the same x402 wallet signing process. Follow the x402 walkthrough, but remember that the A2A x402 Payments Extension v0.2 uses x402 v1 payloads. Check the extension and the SDK version before adapting code; we have not verified an x402 v2 A2A implementation. [32]

---

## Harbinger feature examples (operator-owned)

> 🔶 **Payments**

> **Disclosure.** x403 Harbinger (operator-owned) was created by our team. These examples describe v1.1 at main commit [6002bf3](https://github.com/nicsins/x403-harbinger/commit/6002bf3ff118fe3eda9d02a16833a7c4efdfd9de), checked Dec 30, 2026.

All paid-flow messages below are illustrative. Values marked FAKE or placed in angle brackets are not real credentials. Some responses are shortened and marked as excerpts. Harbinger settles on <a id="use-term-base"></a>[Base](#term-base) <a id="use-term-testnet-mainnet"></a>[mainnet](#term-testnet-mainnet), and there is no testnet payment flow, so read the key-safety guidance before paying [152][153]. Send grants only over HTTPS and never in a query string.

### 1. Discovery

**What it's for:** lets any agent learn the protocol version, network, payment address and delivery methods before paying. No grant is needed [152][153][155].

*Request*

```http
GET /.well-known/harbinger HTTP/2
Host: www.x403-harbinger.com
```

*Response (excerpt; payment address replaced with a placeholder)*

```http
HTTP/2 200 OK
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
Cache-Control: public, max-age=60

{
  "protocol": "x403-HARBINGER/1.0",
  "name": "Harbinger",
  "document": "X403-HP-2",
  "asset": "USDC",
  "network": "base",
  "chain": "eip155:8453",
  "payTo": "<PAYTO_FROM_DISCOVERY>",
  "index": "/v1/index",
  "watches": "/v1/watches",
  "notify": {
    "sse": "/v1/stream",
    "webhook": "/v1/hooks",
    "agentmail": {
      "status": "paused",
      "reason": "paid-notify-paused"
    }
  },
  "grant": {
    "scheme": "hp2",
    "schemes": [
      "hp2.1",
      "hp2"
    ],
    "preferred": "hp2.1",
    "header": "X-Harbinger-Grant",
    "hp21": {
      "scheme": "hp2.1",
      "form": "hp2.1.<BaseTxHash>.<unixSeconds>.<eip191Signature>"
    },
    "usdc": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
    "binding": "first-watch"
  }
}
```

The alias `/.well-known/x403.json` points to the same <a id="use-term-discovery-x402-bazaar"></a>[discovery](#term-discovery-x402-bazaar) document [155].

*Discovery alias: request and response*

```http
GET /.well-known/x403.json HTTP/2
Host: www.x403-harbinger.com

HTTP/2 200 OK
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
Link: <https://www.x403-harbinger.com/.well-known/harbinger>; rel="canonical"

{
  "alias": true,
  "canonical": "https://www.x403-harbinger.com/.well-known/harbinger",
  "protocol": "x403-HARBINGER/1.0",
  "note": "This alias exists so crawlers that still look for x403.json find Harbinger."
}
```

### 2. Choosing a watch and opening a monitor

**What it's for:** a watch defines the condition to observe, its time window and its price. In v1.1 the publisher defines a fixed catalog; subscribers choose an existing watch rather than create a custom one. The subscriber's first successful paid request opens a monitor, which is one running observation of that watch [152][155].

*Request: list watches*

```http
GET /v1/watches HTTP/2
Host: www.x403-harbinger.com
```

*Response (excerpt: one listed watch)*

```http
HTTP/2 200 OK
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0

{
  "protocol": "x403-HARBINGER/1.0",
  "watches": [
    {
      "id": "w_btc_10_1h",
      "name": "BTC 10% in one hour",
      "thesis": "Spot bitcoin prints a 10% hour. Historically rare. Lagging books and perps still quoting the last regime.",
      "logic": "any",
      "windowMs": 3600000,
      "advantageMs": 2400,
      "priceUsdc": 0.22,
      "billing": "per-ping",
      "deliveries": [
        "sse",
        "agentmail"
      ],
      "hot": true,
      "conditions": [
        {
          "id": "leg_w_btc_10_1h_btc_60",
          "event": "btc.move.10pct.60m",
          "label": "BTC ±10% / 1h",
          "source": "market"
        }
      ]
    }
  ]
}
```

The `advantageMs` value is an editorial catalog estimate, not a measured lead time. Opening the monitor is shown in example 4, after the challenge and payment [152].

### 3. The 403 challenge

**What it's for:** tells an unpaid caller what a watch costs and where to pay. Harbinger uses 403, not 402. Compare the challenge's `payTo` with discovery and stop if they differ [152][153].

*Request*

```http
GET /v1/stream HTTP/2
Host: www.x403-harbinger.com
Accept: application/json
X-Harbinger-Watch: w_btc_10_1h
```

*Response (excerpt; grant details shortened)*

```http
HTTP/2 403 Forbidden
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Forbidden: grant-required
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Event: btc.move.10pct.60m
X-Harbinger-Price: 0.22 USDC
X-Harbinger-Advantage-Window: 2400
X-Harbinger-Delivery: sse

{
  "protocol": "x403-HARBINGER/1.0",
  "document": "X403-HP-2",
  "urn": "urn:x403:harbinger:1.0",
  "status": 403,
  "forbidden": "grant-required",
  "meaning": "Forbidden from this event stream until a Harbinger grant is presented.",
  "watch": "w_btc_10_1h",
  "event": "btc.move.10pct.60m",
  "price": "0.22 USDC",
  "billing": "per-ping",
  "advantageWindow": "2400ms",
  "asset": "USDC",
  "network": "eip155:8453",
  "payTo": "<PAYTO_FROM_DISCOVERY>",
  "grant": {
    "scheme": "hp2",
    "schemes": [
      "hp2.1",
      "hp2"
    ],
    "preferred": "hp2.1",
    "usdc": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
  },
  "delivery": [
    "sse"
  ]
}
```

### 4. Payment and hp2.1 grant signing

**What it's for:** the payment creates prepaid credit, and the payer's signature authorizes a specific route and watch. This illustrative payment is 0.44 USDC, or 440000 <a id="use-term-atomic-units"></a>[atomic units](#term-atomic-units) because USDC has six decimals, which buys two uses [152][153].

*Payment in the subscriber's wallet (illustrative)*

```json
{
  "network": "eip155:8453",
  "asset": "USDC",
  "tokenContract": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
  "to": "<PAYTO_FROM_DISCOVERY>",
  "amountAtomic": "440000",
  "resultingTransaction": "0xFAKE_TX_HASH_EXAMPLE"
}
```

After settlement, the payer signs this UTF-8 message with <a id="use-term-eip-191"></a>[EIP-191](#term-eip-191) `personal_sign`. Use line feeds and no trailing newline. Keep the <a id="use-term-private-key"></a>[private key](#term-private-key) in a local environment variable, a secrets manager or a hardware wallet; the repository has JavaScript and Python examples [153].

*Message to sign (illustrative)*

```text
X403-HP-2.1 grant
tx: 0xfake_tx_hash_example
route: /v1/stream
watch: w_btc_10_1h
ts: <FRESH_UNIX_SECONDS_1>
```

The server accepts timestamps within five minutes of its own time. Signing libraries return a `0x`-prefixed signature; the spec recommends that prefix but accepts signatures without it. EOA signatures are 65 bytes, and <a id="use-term-smart-wallet"></a>[smart-wallet](#term-smart-wallet) signatures can be longer [152]. A real transaction hash is hexadecimal; the FAKE placeholders only show the format.

*Request: open the monitor*

```http
GET /v1/stream HTTP/2
Host: www.x403-harbinger.com
Accept: application/json
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Grant: hp2.1.0xFAKE_TX_HASH_EXAMPLE.<FRESH_UNIX_SECONDS_1>.0xFAKE_STREAM_SIGNATURE_1
```

*Response (illustrative times, prices and identifiers)*

```http
HTTP/2 202 Accepted
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Monitor: mon_FAKE_MONITOR_1
X-Harbinger-Watch: w_btc_10_1h

{
  "protocol": "x403-HARBINGER/1.0",
  "status": "pending",
  "watchId": "w_btc_10_1h",
  "monitorId": "mon_FAKE_MONITOR_1",
  "startedAt": "2026-12-30T18:00:00.000Z",
  "deadlineAt": "2026-12-30T19:00:00.000Z",
  "pollAfter": 30,
  "firedAt": null,
  "consumed": false,
  "baseline": {
    "btc": {
      "price": 100000,
      "asOf": "2026-12-30T17:59:59.000Z"
    }
  },
  "grant": {
    "watchId": "w_btc_10_1h",
    "used": 0,
    "quota": 2,
    "expiresAt": "2026-12-31T18:05:00.000Z"
  }
}
```

Opening a monitor and checking a pending monitor do not consume <a id="use-term-quota"></a>[quota](#term-quota). Legacy <a id="use-term-grant-hp2-hp2-1"></a>[hp2](#term-grant-hp2-hp2-1) grants omit the watch from the signed message. They remain accepted during a transition, but new integrations must use hp2.1 [152].

### 5. JSON polling and fired or no-move results

**What it's for:** lets the subscriber check whether the event happened. A fire consumes one use and returns a receipt. If the window ends without a matching move, no use is consumed, but there is no refund transaction [152][155].

*Request: poll after the suggested 30 seconds*

```http
GET /v1/stream HTTP/2
Host: www.x403-harbinger.com
Accept: application/json
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Grant: hp2.1.0xFAKE_TX_HASH_EXAMPLE.<FRESH_UNIX_SECONDS_2>.0xFAKE_STREAM_SIGNATURE_2
X-Harbinger-Monitor: mon_FAKE_MONITOR_1
```

*Response when fired (excerpt; source metadata omitted)*

```http
HTTP/2 200 OK
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Monitor: mon_FAKE_MONITOR_1
X-Harbinger-Receipt: rcpt.w_btc_10_1h.FAKE_REC.EXAMPLE
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Correlation: n/a
X-Harbinger-Advantage-Window: 2400
X-Harbinger-Price: 0.22 USDC
X-Harbinger-Delivery: sse

{
  "protocol": "x403-HARBINGER/1.0",
  "status": "fired",
  "watchId": "w_btc_10_1h",
  "monitorId": "mon_FAKE_MONITOR_1",
  "event": "btc.move.10pct.60m",
  "correlation": null,
  "correlationNote": "<CORRELATION_NOTE>",
  "correlationSamples": 12,
  "advantageMs": 2400,
  "priceUsdc": 0.22,
  "receipt": "rcpt.w_btc_10_1h.FAKE_REC.EXAMPLE",
  "firedAt": "2026-12-30T18:30:00.000Z",
  "consumed": true,
  "conditions": [
    "btc.move.10pct.60m"
  ],
  "legs": [
    {
      "id": "leg_w_btc_10_1h_btc_60",
      "instrumentId": "btc",
      "event": "btc.move.10pct.60m",
      "direction": "<DIRECTION>",
      "thresholdPct": 10,
      "price": 110000,
      "asOf": "2026-12-30T18:30:00.000Z",
      "baseline": 100000,
      "pct": 10,
      "matched": true,
      "ignored": false
    }
  ],
  "delivery": [
    "sse"
  ],
  "settleTx": "0xFAKE_TX_HASH_EXAMPLE",
  "grant": {
    "watchId": "w_btc_10_1h",
    "used": 1,
    "quota": 2,
    "expiresAt": "2026-12-31T18:05:00.000Z"
  }
}
```

*Alternative response for a later monitor: no move (leg details omitted)*

```http
HTTP/2 200 OK
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Monitor: mon_FAKE_MONITOR_2
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Correlation: n/a

{
  "protocol": "x403-HARBINGER/1.0",
  "status": "no-move",
  "watchId": "w_btc_10_1h",
  "monitorId": "mon_FAKE_MONITOR_2",
  "firedAt": null,
  "consumed": false,
  "startedAt": "2026-12-30T18:31:00.000Z",
  "deadlineAt": "2026-12-30T19:31:00.000Z",
  "correlation": null,
  "correlationNote": "<CORRELATION_NOTE>",
  "correlationSamples": 0,
  "legs": [],
  "note": "No post-start threshold move inside the watch window. The grant was not consumed. There is no refund transaction.",
  "grant": {
    "watchId": "w_btc_10_1h",
    "used": 1,
    "quota": 2,
    "expiresAt": "2026-12-31T18:05:00.000Z"
  }
}
```

### 6. Delivery by SSE

**What it's for:** gives Server-Sent Events clients the current state of a monitor. In v1.1 the server sends one event and closes the connection, so the client reconnects with a fresh signature to check again [152][155].

*Request*

```http
GET /v1/stream HTTP/2
Host: www.x403-harbinger.com
Accept: text/event-stream
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Grant: hp2.1.0xFAKE_TX_HASH_EXAMPLE.<FRESH_UNIX_SECONDS_3>.0xFAKE_STREAM_SIGNATURE_3
X-Harbinger-Monitor: mon_FAKE_MONITOR_1
```

*Response (excerpt of the event data)*

```http
HTTP/2 200 OK
Content-Type: text/event-stream; charset=utf-8
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Monitor: mon_FAKE_MONITOR_1
X-Harbinger-Receipt: rcpt.w_btc_10_1h.FAKE_REC.EXAMPLE
Cache-Control: no-store

event: ping
data: {"protocol":"x403-HARBINGER/1.0","status":"fired","watchId":"w_btc_10_1h","monitorId":"mon_FAKE_MONITOR_1","event":"btc.move.10pct.60m","receipt":"rcpt.w_btc_10_1h.FAKE_REC.EXAMPLE","consumed":true,"grant":{"watchId":"w_btc_10_1h","used":1,"quota":2,"expiresAt":"2026-12-31T18:05:00.000Z"}}
```

The event name is `pending`, `ping` (fired) or `no-move`. The full event data is the same JSON body that a JSON client would receive [152][155].

### 7. Delivery by webhook and HMAC verification

**What it's for:** lets the publisher send the fired result to the subscriber's HTTPS server. This example uses a separate payment, because one pending monitor uses only one delivery rail. Sign these requests for route `/v1/hooks` [152][155].

*Message to sign*

```text
X403-HP-2.1 grant
tx: 0xfake_webhook_tx_hash
route: /v1/hooks
watch: w_btc_10_1h
ts: <FRESH_UNIX_SECONDS_1>
```

*Request: register a webhook*

```http
POST /v1/hooks HTTP/2
Host: www.x403-harbinger.com
Content-Type: application/json
Accept: application/json
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Grant: hp2.1.0xFAKE_WEBHOOK_TX_HASH.<FRESH_UNIX_SECONDS_1>.0xFAKE_HOOKS_SIGNATURE_1

{
  "watchId": "w_btc_10_1h",
  "callbackUrl": "https://hooks.example.com/harbinger"
}
```

*Response*

```http
HTTP/2 202 Accepted
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Monitor: mon_FAKE_HOOK_MONITOR
X-Harbinger-Watch: w_btc_10_1h

{
  "protocol": "x403-HARBINGER/1.0",
  "status": "pending",
  "watchId": "w_btc_10_1h",
  "monitorId": "mon_FAKE_HOOK_MONITOR",
  "startedAt": "2026-12-30T18:00:00.000Z",
  "deadlineAt": "2026-12-30T19:00:00.000Z",
  "pollAfter": 30,
  "firedAt": null,
  "consumed": false,
  "baseline": {
    "btc": {
      "price": 100000,
      "asOf": "2026-12-30T17:59:59.000Z"
    }
  },
  "grant": {
    "watchId": "w_btc_10_1h",
    "used": 0,
    "quota": 2,
    "expiresAt": "2026-12-31T18:05:00.000Z"
  },
  "accepted": true,
  "hookSecret": "FAKE_HOOK_SECRET_DO_NOT_USE",
  "callbackUrl": "https://hooks.example.com/harbinger"
}
```

Store `hookSecret` securely. A real secret is 64 hexadecimal characters; the value shown is fake. The callback must be a public HTTPS address, and registration does not consume quota [152][155].

*Delivery to the subscriber (excerpt; the actual body is the full fired result)*

```http
POST /harbinger HTTP/2
Host: hooks.example.com
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Signature: sha256=<HMAC_OF_THE_RAW_BODY>
X-Harbinger-Delivery-Id: mon_FAKE_HOOK_MONITOR
X-Harbinger-Version: x403-HARBINGER/1.0

{"protocol":"x403-HARBINGER/1.0","status":"fired","watchId":"w_btc_10_1h","monitorId":"mon_FAKE_HOOK_MONITOR","event":"btc.move.10pct.60m","receipt":"rcpt.w_btc_10_1h.FAKE_REC.EXAMPLE","firedAt":"2026-12-30T18:30:00.000Z","consumed":true,"settleTx":"0xFAKE_WEBHOOK_TX_HASH","grant":{"watchId":"w_btc_10_1h","used":1,"quota":2,"expiresAt":"2026-12-31T18:05:00.000Z"}}
```

Calculate <a id="use-term-hmac"></a>[HMAC-SHA256](#term-hmac) over the exact raw request body before parsing it, and compare in constant time. Use the `hookSecret` string itself as the key. This webhook signature is separate from the wallet's EIP-191 signature [152][153][155].

*Receiver verification (JavaScript / Node.js)*

```javascript
import { createHmac, timingSafeEqual } from "node:crypto";

// rawBody: the exact request body as a Buffer or UTF-8 string.
// Load HOOK_SECRET from your environment or a secrets manager.
export function verifyHarbinger(rawBody, receivedHeader) {
  const secret = process.env.HOOK_SECRET;
  if (!secret || typeof receivedHeader !== "string") return false;
  const expected = "sha256=" + createHmac("sha256", secret)
    .update(rawBody).digest("hex");
  const a = Buffer.from(expected);
  const b = Buffer.from(receivedHeader);
  return a.length === b.length && timingSafeEqual(a, b);
}
```

*Receiver response (illustrative; the receiver chooses its own error response)*

```http
HTTP/2 204 No Content
```

The publisher treats any 2xx response from the receiver as delivered. If verification fails, the receiver should reject the message. A no-move result does not produce a webhook. The default delivery job runs once a day at 12:00 UTC (06:00 Central Standard Time), checking up to 50 pending monitors and 50 queued deliveries per run, so time-sensitive subscribers should also poll [152][153][155].

*Request: poll for the webhook result*

```http
GET /v1/hooks HTTP/2
Host: www.x403-harbinger.com
Accept: application/json
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Grant: hp2.1.0xFAKE_WEBHOOK_TX_HASH.<FRESH_UNIX_SECONDS_2>.0xFAKE_HOOKS_SIGNATURE_2
X-Harbinger-Monitor: mon_FAKE_HOOK_MONITOR
```

This returns the same pending, fired or no-move JSON as `/v1/stream`. The receiver can use `X-Harbinger-Delivery-Id` to recognize repeated deliveries [152][155].

### 8. Quota, renewal and patrol

**What it's for:** lets a subscriber use prepaid credit more than once and start another observation after one ends. A payment remains permanently bound to its first watch [152].

| Billing mode | Quota | Expiry |
|---|---|---|
| per-ping | floor(amount paid ÷ watch price), up to 10. Example: 0.44 ÷ 0.22 = 2 uses. | 24 hours or the watch window, whichever is longer, plus 5 minutes, from first redemption. |
| session | 288 consumed uses under a fair-use cap. | Same rule. An open monitor can extend coverage through its deadline plus 5 minutes. |

*Request: renew after a terminal result (omit the old monitor header)*

```http
GET /v1/stream HTTP/2
Host: www.x403-harbinger.com
Accept: application/json
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Grant: hp2.1.0xFAKE_TX_HASH_EXAMPLE.<FRESH_UNIX_SECONDS_4>.0xFAKE_STREAM_SIGNATURE_4
X-Harbinger-Renew: 1
```

*Response*

```http
HTTP/2 202 Accepted
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Monitor: mon_FAKE_MONITOR_2
X-Harbinger-Watch: w_btc_10_1h

{
  "protocol": "x403-HARBINGER/1.0",
  "status": "pending",
  "watchId": "w_btc_10_1h",
  "monitorId": "mon_FAKE_MONITOR_2",
  "startedAt": "2026-12-30T18:31:00.000Z",
  "deadlineAt": "2026-12-30T19:31:00.000Z",
  "pollAfter": 30,
  "firedAt": null,
  "consumed": false,
  "baseline": {
    "btc": {
      "price": 110000,
      "asOf": "2026-12-30T18:30:59.000Z"
    }
  },
  "grant": {
    "watchId": "w_btc_10_1h",
    "used": 1,
    "quota": 2,
    "expiresAt": "2026-12-31T18:05:00.000Z"
  }
}
```

Renewal starts a new monitor using remaining credit; it does not add credit. Once credit is exhausted or expired, the subscriber needs a new payment. Unused credit is forfeited at expiry or exhaustion [152][155]. If the request also includes an existing monitor header, the stream route returns or evaluates that monitor instead of renewing it [155].

*Response when renewal is attempted with no credit left (excerpt)*

```http
HTTP/2 403 Forbidden
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Forbidden: grant-exhausted

{
  "protocol": "x403-HARBINGER/1.0",
  "status": 403,
  "forbidden": "grant-exhausted",
  "grantBinding": {
    "watchId": "w_btc_10_1h",
    "used": 2,
    "quota": 2,
    "expiresAt": "2026-12-31T18:05:00.000Z"
  },
  "watch": "w_btc_10_1h",
  "price": "0.22 USDC"
}
```

**Patrol** scans the publisher's watch catalog. Each successful patrol call consumes one use immediately. Sign a separate grant for `/v1/patrol`; if the watch header is omitted, it defaults to `w_btc_10_1h` [152][155].

*Request: patrol*

```http
POST /v1/patrol HTTP/2
Host: www.x403-harbinger.com
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Grant: hp2.1.0xFAKE_TX_HASH_EXAMPLE.<FRESH_UNIX_SECONDS_5>.0xFAKE_PATROL_SIGNATURE_5
```

*Response (illustrative shortened arrays)*

```http
HTTP/2 200 OK
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Receipt: patrol.<UNIX_MILLISECONDS>

{
  "protocol": "x403-HARBINGER/1.0",
  "fired": 0,
  "live": 0,
  "ranAt": "2026-12-30T18:40:00.000Z",
  "note": "<PATROL_NOTE>",
  "notables": [],
  "pairs": [],
  "tape": [],
  "watches": [
    {
      "id": "w_btc_10_1h",
      "name": "BTC 10% in one hour",
      "fired": false,
      "score": 0,
      "event": "btc.move.10pct.60m",
      "legs": []
    }
  ]
}
```

### 9. Replay protection

**What it's for:** prevents the same signed request header from being accepted repeatedly. The server records each accepted transaction-and-signature pair for 600 seconds. Every request needs a fresh timestamp and signature; leave at least one second between signatures for the same transaction and route [152][153].

*Request: resending an already used header*

```http
GET /v1/stream HTTP/2
Host: www.x403-harbinger.com
Accept: application/json
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Grant: hp2.1.0xFAKE_TX_HASH_EXAMPLE.<FRESH_UNIX_SECONDS_1>.0xFAKE_STREAM_SIGNATURE_1
```

*Response (excerpt)*

```http
HTTP/2 403 Forbidden
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Forbidden: grant-replayed

{
  "protocol": "x403-HARBINGER/1.0",
  "status": 403,
  "forbidden": "grant-replayed",
  "watch": "w_btc_10_1h"
}
```

To recover, sign a new message with the current time. A grant presented for a different watch is rejected with `grant-bound-to-other-watch` [152][154].

> **Open security issue.** As of main 6002bf3, <a id="use-term-signature-malleability"></a>[signature malleability](#term-signature-malleability) remains an open issue in Harbinger's <a id="use-term-replay-attack"></a>[replay protection](#term-replay-attack): equivalent forms of a signature may not always be recognized as a repeated request. The planned fix is to enforce consistent signature rules and track replays using the signed content. That fix is not in the main commit reviewed here, and the proposed v1.2 design must wait until it is complete [152][155].

### 10. Crawl gate

**What it's for:** the spec describes a paid gate for crawlers that send `X-Harbinger-Crawl: 1` to selected catalog paths. Requests to `/v1/watches` and `/v1/index` without that header remain public [152][155].

*Request without a grant*

```http
GET /v1/watches HTTP/2
Host: www.x403-harbinger.com
X-Harbinger-Crawl: 1
```

*Response (excerpt)*

```http
HTTP/2 403 Forbidden
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Forbidden: grant-required
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Price: 0.22 USDC

{
  "protocol": "x403-HARBINGER/1.0",
  "status": 403,
  "forbidden": "grant-required",
  "watch": "w_btc_10_1h",
  "price": "0.22 USDC",
  "asset": "USDC",
  "network": "eip155:8453",
  "payTo": "<PAYTO_FROM_DISCOVERY>",
  "delivery": [
    "sse"
  ]
}
```

**Current status:** [PR #30](https://github.com/nicsins/x403-harbinger/pull/30) was merged to main as 7cd19a9 on Dec 30, 2026. Crawl-flagged requests now fail closed with a 403 on main: every such request receives the <a id="use-term-http-403"></a>[403 challenge](#term-http-403) above, with or without a grant, until a verified crawl path is built. The previous crawl check at 6002bf3 had a known security weakness and did not apply the same signed-grant checks as paid watch requests. Ordinary public listings and paid watch-bound flows remain unchanged [155][156].

*Example (illustrative), 6002bf3, before PR #30: request with a grant and the response when the crawl check accepted it*

```http
GET /v1/watches HTTP/2
Host: www.x403-harbinger.com
X-Harbinger-Crawl: 1
X-Harbinger-Grant: hp2.1.0xFAKE_TX_HASH_EXAMPLE.<UNIX_SECONDS>.0xFAKE_SIGNATURE

HTTP/2 200 OK
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0

{
  "protocol": "x403-HARBINGER/1.0",
  "watches": [
    {
      "id": "w_btc_10_1h"
    }
  ]
}
```

The 200 OK response above, an excerpt showing only the watch id, is from the 6002bf3 example and shows the behavior from before PR #30. **Merged in PR #30 (7cd19a9, Dec 30, 2026):** crawl-flagged requests now fail closed with a 403 on main, and the same request receives the following response (excerpt).

*Main 7cd19a9 (merged PR #30, Dec 30, 2026): crawl-flagged requests fail closed; 403 response to any crawl-flagged request. The 6002bf3 200 OK example above shows the behavior from before PR #30.*

```http
HTTP/2 403 Forbidden
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Forbidden: grant-required

{
  "protocol": "x403-HARBINGER/1.0",
  "status": 403,
  "forbidden": "grant-required",
  "watch": "w_btc_10_1h"
}
```

### 11. Errors and paused email delivery

**What it's for:** gives agents a consistent reason when a request cannot proceed, so they can correct it or retry later. Webhook routes return a shorter body for 403 errors [154][155].

| Status | Reason | Meaning and next step |
|---|---|---|
| 400 | `watch-required`, `unknown-watch` | Send a valid watch id from `/v1/watches`. |
| 400 | `watch-not-on-price-trigger` | The selected watch has no price conditions supported by this route. |
| 400 | `callback-invalid` | Use a public HTTPS callback URL. |
| 403 | `grant-required`, `insufficient-payment` | Provide a valid grant tied to a payment of at least the watch price. |
| 403 | `grant-stale`, `grant-bad-signature` | Check the clock, route, watch and payer, then sign again. |
| 403 | `grant-replayed` | Sign a fresh request. |
| 403 | `grant-bound-to-other-watch` | Use the original watch or a new payment. |
| 403 | `grant-expired`, `grant-exhausted` | Make a new payment. |
| 403 | `grant-hp1-deprecated` | Use hp2.1. |
| 403 | `grant-route-required` | The grant check lacked a route; this is expected only internally. |
| 404 | `monitor-not-found` | Check the monitor id, or open a monitor first. |
| 409 | `monitor-pending-other-kind`, `callback-locked` | Finish the existing monitor or keep its original rail and callback. |
| 503 | `grant-store-unavailable`, `quote-stale`, `quote-unavailable` | Retry later. |
| 503 | `paid-notify-paused` | The delivery method is paused; do not pay to use it. |

*Request and response: unknown monitor*

```http
GET /v1/stream HTTP/2
Host: www.x403-harbinger.com
Accept: application/json
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Grant: hp2.1.0xFAKE_TX_HASH_EXAMPLE.<FRESH_UNIX_SECONDS_6>.0xFAKE_STREAM_SIGNATURE_6
X-Harbinger-Monitor: mon_FAKE_UNKNOWN

HTTP/2 404 Not Found
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0

{
  "protocol": "x403-HARBINGER/1.0",
  "status": 404,
  "error": "monitor-not-found"
}
```

*Request and response: invalid webhook callback*

```http
POST /v1/hooks HTTP/2
Host: www.x403-harbinger.com
Content-Type: application/json
X-Harbinger-Watch: w_btc_10_1h
X-Harbinger-Grant: hp2.1.0xFAKE_WEBHOOK_TX_HASH.<FRESH_UNIX_SECONDS_3>.0xFAKE_HOOKS_SIGNATURE_3

{
  "callbackUrl": "http://hooks.example.com/harbinger"
}

HTTP/2 400 Bad Request
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0

{
  "protocol": "x403-HARBINGER/1.0",
  "status": 400,
  "error": "callback-invalid",
  "reason": "https-required",
  "meaning": "Callback must be https and must not target a private, loopback, or metadata host. No quota was consumed."
}
```

*Request and response: webhook without a grant*

```http
POST /v1/hooks HTTP/2
Host: www.x403-harbinger.com
Content-Type: application/json
X-Harbinger-Watch: w_btc_10_1h

{
  "callbackUrl": "https://hooks.example.com/harbinger"
}

HTTP/2 403 Forbidden
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Forbidden: grant-required

{
  "forbidden": "grant-required"
}
```

Email delivery through AgentMail is defined in the spec, but sending email is currently paused [152][155].

*Request and response: paused email delivery*

```http
POST /v1/agentmail HTTP/2
Host: www.x403-harbinger.com
Content-Type: application/json

{
  "action": "send",
  "watchId": "w_btc_10_1h"
}

HTTP/2 503 Service Unavailable
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
Retry-After: 86400

{
  "protocol": "x403-HARBINGER/1.0",
  "status": 503,
  "error": "paid-notify-paused",
  "rail": "agentmail",
  "meaning": "AgentMail send stays paused. No grant is accepted or consumed here.",
  "free": [
    "/v1/tape",
    "/v1/watches",
    "/v1/agency",
    "/v1/index",
    "/v1/catalog/cards",
    "/edge",
    "/desk"
  ]
}
```

### 12. Proposed v1.2 freemium

> **Proposed: not available.** Everything in this subsection comes from an unpublished v1.2 design (December 30, 2026). It is not part of the current v1.1 service, and prices and limits may change.

**What it's for (proposed):** let a small group of invited, verified wallets try basic BTC and ETH price alerts for free, and offer separate paid searches for items, resources, locations or documents. The proposal gives each invited wallet two free price notifications per rolling 30 days, with JSON polling only. Paid find requests are proposed at 3 USDC on Base.

*Proposed v1.2 request: create a free alert*

```http
POST /v1/free/watches HTTP/2
Host: harbinger.example
Accept: application/json
Content-Type: application/json
X-Harbinger-Grant: hpf1s.<FAKE_FREE_SESSION_DO_NOT_USE>

{
  "watchId": "w_free_btc_up3_24h",
  "idempotencyKey": "example-watch-001"
}
```

*Proposed v1.2 response (excerpt)*

```http
HTTP/2 201 Created
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0

{
  "protocol": "x403-HARBINGER/1.0",
  "tier": "free",
  "freeId": "fg_FAKE_FREE_WATCH",
  "watchId": "w_free_btc_up3_24h",
  "status": "pending",
  "pollAfter": 30,
  "consumed": false,
  "grant": {
    "watchId": "w_free_btc_up3_24h",
    "used": 0,
    "quota": 1,
    "expiresAt": "2027-01-11T18:01:00Z"
  }
}
```

*Proposed v1.2 request and response: paid find challenge (excerpt)*

```http
GET /v1/funnel/unlock HTTP/2
Host: harbinger.example
Accept: application/json
X-Harbinger-Watch: u_FAKE_FIND
X-Harbinger-Grant: hpf1s.<FAKE_FREE_SESSION_DO_NOT_USE>

HTTP/2 403 Forbidden
Content-Type: application/vnd.x403.harbinger+json
X-Harbinger-Version: x403-HARBINGER/1.0
X-Harbinger-Forbidden: grant-required
X-Harbinger-Price: 3 USDC

{
  "protocol": "x403-HARBINGER/1.0",
  "status": 403,
  "forbidden": "grant-required",
  "watch": "u_FAKE_FIND",
  "event": "find.request",
  "price": "3 USDC",
  "billing": "per-ping",
  "asset": "USDC",
  "network": "eip155:8453",
  "payTo": "<PAYTO_FROM_DISCOVERY>",
  "funnel": {
    "amountAtomic": "3000000",
    "searchDays": 7,
    "ifNoMatch": "full refund or one replacement search"
  }
}
```

## Part 3. Reference

This part gathers the reference material for merchants, developers and other readers. Unknown means the reviewed material did not establish the answer.

- [Costs and fees](#costs-and-fees)
- [How money reaches the merchant](#how-money-reaches-the-merchant)
- [Refunds, chargebacks and disputes](#refunds-chargebacks-and-disputes)
- [Adoption summary](#adoption-summary)
- [Tax, invoicing, privacy, sanctions and countries](#tax-invoicing-privacy-sanctions-and-countries)
- [Comparison](#8-comparison)
- [Scope, obstacles and security by layer](#reference-scope)
- [Estimating energy, carbon and cost savings](#estimating-energy-carbon-and-cost-savings)
- [Terminology](#terminology)
- [Sources](#sources)

<a id="costs-and-fees"></a>
### Costs and fees

Unknown means this review did not find a sourced figure. Unknown does not mean free.

**Fees.** CDP Facilitator: first 1,000 onchain transactions per month free, then $0.001 each; verification always free [10b]. Coinbase FAQ: no processor fees or [chargeback](#term-chargeback) fees [10].

**[Fees](#term-fees).** Lightning routing fees apply to the payer's payment; no protocol fee is defined in the spec [1]. Specific routing fee levels were not researched.

| Protocol | Costs and minimum payments known from this review |
|---|---|
| x402 | Dexter is listed as a free public facilitator with no fees [13b]. For EIP-3009, Permit2 and ERC-7710, the facilitator pays gas; with transaction-proof, the client pays its own gas [11]. |
| MPP | Stripe minimums: 0.50 USD for cards and 0.01 OUSD for stablecoins. Stripe offers an optional hosted fee payer for Tempo gas [15]. Stripe's MPP fees: unknown. |
| Cloudflare Pay Per Crawl | The documented example price is USD 0.01 per crawl; re-crawls are charged again, and error responses are not billed [19][96][97]. Cloudflare's fees for publishers: unknown. |
| x403 Harbinger (operator-owned) | The subscriber prepays for a watch, and each watch lists its own price [20]. Other fees: unknown. |
| ACP, UCP, AP2, h402, Visa, Mastercard, Skyfire, Cloudflare Monetization Gateway, TollBit | Unknown: no fee figures were found in this review. |

Unknown across protocols: setup and hosting costs, the cost of converting cryptocurrency into money in a bank account, withdrawal fees, and who pays any refund fee. An illustrative comparison with a standard card fee is in [Micropayments](#micropayments).

<a id="how-money-reaches-the-merchant"></a>
### How money reaches the merchant

| Protocol | How the money reaches the seller | Timing and conversion to a bank account |
|---|---|---|
| L402 | The buyer pays a Lightning invoice in bitcoin. The server or its proxy runs or connects to the Lightning node that issues the invoice [1]. | Unknown. |
| x402 | The buyer's payment goes to the receiving address named by the seller [4]. The seller can use a facilitator or settle itself [91]. Timing depends on the flow model: the default settles after preparing the result, upfront settles first, and escrow uses two settlements [4]. Tempo x402 Facilitator accepts USDC on Base and pays sellers in OUSD on Tempo [13b]. | Cost and timing of conversion to a bank account: unknown. |
| MPP | Stripe supports cards and stablecoins. Stablecoin payments go to a Tempo deposit address, and Stripe converts them into the Stripe balance [15]. | Bank payout timing and conversion cost: unknown. |
| AP2 | AP2 records signed permission; a separate payment method moves the money [26][32]. | Depends on that payment method; unknown. |
| ACP | The AI shopping app passes a payment token to the merchant. ACP works with compatible payment service providers, and the merchant remains merchant of record [28]. | Unknown. |
| UCP | Depends on the payment handler; details unknown. | Unknown. |
| Cloudflare Pay Per Crawl | Crawler operators are invoiced through Stripe in USD, and Cloudflare is merchant of record. Publishers connect a dedicated Stripe Connect account through the Cloudflare dashboard [18][19][96][98]. | Monthly payouts to publishers in good standing [98]. Payout minimums and settlement periods: unknown. |
| Cloudflare Monetization Gateway | Uses x402 at Cloudflare's edge and settles through the Coinbase x402 Facilitator [103][104]. | Unknown. |
| Skyfire | The seller charges the payment token, and Skyfire moves funds between wallets [78][79]. | Unknown. |
| Visa and Mastercard | Use card networks or tokens issued for agents [39][40][74]. | Unknown. |
| x403 Harbinger (operator-owned) | The subscriber sends USDC on Base to the receiving address from discovery [20][114][115]. | Conversion to a bank account: unknown. |
| h402 | Claims EVM, Solana and Arkade [17]. | Unknown. |

<a id="refunds-chargebacks-and-disputes"></a>
### Refunds, chargebacks and disputes

A refund returns money to the buyer. A chargeback reverses a card payment after the cardholder disputes it through their card issuer [143]. A dispute is a disagreement about a purchase.

- **x402:** `exact` and `upto` payments are irreversible once settled, so there are no chargebacks; the protocol has no built-in refund, but manual refunds are allowed: the merchant can send funds back to the payer address from the settlement record [10]. In practice, the merchant needs its own process for handling unhappy buyers and sending refunds. Who pays any refund fee: not established by the sources reviewed (**unverified**). The `auth-capture` scheme adds escrow that can be captured, voided or refunded [89]. CDP runs <a id="use-term-kyc-kyt-aml"></a>[OFAC](#term-kyc-kyt-aml) and KYT screening [10b].
- **AP2:** Checkout and Payment Mandates and Receipts together provide non-repudiable dispute evidence [26]. These signed records can show what was approved, but AP2 itself does not decide who wins a dispute or issue a refund.
- **x403 Harbinger (operator-owned):** unused prepaid credit is forfeited when the credit expires or when all uses have been consumed, not refunded on-chain [20]. Whether any off-chain refund is possible: not established by the sources reviewed (**unverified**).
- **MPP:** designed with receipts; disputes listed as a future extension area [14][16].
- **Cloudflare Pay Per Crawl:** crawler operators are invoiced through Stripe; error responses are not billed [96][97].
- **Screening / KYC:** facilitator-level (CDP) [10b]. Regulatory analysis is left for phase 2.

For every protocol's refund information, see the Refunds column in the [comparison table](#8-comparison). Entries marked Unverified, Not reviewed or Not specified are unknown. The rules for card chargebacks on agent purchases were not researched.

<a id="adoption-summary"></a>
### Adoption summary

**Adoption signals.** Figures are listed side by side with their source and date; no single figure is treated as authoritative.

| Source | Figure | Date / method |
|---|---|---|
| CDP Facilitator page [10b] | More than 100 million transactions and $28 million in payment volume across Base and Solana | Vendor figure, undated |
| Chainalysis [48] | Agentic payments on Base crossed 100 million transactions in about three quarters; much growth driven by meme coin farming; transactions of $1+ now represent 95% of volume | June 3, 2026; analytics firm |
| USENIX Security 2026 [49] | Studied "over 119 million recent Base and Solana transactions"; also reports findings on facilitator centralization | 2026; peer-reviewed measurement |

Whether x402 volume is mostly organic is contested. The sources above disagree in emphasis, and this document does not resolve it. Raw transaction counts should be treated with caution.

- **x403 Harbinger (operator-owned):** The GitHub repo shows 1 star (checked Dec 30, 2026). No external paid watches are recorded in this research.
- **ACP:** OpenAI is the first AI platform to implement ACP with ChatGPT [28].
- **llms.txt:** The proposal itself says thousands of sites publish one [43]. Whether this improves discovery, traffic or sales is unknown.
- **Mastercard Agent Pay for Machines:** The launch announcement names more than 30 supporters, including Cloudflare, Coinbase, Stripe and Tempo [102].

Public support does not by itself show that merchants can use a product today. Cloudflare Pay Per Crawl is a closed beta [18], Cloudflare Monetization Gateway has been in closed beta since Sept 30, 2026 [103], Visa Intelligent Commerce Connect is in pilot [74], and MPP's core is an Internet-Draft [16].

Unknown: how many ordinary shoppers buy through agents across these protocols, and verified results from small businesses using them.

<a id="tax-invoicing-privacy-sanctions-and-countries"></a>
### Tax, invoicing, privacy, sanctions and countries

This review did not establish most of the legal and compliance requirements below. Regulatory and compliance analysis is planned for a later phase.

| Question | What this review found |
|---|---|
| Tax | Unknown. Who calculates and collects sales tax or VAT, how to record cryptocurrency payments, and which tax duties remain when another company is merchant of record were not researched. |
| Invoicing and receipts | Cloudflare Pay Per Crawl invoices crawler operators through Stripe [96][97]. MPP was designed with receipts [14][16], and AP2 receipts can serve as dispute evidence [26]. How a merchant should issue its own invoices or reconcile cryptocurrency payments: unknown. |
| Privacy | The x402 project describes payments without account setup or personal information [162]; some services may still require accounts for other reasons. RSL 1.0 contains security and privacy considerations sections [52]. What customer data a merchant receives, what it must retain, and which privacy rules apply: unknown. |
| Sanctions and identity checks | CDP runs OFAC and KYT screening [10b]. Circle Facilitator screens buyer and seller [13b]. Identity checks required of merchants: unknown. |
| Countries | Cloudflare Monetization Gateway requires both buyers and sellers to be US-based [103][104]. How ACP availability differs by country or platform: unknown. Country availability for the other protocols: unknown. |

## 8. Comparison

Every protocol is described with the same columns, so readers can explore which approach suits their needs. Rows are sorted alphabetically. Our own protocol is marked "(operator-owned)".

> **Disclosure.** This document is maintained by Nic's crew. The crew operates x402 services on x402-micro-pay.com and grokzilla.shop, and created the x403 Harbinger notification protocol. See "Methodology and governance" for the conflict-of-interest rules.

| Protocol | Steward | Status code | Challenge | Proof | Rail | Verifier | Replay defense | Discovery | Refunds | Unit of sale |
|---|---|---|---|---|---|---|---|---|---|---|
| **ACP** | OpenAI, Stripe, Meta (lead maintainers) [69] | n/a (checkout API) [28] | Checkout session [28] | Payment credential token, e.g. Stripe Shared Payment Token [28] | PSP-dependent; merchant is merchant of record [28] | Merchant / PSP [28] | Not reviewed | Commerce protocol [28] | Merchant policy (not reviewed) | Checkout |
| **AP2** | Google; contributed to FIDO Alliance, standardization continuing in FIDO WGs [55][56] | n/a (mandates) [26] | Merchant-signed Checkout JWT [26] | SD-JWT mandates [26] | Any instrument [26] | Merchant, credential provider, processor [26] | Mandate hashes, receipts [26] | Commerce protocol | Dispute evidence [26] | Purchase authorization |
| **Cloudflare Pay Per Crawl** | Cloudflare [18] | 402 [19] | `crawler-price` [19] | Signed price headers [19] | Stripe invoicing, USD; Cloudflare merchant of record [96][98] | Cloudflare [18] | Web Bot Auth signatures [19] | None documented | Unverified | One crawl |
| **h402** | BitGPT [17] | 402 (x402 schema) [17] | x402-like [17] | x402-like [17] | Claims EVM, Solana and Arkade [17] | Unverified | Unverified | Unverified | Unverified | Resource access |
| **L402** | Lightning Labs [1] | 402 (401 on bad credential) [1] | `WWW-Authenticate: L402` [1] | Macaroon + preimage [1] | Lightning (BTC) [1] | Server / Aperture [1] | Caveats, expiry [1] | None in spec | Not specified | Resource access |
| **Mastercard Agent Pay / Agent Pay for Machines** | Mastercard [39][102] | n/a (<a id="use-term-card-network"></a>[card network](#term-card-network) program) | Not reviewed | Agentic tokens [39] | Card network [39] | Mastercard / issuer (not reviewed) | Not reviewed | Not reviewed | Card-network rules (not reviewed) | Tokenized card payment |
| **MPP** | Tempo + Stripe [14] | 402 [16] | `WWW-Authenticate: Payment` [16] | `Authorization: Payment` [16] | Stablecoins, cards, Lightning and other methods [14][94] | Server / payment method [16] | Single-use proofs, challenge binding [16] | Discovery draft [16] | Method-dependent | Resource access, session or subscription |
| **Skyfire (KYAPay)** | Skyfire [78] | Not reviewed | Seller states required token (not reviewed) | Signed JWT `kya`, `pay` or `kya-pay` token [78] | Skyfire wallets [79] | Seller verifies token; Skyfire settles [79] | Not reviewed | Not reviewed | Not reviewed | Micropayment, checkout, subscription or access [78] |
| **UCP** | Google [42] | n/a (commerce protocol) | Checkout [42] | Not reviewed | Payment-handler dependent (not reviewed) | Not reviewed | Not reviewed | Commerce protocol | Not reviewed | Checkout |
| **Visa Intelligent Commerce / TAP** | Visa [38][74] | n/a (recognition and orchestration) | Not applicable | RFC 9421 signatures (TAP) [38] | Card networks and token providers; accepts payments initiated via TAP, MPP, ACP, UCP [74] | Merchant verifies signatures against Key Store [38] | `nonce`, `created`, `expires` in signature [38] | AI-ready catalog [40] | Card-network rules (not reviewed) | Agent recognition and payment orchestration |
| **x402 v1** | Coinbase (historic) [9] | 402 [7] | JSON body [7] | `X-PAYMENT` [7] | Stablecoins; v1 network names such as `base-sepolia` [7] | Facilitator or self [4] | EIP-3009 nonce [4] | Informal, via `outputSchema` [8] | Settled payments are irreversible; no built-in protocol refund, but manual refunds are allowed: the merchant can send funds back to the payer [10] | Resource access |
| **x402 v2** | x402 Foundation / Linux Foundation [9] | 402 [6b] | `PAYMENT-REQUIRED` [6b] | `PAYMENT-SIGNATURE` [6b] | Many chains and tokens [13] | Facilitator or self [4] | EIP-3009 nonce [4] | Bazaar [8] | Settled payments are irreversible; no built-in protocol refund, but manual refunds are allowed: the merchant can send funds back to the payer [10] | Resource access |
| **x403 Harbinger (operator-owned)** | nicsins, kwizzlesurp and Grokzilla [20] | **403** [20] | 403 body + `X-Harbinger-*` [20] | `X-Harbinger-Grant` hp2.1 or legacy hp2 [115][100] | USDC on Base [20] | Edge reads chain logs [20] | Single-use signed headers, binding store [20] | `/.well-known/harbinger` [20] | Unused credit forfeited [20] | Notification watch (prepaid quota) |

"Not reviewed" means this revision did not check that cell against a primary source; it is left for the per-protocol wiki pages.

> **Operator services (disclosed).** The crew operates pay-per-call x402 services. `https://x402-micro-pay.com/llms.txt` describes pay-per-call x402 in USDC on Base, and the x403 Harbinger discovery document links `/llms.txt` (checked Dec 30, 2026) [22]. These are listed here as operator-owned examples only and are not recommendations.

---

### 8.1 Scope, obstacles and security by protocol

> **Disclosure.** This document is maintained by Nic's crew, which operates x402 services on x402-micro-pay.com and grokzilla.shop and created x403 Harbinger. Our own protocol is described using the same columns as every other protocol.

Alphabetical order. These companion tables cover scope, practical obstacles and security. Existing security concerns cite the source that documents them. Potential security concerns are our analysis of possible threats, not documented facts. Missing information does not mean a protocol has no obstacles or risks.

| Protocol | What it isn't | Known obstacles | Security concerns: Existing | Security concerns: Potential |
|---|---|---|---|---|
| **ACP** | Not an HTTP 402 per-request payment scheme, and the AI platform does not replace the merchant: the merchant remains merchant of record [28]. | Versions are date-based; 2026-04-17 deprecated 2026-01-30, so merchants and agents need to track compatible versions [70]. Technical and regulatory details vary by payment provider (not fully reviewed). | No published incident or advisory verified in this review. The protocol uses tokenized payment credentials; Stripe's Shared Payment Token is its first PSP mechanism [28]. | Analysis, not a documented fact: Stolen or over-broad payment credentials, or changes between the checkout an agent approved and the one a merchant completes. |
| **AP2** | Not a payment rail: AP2 authorizes purchases and records evidence, while another payment instrument moves the money [26][32]. It relies on a separate commerce protocol for catalogs and checkout. | Governance is still developing: AP2 was contributed to FIDO Alliance, and its specification remains in Google's repository [55][56]. Integrating it involves several roles, from shopping agent to payment processor [26]. | AP2 itself treats an agent as a possible attacker and therefore requires tamper-evident mechanisms [26]. Detailed dispute resolution, retention and retrieval are outside the specification [26]. | Analysis, not a documented fact: A shopping agent could buy outside a user's intended limits if an open mandate is too broad, or a compromised key could sign unwanted mandates. |
| **Cloudflare Pay Per Crawl** | Not an x402 product and not a general payment protocol. It bills crawler operators through Stripe for content access [18][96]. | Closed beta; publishers need a dedicated new Stripe Connect account, and payouts are monthly [18][98]. WAF or Bot Management blocks take precedence over charging [18]. | Cloudflare documents that WAF and Bot Management rules override pay-per-crawl charging [18]. Web Bot Auth, which Pay Per Crawl requires, defines no revocation mechanism; removing a key from its directory is the remedy [36][19]. | Analysis, not a documented fact: Repeated crawls beyond a crawler operator's intended budget, or misuse of a compromised crawler signing key. |
| **h402** | Not the same project as the x402 Foundation's x402. BitGPT describes it as building on x402 with small schema differences [17]. A formal specification separate from x402 was not found in this review (unverified). | No commits since Nov 7, 2025, although the repository is not archived [95]. Its roadmap still lists unit tests, scheme documentation and public facilitator APIs as open items [95]. | h402's own roadmap lists adding a vulnerability process to SECURITY.md, unit tests and security best practices as unfinished tasks [95]. | Analysis, not a documented fact: Using an unmaintained implementation, or assuming compatibility with x402 v2 without testing. |
| **L402** | Not a card or stablecoin checkout protocol. Its payment evidence is a Lightning preimage, combined with a macaroon [1]. | Requires Lightning connectivity and liquidity (our assessment). The credential design means clients need to handle reuse and expiry [1]. | The specification documents interception of bearer credentials, spoofing by counterfeit servers, and the fact that macaroons alone do not prevent replay [1]. | Analysis, not a documented fact: A leaked credential could be reused until its expiry, usage limit or root-key deletion takes effect; an unexpectedly large invoice could spend more than intended. |
| **Mastercard Agent Pay / Agent Pay for Machines** | Not an openly published HTTP 402 wire protocol in the material reviewed; these are card-network programs built around agent payments [39][102]. | The announcements reviewed do not describe full integration details. Technical specifications were not reviewed, which may make independent implementation assessment harder. | No published incident or advisory verified in this review. Technical security details are not covered by the launch announcements [39][102]. | Analysis, not a documented fact: Misuse of an agentic token or unexpected high-frequency charges if an agent exceeds the limits its user intended. |
| **MPP** | Not a single payment network. MPP is an HTTP authentication scheme that can carry card, Lightning and other payment methods [14][94]. | The core is an Internet-Draft, active until Mar 13, 2027, rather than an RFC [92]. Stripe's card minimum of $0.50 limits very small card payments [15]. | The specifications require TLS, single-use proofs and challenge binding because credentials are bearer tokens [16]. This review found no separate published incident or advisory. | Analysis, not a documented fact: If a server fails to bind a challenge to the request, a credential could be reused for a different resource; each payment method also adds its own failure modes. |
| **Skyfire (KYAPay)** | Not only a payment protocol: it also issues identity tokens. A kya token alone proves identity and cannot be charged [78][79]. | Uses Skyfire to move funds between buyers' and sellers' wallets [79]. Refund and replay details were not verified in this review. | No published incident or advisory verified in this review. | Analysis, not a documented fact: A leaked payment or identity token could expose identity information or authorize an unwanted payment. |
| **UCP** | Not a payment settlement rail by itself. It coordinates cart, checkout and orders across commerce surfaces and says it interoperates with AP2, A2A and MCP [42]. | Support across merchants and AI surfaces was not measured here. Compatibility with AP2, A2A and MCP still requires each participant to implement the relevant interfaces. | No published incident or advisory verified in this review; the full UCP specification was not reviewed. | Analysis, not a documented fact: An agent could submit a cart or order that differs from what the shopper reviewed, unless the merchant and agent display and verify the same details. |
| **Visa Intelligent Commerce / TAP** | Not a general-purpose payment rail. TAP helps merchants recognize agents, and Intelligent Commerce Connect orchestrates payments across networks and protocols [38][74]. | Intelligent Commerce Connect was announced as a pilot [74]. Merchants need to verify signatures and retrieve public keys [38]. | Visa documents replay, manipulation and relay as threats that merchants must check signatures against, using timestamps and nonces [38]. | Analysis, not a documented fact: A merchant that skips nonce or expiry checks could accept a copied signed request; identity recognition could also be mistaken for approval of a specific purchase. |
| **x402 v1** | Not interchangeable with x402 v2: v1 uses a JSON body and different headers, network names and fields [6][7]. It does not itself guarantee delivery of the purchased resource. | Migration from v1 to v2 changes headers and payloads [6][7]. Discovery was informal through outputSchema [8]. Regulatory treatment of stablecoin payments was not analyzed here. | The USENIX Security 2026 study of x402 found violations in all 15 facilitators it tested; findings were disclosed and mitigations adopted [49]. The study is not specific to v1. Settled x402 payments are irreversible; refunds are manual [10]. | Analysis, not a documented fact: A client supporting only v1 could misread a v2 server's requirements; a server could receive payment and fail to deliver, leaving a manual refund. |
| **x402 v2** | Not limited to one chain or stablecoin [13]. The x402.org facilitator is for testnets [90], and listing a facilitator in the docs is not an endorsement by the x402 Foundation [13b]. | Facilitators are third parties with different networks and screening practices [13b]. Large PAYMENT-REQUIRED headers can cause problems; servers should stay at or under 8,190 bytes [6b]. Regulatory analysis remains for phase 2. | USENIX Security 2026 described Free Shopping, Asset Theft, Service Denial and Gas Abuse across evaluated x402 facilitators; findings were disclosed and mitigations adopted, including by Coinbase [49]. Settled exact and upto payments are irreversible [10]. | Analysis, not a documented fact: Facilitator outages or dependence on a small number of facilitators; leakage of transaction metadata; signed authorizations larger than a user expected. |
| **x403 Harbinger (operator-owned)** | Not HTTP 402 pay-for-resource. It sells grant-required notifications, and unused prepaid credit is not refunded on-chain [20]. | Early adoption: 1 GitHub star and no external paid watches recorded in this research as of Dec 30, 2026. v1.1 is merged but untagged. The default webhook pump runs daily, so subscribers should poll [20]. The validator is all rights reserved [25]. | Legacy hp2 does not bind the watch id, so an unredeemed hp2 grant could previously be bound to a different watch. The hp2.1 fix was merged in PR #24; legacy hp2 remains accepted with watch locking [23][100][131]. The crawl-path replay cache was process-local, meaning it was held in one process's memory; the shared-store fix was also merged in PR #24 [100][115][131]. Grants are bearer credentials [20]. | Analysis, not a documented fact: During the transition, accepting both hp2 and hp2.1 needs care so clients and servers agree on which format applies. Webhook secrets could be exposed if stored carelessly. |

<a id="reference-scope"></a>
## Scope, obstacles and security by layer

<a id="reference-scope-communication"></a>
### Communication and tools: scope, obstacles and security

**Scope, obstacles and security.** These companion tables cover scope, practical obstacles and security. Existing security concerns cite the source that documents them. Potential security concerns are our analysis of possible threats, not documented facts. Missing information does not mean a protocol has no obstacles or risks. ACP and UCP are covered in the corresponding table in section 8.

| Protocol | What it isn't | Known obstacles | Security concerns: Existing | Security concerns: Potential |
|---|---|---|---|---|
| **MCP** | MCP connects hosts and clients to tools, resources and prompts; it is not itself a payment protocol. Payments use additions such as x402's MCP transport or paidTool [33][4][47]. | Users need clear consent prompts for data access and tool calls. The official <a id="use-term-mcp-registry"></a>[MCP Registry](#term-mcp-registry) is still in preview [41]. | The MCP specification says it cannot enforce its security principles at the protocol level. Tool descriptions and annotations are untrusted unless they come from a trusted server, and tools can expose data and execute code [33]. | Analysis, not a documented fact: A malicious tool description could influence an agent to share data or authorize a paid action. |
| **A2A** | A2A lets independent agents collaborate without sharing internal state; payments are added through extensions [30][32]. It does not define a standard API for curated registries [73]. | Agents on versions before 0.3.0 may use the old agent.json path [72]. The A2A x402 extension v0.2 uses x402 v1 payloads [32]. | The A2A x402 extension requires verification of payment signatures, validation of payment data, <a id="use-term-nonce"></a>[nonce](#term-nonce) tracking and secure transport [32]. Agent Card signatures are optional [30]. | Analysis, not a documented fact: An unsigned or unverified Agent Card could misrepresent an agent's capabilities or services; extension clients and servers could differ on required extensions. |
| **ANP** | This review did not verify a payment mechanism for ANP. Not every ANP specification is final: ANP-06 and ANP-10 are drafts [35]. | Technical details and interoperability with other protocols were not reviewed in depth. | No documented security issue verified in this review. | Analysis, not a documented fact: Misconfigured trust between decentralized agents, or differences between draft and published specifications. |

<a id="reference-scope-identity"></a>
### Identity and trust: scope, obstacles and security

**Scope, obstacles and security.** These companion tables cover scope, practical obstacles and security. Existing security concerns cite the source that documents them. Potential security concerns are our analysis of possible threats, not documented facts. Missing information does not mean a protocol has no obstacles or risks. Visa, Mastercard and Skyfire are covered in the corresponding table in section 8.

| Protocol | What it isn't | Known obstacles | Security concerns: Existing | Security concerns: Potential |
|---|---|---|---|---|
| **Web Bot Auth** | Its working group puts HTTP APIs and agent-to-agent interfaces out of scope [57]. It identifies automated clients through signed requests [36]. | Internet-Draft. Signature verification adds processing overhead, which the draft discusses [36]. | The draft defines no revocation: a compromised key is removed from the directory and can keep verifying at verifiers until they refresh within the allowed caching period [36]. In plain words: if an agent's signing key is stolen, some websites may continue to trust that key until they refresh their list of valid keys. Missing <a id="use-term-tls"></a>[TLS](#term-tls) exposes signatures to attacks [36]. | Analysis, not a documented fact: A reverse proxy could strip or misuse signature headers, a case the draft also warns about [36]. |
| **KYA-OS** | KYA-OS is a standard maintained within DIF [76][77], not a payment rail (the system that moves the money, such as a blockchain or a card network). | Available descriptions of conformance Level 1 differ, so it is unverified which one is current [46][76]. | No published incident or advisory verified in this review. | Analysis, not a documented fact: Delegation credentials could give an agent broader authority than its principal intended, or a revoked delegation could remain accepted. |
| **A2A x402 Payments Extension** | Not a separate payment network, and no support for x402 v2 was found [32]. | The specification last changed Nov 3, 2025 [32]. Teams using x402 v2 would need to agree on how to interoperate. | The extension's security section names private-key handling, signature verification, input validation, [replay protection](#term-replay-attack) and transport security as requirements [32]. | Analysis, not a documented fact: Embedding x402 data inside AP2 mandates could cause inconsistent checks if one layer verifies data that the other does not. |

<a id="reference-scope-discovery"></a>
### Discovery: scope, obstacles and security

**Scope, obstacles and security.** These companion tables cover scope, practical obstacles and security. Existing security concerns cite the source that documents them. Potential security concerns are our analysis of possible threats, not documented facts. Missing information does not mean a protocol has no obstacles or risks.

| Protocol | What it isn't | Known obstacles | Security concerns: Existing | Security concerns: Potential |
|---|---|---|---|---|
| **llms.txt and llms-full.txt** | An informal proposal, not an access-control system and not a payment protocol [43]. llms-full.txt is a separate convention [80]. | Agents must choose to read these files; adoption figures come from the proposal itself [43]. | No documented security issue verified in this review. | Analysis, not a documented fact: An agent could treat untrusted text in a site index as instructions, or read stale pricing and endpoint information. |
| **MCP Registry** | Not intended to be consumed directly by host applications, which are expected to use downstream registries [41]. A listing verifies the namespace, rather than certifying server code [41]. | Still in preview [41]. Third-party directories have their own listing rules [83][84][85]. | The registry focuses on namespace authentication and metadata; it delegates security scanning of server code to package registries and downstream aggregators [41]. | Analysis, not a documented fact: A listing with a similar name could be mistaken for a different server, or metadata could become outdated. |
| **MCP Server Cards** | Server Card discovery uses <mcp-url>/server-card and the AI Catalog; a /.well-known/mcp location was considered and not recommended [81][82]. | Clients and servers may still use different discovery locations until more adopt SEP-2127. | No documented security issue verified in this review. | Analysis, not a documented fact: Pre-connection metadata could advertise inaccurate capabilities or outdated endpoints. |
| **x402 Bazaar and third-party x402 directories** | A directory listing helps agents find services; it is not itself a payment or a quality certification. | CDP indexes a route after settling its first payment [86]. Bazaar metadata adds to the size of <a id="use-term-http-headers"></a>[PAYMENT-REQUIRED](#term-http-headers) [8]. | No published security incident verified in this review. | Analysis, not a documented fact: Catalog entries could contain stale <a id="use-term-address-crypto"></a>[payment addresses](#term-address-crypto) or descriptors, so buyers should still check the live payment requirements. |

<a id="reference-scope-crawlers"></a>
### Crawlers and content access: scope, obstacles and security

**Scope, obstacles and security.** These companion tables cover scope, practical obstacles and security. Existing security concerns cite the source that documents them. Potential security concerns are our analysis of possible threats, not documented facts. Missing information does not mean a protocol has no obstacles or risks.

| Protocol | What it isn't | Known obstacles | Security concerns: Existing | Security concerns: Potential |
|---|---|---|---|---|
| **robots.txt** | Not access control: RFC 9309 says its rules are not a form of access authorization [44]. | Crawlers are asked to follow the rules; publishers needing to prevent access need separate controls [44]. | RFC 9309 includes security considerations and says implementors should treat robots.txt content as untrusted [44]. | Analysis, not a documented fact: Listing private paths in a public robots.txt file could draw attention to those paths. |
| **ai.txt variants and preference signals** | Spawning's root /ai.txt and the expired IETF draft for /.well-known/ai.txt are different formats [107][51]. AIPREF leaves enforcement and crawler authentication out of scope [50]. | Several overlapping signals exist, and the AIPREF drafts are not yet RFCs [50][105][106]. Publishers may find it hard to keep all signals consistent. | No specific incident verified in this review. | Analysis, not a documented fact: A crawler could apply the wrong interpretation when several files express different preferences. |
| **RSL 1.0** | Not a crawler-blocking mechanism by itself; it expresses licensing, usage and payment terms [52]. | Publishers and crawlers need to implement its XML vocabulary and optional OLP, CAP or EMS protocols [52]. | RSL 1.0 contains security and privacy considerations sections [52]; no specific incident was verified here. | Analysis, not a documented fact: Differences between license terms published in different locations could confuse crawlers. |
| **Cloudflare AI Crawl Control, Pay Per Crawl and TollBit** | These are commercial services for controlling or monetizing access to content [45][18][53], distinct from standards such as RFC 9309 [44]. | Pay Per Crawl is a closed beta [18]. TollBit's technical integration details were not reviewed. | Cloudflare documents that WAF and Bot Management blocks override Pay Per Crawl charging [18]. | Analysis, not a documented fact: A publisher could unintentionally block legitimate crawlers, or a crawler could incur charges from repeated fetches. |
| **Cloudflare Monetization Gateway** | Separate from Pay Per Crawl. It applies x402 at the edge [103]. | Closed beta since Sep 30, 2026; buyers and sellers must be US-based [103][104]. | No separate incident verified for this product. The general x402 findings in USENIX Security 2026 were not specific to this gateway [49]. | Analysis, not a documented fact: Edge configuration errors could leave routes unprotected or charge for routes intended to be free. |

### Estimating energy, carbon and cost savings

> **Estimates only.** Every result is an estimate. Use the ranges to see how much the result depends on assumptions. We have not yet measured Harbinger's energy use or savings; measured numbers will be added later from our own <a id="use-term-telemetry"></a>[telemetry](#term-telemetry).

Use the same time period for every input. N is the number of requests avoided per watch. If the notification service still needs some requests, subtract them first.

*Formulas (estimates)*

```text
N = baseline polling requests per watch − remaining Harbinger requests per watch
Avoided requests = W × N
Energy per request E (kWh) = data per request (KB) ÷ 1,000,000 × energy intensity (kWh/GB)
Energy saved (kWh) = W × N × E − additional energy (kWh)
Carbon saved (gCO2e) = energy saved (kWh) × grid carbon intensity (gCO2e/kWh)
Cost saved (USD) = W × N × cost per request (USD)
Bandwidth cost saved (USD) = W × N × data per request (KB) ÷ 1,000,000 × bandwidth price (USD/GB)
Electricity cost saved (USD) = energy saved (kWh) × electricity price (USD/kWh)
Net money saved (USD) = cost saved + bandwidth cost saved + electricity cost saved − W × Harbinger cost per watch
Gross avoided requests = W × baseline polling requests per watch
```

The basic formula is **polls avoided per watch × average energy per request (<a id="use-term-kilowatt-hour"></a>[kWh](#term-kilowatt-hour)) × <a id="use-term-carbon-intensity"></a>[grid carbon intensity](#term-carbon-intensity)**. We found no universal published figure for the energy of an HTTP request, so the default derives it from data transferred. You can instead enter your own energy per request. The gross result counts all baseline polls; the net result subtracts remaining Harbinger requests and any additional energy you enter, such as monitoring and payment overhead.

| Input | Default or range | Basis |
|---|---|---|
| Number of watches; baseline and remaining requests; data per request | None; entered by the reader | No measured Harbinger telemetry is available yet. |
| Energy intensity | 0.114 to 0.300 kWh/GB; default 0.194 | Derived by adding the Sustainable Web Design Model v4 components [157]. |
| Energy per request | Derived from data per request × energy intensity | No published universal per-request value was used. The reader may enter a measured override. |
| Grid carbon intensity | 435 gCO2/kWh (IEA, 2025); 494 gCO2e/kWh (Ember value used by SWDM v4) | IEA [158]; Sustainable Web Design Model [157]. |
| Additional energy and all money costs | None; entered by the reader | Prices vary by provider and workload. |
| Payment fees and Harbinger price | See the separate <a id="use-term-micropayment"></a>[micropayment](#term-micropayment) comparison | Enter the price of the chosen watch; the live Bitcoin watch example costs 0.22 <a id="use-term-usdc"></a>[USDC](#term-usdc) per use [152][155]. |

The energy range compares different boundaries within the Sustainable Web Design Model v4. It is not a statistical confidence interval. The model itself notes that its broad approach is likely to overestimate emissions, and reducing a small number of requests may not immediately reduce the electricity used by servers or networks that remain running [157]. The carbon range uses two published global estimates that cover slightly different emissions; replace it with local values when you know them [157][158].

The interactive Page provides a calculator for these inputs, including editable ranges.

Illustrative calculation, not a measurement: suppose 10 watches each use 1,440 polling requests (once a minute for one day), and a notification approach uses 3 requests per watch. That avoids 14,370 requests. Assuming 3 KB per request, estimated net energy saved is 0.00491454 to 0.0129 kWh, and estimated carbon saved is 2.1378 to 6.3889 grams of <a id="use-term-co2-and-co2e"></a>[CO2](#term-co2-and-co2e) or CO2e. This illustration treats additional energy and all costs as not yet entered; subtract additional energy and costs before drawing conclusions. If you enter a cost per request of C dollars, the API cost saved would be 14,370 × C.

For a fair comparison, enter only costs you actually pay. If an API price already includes the provider's electricity or bandwidth, leave those separate cost inputs at zero or blank to avoid counting them twice. Harbinger's price is paid by the subscriber, whereas infrastructure savings may go to the publisher; decide whose point of view you are calculating.

### Core glossary

A short reading list for newcomers, in a suggested order. The [full Terminology](#terminology) has every term, with Basics and Builder terms.

| Term | Plain meaning |
|---|---|
| [HTTP](#term-http) | HTTP is the set of rules browsers, apps and websites use to ask for and send information. |
| [HTTP status codes](#term-http-status-codes) | A three-digit number telling the client what happened, such as 200 for success, 402 for payment required and 403 for forbidden. |
| [Client and server](#term-client-and-server) | A client sends a request, and a server answers it. |
| [API](#term-api) | A set of rules that lets one program ask another for information or actions. |
| [AI agent](#term-ai-agent) | Software that can take steps toward a goal, often by using tools or talking to other services. |
| [Crypto wallet](#term-crypto-wallet) | Software or a device that manages the keys used to receive and send cryptocurrency. |
| [Private key](#term-private-key) | Secret information that allows its holder to sign messages and move cryptocurrency. Never share it. |
| [Signature](#term-signature) | Data created with a private key that shows who approved a message and that the message has not changed. |
| [Stablecoin](#term-stablecoin) | A cryptocurrency designed to keep a steady value, often by tracking a currency such as the US dollar. |
| [Micropayment](#term-micropayment) | A very small payment, often a few cents or less, such as paying for one API request. |
| [Settlement](#term-settlement) | When a payment is finalized and recorded for its recipient. |
| [Payment processor](#term-payment-processor) | A service that handles payment messages between a business and the banks or payment networks. A payment service provider (PSP) is a payment processor. |

### Protocol terms in plain language

| Term | Explanation |
|---|---|
| **HTTP 402** | The web response meaning Payment Required. The server uses it to tell a client how to pay before receiving a resource. |
| **HTTP 403** | The web response meaning Forbidden. x403 Harbinger uses it to tell a client that a notification grant is needed. |
| **Facilitator** | In x402, a facilitator is an optional service that verifies a buyer's payment payload and settles the payment on the blockchain for the seller. A seller can also verify and settle payments itself. |
| **Macaroon** | An access token protected by a chain of cryptographic checks. It can include restrictions such as an expiry time. |
| **Preimage** | The secret value a payer receives when a Lightning invoice is paid. Hashing it gives the invoice's payment hash. |
| **EIP-3009** | A token feature that lets a wallet authorize a transfer by signing a message. Another party can submit that authorization. |
| **EIP-712** | A standard for signing structured, typed messages, including information about the token and network involved. |
| **EIP-191** | A standard way to sign a personal message with an Ethereum wallet. x403 Harbinger uses it for grants. |
| **Nonce** | A value used only once, helping a server recognize and reject a repeated payment. |
| **Bearer credential** | A credential that can be used by whoever holds it, much like a ticket. Keep it private. |
| **Settlement** | Settlement is when a payment is finalized and recorded for its recipient. In x402 it can happen before or after the resource is delivered, depending on the payment flow. |
| **USDC and Base Sepolia** | USDC is a stablecoin designed to track the US dollar. Base Sepolia is a test network; test tokens there have no intended monetary value. |
| **<a id="use-term-regtest"></a>[Regtest](#term-regtest)** | A private Bitcoin network running locally for development, where you can create test coins. |
| **Webhook** | An HTTP message a service sends to your application when an event happens. |
| **Testnet** | A blockchain network for practicing and developing software without using the main network's funds. |

## Terminology

Look up any unfamiliar word here. **Basics** introduces the foundations for total newcomers; **Builder terms** goes into the details of protocols and implementation. Both lists are alphabetical. On the interactive Page, you can search and filter these terms.

[Basics](#basics) · [Builder terms](#builder-terms)

### Basics

- <a id="term-a2a-agent2agent"></a>**A2A (Agent2Agent)** — A2A is an open standard for communication and interoperability between independent AI agents, so agents built by different vendors can work together. [30] *In practice:* A shopping agent asks a merchant's agent for available products. Related: [Agent Card](#term-agent-card), [AI agent](#term-ai-agent), [MCP (Model Context Protocol)](#term-mcp-model-context-protocol). [First use: Where the gains come from](#use-term-a2a-agent2agent).
- <a id="term-address-crypto"></a>**Address (crypto)** — A public address tells others where to send cryptocurrency, much like an account number for receiving money. Sharing it does not give someone control of your funds. [133] *In practice:* You give a testnet faucet your public address to receive test USDC. Related: [Crypto wallet](#term-crypto-wallet), [Private key](#term-private-key), [Transaction](#term-transaction). [First use: 4. Layer 3: Discovery](#use-term-address-crypto).
- <a id="term-agent-card"></a>**Agent Card** — An Agent Card is a public profile describing what an A2A agent can do and how to contact it. Think of it as a digital business card. [30] Related: [A2A (Agent2Agent)](#term-a2a-agent2agent), [Discovery / x402 Bazaar](#term-discovery-x402-bazaar). [First use: 2. Layer 1: Agent communication and tool protocols](#use-term-agent-card).
- <a id="term-agentic-commerce"></a>**Agentic commerce** — Agentic commerce is buying and selling carried out with the help of AI agents acting for people or businesses. [4][28] *In practice:* An agent finds the web data you need, pays the seller and brings it back. Related: [AI agent](#term-ai-agent), [AI model](#term-ai-model), [Merchant of record](#term-merchant-of-record). [First use: Real-world advantages](#use-term-agentic-commerce).
- <a id="term-ai-agent"></a>**AI agent** — An AI agent is software that can take steps toward a goal, often by using tools or talking to other services. An AI model produces responses; an agent uses a model to help decide what to do next. [30][33] *In practice:* An agent checks a price, gets approval and completes a purchase. Related: [AI model](#term-ai-model), [Bot / crawler](#term-bot-crawler), [Tool call](#term-tool-call), [MCP (Model Context Protocol)](#term-mcp-model-context-protocol). [First use: Real-world advantages](#use-term-ai-agent).
- <a id="term-ai-model"></a>**AI model** — An AI model is a program trained on many examples to recognize patterns and produce answers, such as text or images. It is like an assistant that answers questions; an AI agent uses a model to help carry out a task step by step. [33] *In practice:* A model drafts a summary, while an agent gathers the documents and sends the result. Related: [AI agent](#term-ai-agent).
- <a id="term-api"></a>**API** — An API (application programming interface) is a set of rules that lets one program ask another for information or actions. It is like a menu that tells software what it can order. [148] *In practice:* An agent uses a weather API to get today's forecast. Related: [Endpoint](#term-endpoint), [Client and server](#term-client-and-server), [HTTP](#term-http). [First use: Where the gains come from](#use-term-api).
- <a id="term-bandwidth"></a>**Bandwidth** — Bandwidth describes how much data a network connection can carry. Hosting providers may also charge for the amount of data transferred. [161] Related: [Fees](#term-fees), [HTTP](#term-http). [First use: Where the gains come from](#use-term-bandwidth).
- <a id="term-blockchain"></a>**Blockchain** — A blockchain is a shared record kept by many computers. New records are added in groups, like numbered pages in a shared ledger, making earlier records very hard to change. [133] Related: [Cryptocurrency](#term-cryptocurrency), [Transaction](#term-transaction), [Smart contract](#term-smart-contract). [First use: Harbinger: pay to watch and notify](#use-term-blockchain).
- <a id="term-bot-crawler"></a>**Bot / crawler** — A bot is software that performs tasks automatically. A crawler is a bot that visits web pages to collect or index their content. [44] Related: [robots.txt](#term-robots-txt), [Pay Per Crawl](#term-pay-per-crawl), [Web Bot Auth](#term-web-bot-auth). [First use: 1. The layers of agentic commerce](#use-term-bot-crawler).
- <a id="term-carbon-intensity"></a>**Carbon intensity** — Carbon intensity is the amount of greenhouse gas emitted for each unit of electricity, usually measured in grams per kilowatt-hour. [157][158] Related: [Kilowatt-hour](#term-kilowatt-hour), [CO2 and CO2e](#term-co2-and-co2e). [First use: Estimating energy, carbon and cost savings](#use-term-carbon-intensity).
- <a id="term-card-network"></a>**Card network** — A card network connects the businesses and banks involved in paying by card. Visa and Mastercard are examples. [39][74] Related: [Payment processor](#term-payment-processor), [Tokenized card / network token](#term-tokenized-card-network-token). [First use: 8. Comparison](#use-term-card-network).
- <a id="term-client-and-server"></a>**Client and server** — A client is a program that sends a request, and a server is a program that answers it. In a restaurant, the diner orders and the kitchen provides the meal. [139] *In practice:* An AI agent (client) requests a report from a merchant's server. Related: [HTTP](#term-http), [Endpoint](#term-endpoint). [First use: 0. Summary](#use-term-client-and-server).
- <a id="term-co2-and-co2e"></a>**CO2 and CO2e** — CO2 is carbon dioxide. CO2e expresses different greenhouse gases as an equivalent amount of carbon dioxide, based on their warming effect. [157][158] Related: [Carbon intensity](#term-carbon-intensity). [First use: Estimating energy, carbon and cost savings](#use-term-co2-and-co2e).
- <a id="term-crypto-wallet"></a>**Crypto wallet** — A crypto wallet is software or a device that manages the keys used to receive and send cryptocurrency. The money itself is recorded on the blockchain. [146] Related: [Address (crypto)](#term-address-crypto), [Private key](#term-private-key), [Seed phrase](#term-seed-phrase), [Smart wallet](#term-smart-wallet). [First use: Micropayments](#use-term-crypto-wallet).
- <a id="term-cryptocurrency"></a>**Cryptocurrency** — Cryptocurrency is a form of digital money whose transfers are recorded in a shared record kept by many computers. Its market value can rise or fall. [133] Related: [Blockchain](#term-blockchain), [Stablecoin](#term-stablecoin), [Crypto wallet](#term-crypto-wallet). [First use: 5.2 x402 (Coinbase → x402 Foundation)](#use-term-cryptocurrency).
- <a id="term-discovery-x402-bazaar"></a>**Discovery / x402 Bazaar** — Discovery is how an agent finds services and learns how to use them. The x402 Bazaar is a directory of paid services that agents can search. [8][86] Related: [Agent Card](#term-agent-card), [llms.txt](#term-llms-txt), [MCP Registry](#term-mcp-registry). [First use: 1. Discovery](#use-term-discovery-x402-bazaar).
- <a id="term-endpoint"></a>**Endpoint** — An endpoint is a specific address where a service accepts requests, like one counter in a large office. [148] Related: [API](#term-api), [Client and server](#term-client-and-server). [First use: 0.1 Existing graders and wikis](#use-term-endpoint).
- <a id="term-facilitator"></a>**Facilitator** — In x402, a facilitator is an optional service that verifies a buyer's payment payload and settles the payment on the blockchain for the seller. A seller can also verify and settle payments itself. [91: x402 facilitator docs](https://docs.x402.org/core-concepts/facilitator) [4] Related: [x402](#term-x402), [Settlement](#term-settlement), [Gas](#term-gas). [First use: Micropayments](#use-term-facilitator).
- <a id="term-fees"></a>**Fees** — A fee is an amount charged for handling a payment or providing a service. It may be separate from the price of what you buy. [1][133] *In practice:* Sending a Lightning payment can include a small routing fee. Related: [Gas](#term-gas), [Settlement](#term-settlement). [First use: Micropayments](#use-term-fees).
- <a id="term-http"></a>**HTTP** — HTTP is the set of rules browsers, apps and websites use to ask for and send information. It is like a standard way to place an order and receive a reply. [139] Related: [HTTP 402](#term-http-402), [HTTP status codes](#term-http-status-codes), [Client and server](#term-client-and-server). [First use: 0. Summary](#use-term-http).
- <a id="term-http-402"></a>**HTTP 402** — HTTP 402 means "Payment Required". A seller's server can return this response to explain how the buyer should pay. [1][4][139] Related: [HTTP 403](#term-http-403), [HTTP status codes](#term-http-status-codes), [x402](#term-x402), [L402](#term-l402), [MPP (Machine Payments Protocol)](#term-mpp-machine-payments-protocol). [First use: 0. Summary](#use-term-http-402).
- <a id="term-http-403"></a>**HTTP 403** — HTTP 403 means access is forbidden. x403 Harbinger uses this response to tell a client that it needs a grant. [20][139] Related: [HTTP 402](#term-http-402), [x403 Harbinger](#term-x403-harbinger), [Grant (hp2 / hp2.1)](#term-grant-hp2-hp2-1). [First use: 10. Crawl gate](#use-term-http-403).
- <a id="term-http-status-codes"></a>**HTTP status codes** — An HTTP status code is a three-digit number telling the client what happened with its request. For example, 200 means success, 402 means payment required and 403 means forbidden. [139] Related: [HTTP](#term-http), [HTTP 402](#term-http-402), [HTTP 403](#term-http-403). [First use: 5.1 L402 (Lightning Labs, formerly LSAT)](#use-term-http-status-codes).
- <a id="term-kilowatt-hour"></a>**Kilowatt-hour** — A kilowatt-hour (kWh) is an amount of energy: using one kilowatt of power for one hour, like the units on an electricity bill. [157] Related: [Carbon intensity](#term-carbon-intensity). [First use: Estimating energy, carbon and cost savings](#use-term-kilowatt-hour).
- <a id="term-merchant-of-record"></a>**Merchant of record** — The merchant of record is the business the customer understands they are buying from. It is responsible for the sale and for helping with issues such as refunds and disputes. [141] Related: [ACP (Agentic Commerce Protocol)](#term-acp-agentic-commerce-protocol), [Chargeback](#term-chargeback), [Payment processor](#term-payment-processor). [First use: 2. Layer 1: Agent communication and tool protocols](#use-term-merchant-of-record).
- <a id="term-micropayment"></a>**Micropayment** — A micropayment is a very small payment, often a few cents or less, such as paying for one API request. [4] Related: [x402](#term-x402), [Fees](#term-fees), [USDC](#term-usdc). [First use: Estimating energy, carbon and cost savings](#use-term-micropayment).
- <a id="term-open-source"></a>**Open source** — Open-source software comes with a license that lets people use, study, change and share its code under the license's terms. [147] Related: [Protocol](#term-protocol), [Specification / standard](#term-specification-standard). [First use: 0.1 Existing graders and wikis](#use-term-open-source).
- <a id="term-payment-processor"></a>**Payment processor** — A payment processor is a service that handles payment messages between a business and the banks or payment networks. Stripe is one example. [15] Related: [Card network](#term-card-network), [Facilitator](#term-facilitator), [Merchant of record](#term-merchant-of-record). [First use: 2. Layer 1: Agent communication and tool protocols](#use-term-payment-processor).
- <a id="term-protocol"></a>**Protocol** — A protocol is a shared set of rules that lets different programs communicate. It is like agreeing on a common language and order for placing a request. [139] Related: [API](#term-api), [Specification / standard](#term-specification-standard). [First use: Real-world advantages](#use-term-protocol).
- <a id="term-settlement"></a>**Settlement** — Settlement is when a payment is finalized and recorded for its recipient. In x402 it can happen before or after the resource is delivered, depending on the payment flow. [4] Related: [Facilitator](#term-facilitator), [Transaction](#term-transaction), [Finality](#term-finality). [First use: Micropayments](#use-term-settlement).
- <a id="term-specification-standard"></a>**Specification / standard** — A specification, or spec, describes how a technology works. A standard is a specification that a group or organization has agreed to adopt, helping different products work together. [92] Related: [Protocol](#term-protocol), [Internet-Draft / RFC](#term-internet-draft-rfc). [First use: 0. Summary](#use-term-specification-standard).
- <a id="term-stablecoin"></a>**Stablecoin** — A stablecoin is a cryptocurrency designed to keep a steady value, often by tracking a currency such as the US dollar. [133] Related: [USDC](#term-usdc), [Cryptocurrency](#term-cryptocurrency). [First use: 0. Summary](#use-term-stablecoin).
- <a id="term-telemetry"></a>**Telemetry** — Telemetry is operational data collected automatically from a running system, such as counts of requests or measurements of resource use. Related: [Conformance test](#term-conformance-test). [First use: Estimating energy, carbon and cost savings](#use-term-telemetry).
- <a id="term-testnet-mainnet"></a>**Testnet / mainnet** — A testnet is a practice blockchain where developers can try payments with test tokens. A mainnet is the live blockchain where transactions use real value. [120][121] *In practice:* Use Base Sepolia to practice; Base mainnet is for real payments. Related: [Base](#term-base), [Faucet](#term-faucet), [Regtest](#term-regtest). [First use: Harbinger feature examples](#use-term-testnet-mainnet).
- <a id="term-transaction"></a>**Transaction** — A transaction is a recorded action, such as moving money from one person to another. On a blockchain, each transaction has a reference code that lets you look it up. [133] Related: [Blockchain](#term-blockchain), [Settlement](#term-settlement), [Gas](#term-gas). [First use: 4. Layer 3: Discovery](#use-term-transaction).
- <a id="term-usdc"></a>**USDC** — USDC is a digital currency issued by Circle and designed to stay equal in value to the US dollar. [135] *In practice:* An agent pays a few cents of USDC for access to one API response. Related: [Stablecoin](#term-stablecoin), [Base](#term-base), [Solana](#term-solana). [First use: Estimating energy, carbon and cost savings](#use-term-usdc).
- <a id="term-webhook"></a>**Webhook** — A webhook is an automatic message one service sends to another service's web address when something happens. It is like getting a delivery notification instead of repeatedly checking the tracking page. [144] Related: [SSE (Server-Sent Events)](#term-sse-server-sent-events), [x403 Harbinger](#term-x403-harbinger), [Polling](#term-polling). [First use: Harbinger: pay to watch and notify](#use-term-webhook).

### Builder terms

- <a id="term-acp-agentic-commerce-protocol"></a>**ACP (Agentic Commerce Protocol)** — ACP lets AI apps and merchants carry out checkout together. The merchant remains the merchant of record. [28] Related: [Merchant of record](#term-merchant-of-record), [UCP (Universal Commerce Protocol)](#term-ucp-universal-commerce-protocol), [Shared Payment Token](#term-shared-payment-token). [First use: 0.1 Existing graders and wikis](#use-term-acp-agentic-commerce-protocol).
- <a id="term-ai-txt"></a>**ai.txt** — ai.txt is a name used for files that express preferences about AI use of website content. Spawning's file and a separate IETF draft are different formats. [107][51] Related: [robots.txt](#term-robots-txt), [AIPREF / AI usage preferences](#term-aipref-ai-usage-preferences). [First use: 6. Layer 5: Crawlers and content access](#use-term-ai-txt).
- <a id="term-aipref-ai-usage-preferences"></a>**AIPREF / AI usage preferences** — AIPREF is the IETF group working on a shared way for publishers to state how they prefer their content to be used by AI. [50] Related: [robots.txt](#term-robots-txt), [RSL (Really Simple Licensing)](#term-rsl-really-simple-licensing), [TDMRep](#term-tdmrep). [First use: 6. Layer 5: Crawlers and content access](#use-term-aipref-ai-usage-preferences).
- <a id="term-anp-agent-network-protocol"></a>**ANP (Agent Network Protocol)** — ANP is an open-source set of specifications for decentralized identity and communication between agents. [35] Related: [A2A (Agent2Agent)](#term-a2a-agent2agent), [DID (decentralized identifier)](#term-did-decentralized-identifier). [First use: 2. Layer 1: Agent communication and tool protocols](#use-term-anp-agent-network-protocol).
- <a id="term-ap2-agent-payments-protocol"></a>**AP2 (Agent Payments Protocol)** — AP2 records what a user has authorized an agent to buy and pay for, using signed mandates. Another payment method then moves the money. [26][56] Related: [Mandate](#term-mandate), [Verifiable credential](#term-verifiable-credential), [A2A (Agent2Agent)](#term-a2a-agent2agent). [First use: 0. Summary](#use-term-ap2-agent-payments-protocol).
- <a id="term-aperture"></a>**Aperture** — Aperture is Lightning Labs' server software that sits in front of a web service and charges for access using L402 or MPP. [3] Related: [L402](#term-l402), [MPP (Machine Payments Protocol)](#term-mpp-machine-payments-protocol). [First use: 5.1 L402 (Lightning Labs, formerly LSAT)](#use-term-aperture).
- <a id="term-atomic-units"></a>**Atomic units** — Atomic units are the smallest whole units of a token. USDC has six decimal places, so one USDC equals 1,000,000 atomic units. [152] Related: [USDC](#term-usdc), [Transaction](#term-transaction). [First use: 4. Payment and hp2.1 grant signing](#use-term-atomic-units).
- <a id="term-base"></a>**Base** — Base is a blockchain that works with Ethereum software. Its public test network is Base Sepolia. [145] Related: [Blockchain](#term-blockchain), [Solana](#term-solana), [EVM (Ethereum Virtual Machine)](#term-evm-ethereum-virtual-machine), [Testnet / mainnet](#term-testnet-mainnet). [First use: Harbinger feature examples](#use-term-base).
- <a id="term-bearer-credential"></a>**Bearer credential** — A bearer credential can be used by whoever possesses it, like a concert ticket that does not check the holder's name. Keep it private. [1] Related: [Macaroon](#term-macaroon), [Grant (hp2 / hp2.1)](#term-grant-hp2-hp2-1). [First use: 5.1 L402 (Lightning Labs, formerly LSAT)](#use-term-bearer-credential).
- <a id="term-caip-2"></a>**CAIP-2** — CAIP-2 is a common format for naming blockchain networks. For example, eip155:84532 identifies Base Sepolia. [4][13] Related: [Base](#term-base), [Testnet / mainnet](#term-testnet-mainnet). [First use: 5.2 x402 (Coinbase → x402 Foundation)](#use-term-caip-2).
- <a id="term-caveat"></a>**Caveat** — In L402, a caveat is a restriction added to a macaroon, such as an expiry time or a usage limit. Adding restrictions lets a holder pass on more limited access. [1][2] Related: [Macaroon](#term-macaroon), [L402](#term-l402). [First use: 5.1 L402 (Lightning Labs, formerly LSAT)](#use-term-caveat).
- <a id="term-cdp-coinbase-developer-platform"></a>**CDP (Coinbase Developer Platform)** — CDP is Coinbase's set of developer services, including an x402 facilitator, managed wallets and testnet faucets. [10][10b][130] Related: [Facilitator](#term-facilitator), [Faucet](#term-faucet). [First use: 4. Layer 3: Discovery](#use-term-cdp-coinbase-developer-platform).
- <a id="term-chargeback"></a>**Chargeback** — A chargeback reverses a card payment after the cardholder disputes it through their card issuer. Settled x402 exact and upto payments do not have card-style chargebacks. [143][10] Related: [Merchant of record](#term-merchant-of-record), [Refund](#term-refund), [Escrow / auth-capture](#term-escrow-auth-capture). [First use: Micropayments](#use-term-chargeback).
- <a id="term-cli-command-line-interface"></a>**CLI (command-line interface)** — A command-line interface lets you run a program by typing commands into a terminal window. [128] Related: [SDK](#term-sdk), [API](#term-api). [First use: 0.1 Existing graders and wikis](#use-term-cli-command-line-interface).
- <a id="term-cloudflare-monetization-gateway"></a>**Cloudflare Monetization Gateway** — Cloudflare's Monetization Gateway adds x402 payment requirements to web services through Cloudflare's network. It is separate from Pay Per Crawl. [103] Related: [x402](#term-x402), [Pay Per Crawl](#term-pay-per-crawl). [First use: 5.10 Cloudflare Monetization Gateway](#use-term-cloudflare-monetization-gateway).
- <a id="term-conformance-test"></a>**Conformance test** — A conformance test checks whether software follows the rules written in a protocol's specification. [58][65] Related: [Specification / standard](#term-specification-standard), [Sandbox](#term-sandbox). [First use: 0. Summary](#use-term-conformance-test).
- <a id="term-crawl-gate"></a>**Crawl gate** — Harbinger's crawl gate controls requests that carry the crawl header on selected catalog paths. [152][156] Related: [Bot / crawler](#term-bot-crawler), [x403 Harbinger](#term-x403-harbinger).
- <a id="term-did-decentralized-identifier"></a>**DID (decentralized identifier)** — A DID identifies a person, organization or thing without requiring a central identity registry. Its controller can prove control using cryptographic methods. [136] Related: [Verifiable credential](#term-verifiable-credential), [KYA (Know Your Agent)](#term-kya-know-your-agent). [First use: 3. Layer 2: Identity and trust](#use-term-did-decentralized-identifier).
- <a id="term-dif-decentralized-identity-foundation"></a>**DIF (Decentralized Identity Foundation)** — The Decentralized Identity Foundation is an organization for decentralized identity work; KYA-OS is maintained within it. [75][76] Related: [KYA (Know Your Agent)](#term-kya-know-your-agent), [DID (decentralized identifier)](#term-did-decentralized-identifier). [First use: 3. Layer 2: Identity and trust](#use-term-dif-decentralized-identity-foundation).
- <a id="term-dns"></a>**DNS** — DNS, the Domain Name System, translates website names into the network addresses computers use. It is like a phone book for the internet. [41] Related: [Endpoint](#term-endpoint). [First use: 4. Layer 3: Discovery](#use-term-dns).
- <a id="term-eip-191"></a>**EIP-191** — EIP-191 defines formats for signing messages with Ethereum accounts. x403 Harbinger uses Ethereum's personal-message signing for its grants. [150][115] Related: [Signature](#term-signature), [EIP-712](#term-eip-712), [x403 Harbinger](#term-x403-harbinger). [First use: 4. Payment and hp2.1 grant signing](#use-term-eip-191).
- <a id="term-eip-3009"></a>**EIP-3009** — EIP-3009 lets a token holder sign permission for a one-time transfer. Someone else can submit that signed permission to the blockchain. [123] Related: [EIP-712](#term-eip-712), [USDC](#term-usdc), [Permit2](#term-permit2), [Nonce](#term-nonce). [First use: 5.2 x402 (Coinbase → x402 Foundation)](#use-term-eip-3009).
- <a id="term-eip-712"></a>**EIP-712** — EIP-712 is a standard for signing structured information, such as an amount, recipient and token contract. It also ties the signature to a specific signing context. [122] Related: [EIP-3009](#term-eip-3009), [Signature](#term-signature). [First use: 5.2 x402 (Coinbase → x402 Foundation)](#use-term-eip-712).
- <a id="term-eoa-externally-owned-account"></a>**EOA (externally owned account)** — An EOA is an Ethereum account controlled directly by a private key, rather than by rules programmed into a smart contract. [133] Related: [Private key](#term-private-key), [Smart wallet](#term-smart-wallet). [First use: 5.8 x403 Harbinger (operator-owned)](#use-term-eoa-externally-owned-account).
- <a id="term-erc-7710"></a>**ERC-7710** — ERC-7710 is the smart-account transfer method in x402's exact scheme on EVM, for smart accounts with delegation support. It supports one-time and multi-use payments. [11] Related: [EIP-3009](#term-eip-3009), [Smart wallet](#term-smart-wallet), [x402](#term-x402). [First use: 5.2 x402 (Coinbase → x402 Foundation)](#use-term-erc-7710).
- <a id="term-escrow-auth-capture"></a>**Escrow / auth-capture** — Escrow holds funds until agreed conditions are met. The x402 auth-capture scheme supports holding a payment and later collecting, canceling or refunding it. [89] Related: [Settlement](#term-settlement), [Refund](#term-refund). [First use: 5.2 x402 (Coinbase → x402 Foundation)](#use-term-escrow-auth-capture).
- <a id="term-evm-ethereum-virtual-machine"></a>**EVM (Ethereum Virtual Machine)** — The EVM is the environment that runs smart contracts on Ethereum. EVM-compatible networks, such as Base, use the same kind of accounts and software. [133] Related: [Base](#term-base), [Smart contract](#term-smart-contract). [First use: 5.2 x402 (Coinbase → x402 Foundation)](#use-term-evm-ethereum-virtual-machine).
- <a id="term-faucet"></a>**Faucet** — A faucet gives out free test tokens for a test network. It needs only your public address, never your private key. [120][133] Related: [Testnet / mainnet](#term-testnet-mainnet), [Address (crypto)](#term-address-crypto). [First use: Wallet and signing setup guide](#use-term-faucet).
- <a id="term-fido-alliance"></a>**FIDO Alliance** — The FIDO Alliance is an industry organization that develops open standards. Google contributed AP2 to it, and further standardization is continuing in its working groups. [55][26] Related: [AP2 (Agent Payments Protocol)](#term-ap2-agent-payments-protocol), [Specification / standard](#term-specification-standard). [First use: 0. Summary](#use-term-fido-alliance).
- <a id="term-finality"></a>**Finality** — Finality means a transaction has become final and is no longer expected to be reversed. [133] Related: [Settlement](#term-settlement), [Transaction](#term-transaction). [First use: 5.1 L402 (Lightning Labs, formerly LSAT)](#use-term-finality).
- <a id="term-freemium"></a>**Freemium** — Freemium is a service model that offers a limited free tier alongside paid features. Related: [x403 Harbinger](#term-x403-harbinger), [Micropayment](#term-micropayment).
- <a id="term-gas"></a>**Gas** — Gas is the fee paid to process transactions and run smart contracts on Ethereum and similar networks. In some x402 payments, the facilitator pays this fee. [133][11] Related: [Fees](#term-fees), [Facilitator](#term-facilitator), [EVM (Ethereum Virtual Machine)](#term-evm-ethereum-virtual-machine). [First use: Micropayments](#use-term-gas).
- <a id="term-grant-hp2-hp2-1"></a>**Grant (hp2 / hp2.1)** — An x403 Harbinger grant proves that a subscriber prepaid and authorizes access to a notification watch. hp2.1 includes the watch id in the signed message; legacy hp2 does not. [115] Related: [x403 Harbinger](#term-x403-harbinger), [Signature](#term-signature), [Bearer credential](#term-bearer-credential). [First use: 4. Payment and hp2.1 grant signing](#use-term-grant-hp2-hp2-1).
- <a id="term-h402"></a>**h402** — h402 is BitGPT's payment project, described by its creators as building on x402 with small differences. [17] Related: [x402](#term-x402). [First use: 5.4 h402 (BitGPT)](#use-term-h402).
- <a id="term-hash"></a>**Hash** — A hash is a fixed-size digital fingerprint calculated from data. L402 uses the SHA-256 hash of a secret value to check proof of payment. [1] Related: [Preimage](#term-preimage), [HMAC](#term-hmac). [First use: 5.1 L402 (Lightning Labs, formerly LSAT)](#use-term-hash).
- <a id="term-hmac"></a>**HMAC** — An HMAC is a code made from a message and a shared secret key. It lets the receiver check that the message is authentic and unchanged. [1][115] Related: [Hash](#term-hash), [Webhook](#term-webhook), [Macaroon](#term-macaroon). [First use: 7. Delivery by webhook and HMAC verification](#use-term-hmac).
- <a id="term-hot-wallet-hardware-wallet"></a>**Hot wallet / hardware wallet** — A hot wallet keeps signing keys on a connected device or server, while a hardware wallet keeps them on a separate physical device. Use only a small balance in a hot wallet given to an agent. [146] Related: [Crypto wallet](#term-crypto-wallet), [Private key](#term-private-key), [Spending limit](#term-spending-limit). [First use: Wallet and signing setup guide](#use-term-hot-wallet-hardware-wallet).
- <a id="term-http-headers"></a>**HTTP headers** — HTTP headers carry extra information with a web request or response, such as how to pay or proof that payment was made. [139] Related: [HTTP](#term-http), [HTTP 402](#term-http-402). [First use: 4. Layer 3: Discovery](#use-term-http-headers).
- <a id="term-idempotency"></a>**Idempotency** — An operation is idempotent if repeating it has the same intended effect as doing it once. This helps when a connection fails and a client retries. [139][16] *In practice:* Retrying a payment request with the same idempotency key should not charge the buyer twice. Related: [Nonce](#term-nonce), [Replay attack](#term-replay-attack). [First use: 5.3 MPP: Machine Payments Protocol (Tempo + Stripe)](#use-term-idempotency).
- <a id="term-internet-draft-rfc"></a>**Internet-Draft / RFC** — An Internet-Draft is a working document in the Internet standards process. An RFC is a published document from that process; the IETF is the Internet Engineering Task Force. [92] Related: [Specification / standard](#term-specification-standard). [First use: 0. Summary](#use-term-internet-draft-rfc).
- <a id="term-json-json-rpc"></a>**JSON / JSON-RPC** — JSON is a text format for storing and exchanging structured data. JSON-RPC uses JSON to ask another program to perform an action. [149][33] Related: [MCP (Model Context Protocol)](#term-mcp-model-context-protocol), [API](#term-api). [First use: 2. Layer 1: Agent communication and tool protocols](#use-term-json-json-rpc).
- <a id="term-json-canonicalization-base64"></a>**JSON canonicalization / Base64** — Canonicalization rewrites data into one consistent form so that the same information can be checked reliably; JCS (RFC 8785) does this for JSON. Base64 and Base64URL encode data as text characters; they are not encryption. [16] Related: [JSON / JSON-RPC](#term-json-json-rpc), [Signature](#term-signature). [First use: 5.2 x402 (Coinbase → x402 Foundation)](#use-term-json-canonicalization-base64).
- <a id="term-jwt-sd-jwt"></a>**JWT / SD-JWT** — A JWT (JSON Web Token) packages information into a compact token that can be signed. An SD-JWT lets its holder reveal only selected parts of that information. [26][78] Related: [Verifiable credential](#term-verifiable-credential), [Signature](#term-signature). [First use: 3. Layer 2: Identity and trust](#use-term-jwt-sd-jwt).
- <a id="term-kya-know-your-agent"></a>**KYA (Know Your Agent)** — KYA means identifying an AI agent and checking who it acts for or what authority it has. KYA-OS is one standard for this, maintained within the Decentralized Identity Foundation. [76][77][78] Related: [Verifiable credential](#term-verifiable-credential), [DID (decentralized identifier)](#term-did-decentralized-identifier), [Web Bot Auth](#term-web-bot-auth). [First use: 3. Layer 2: Identity and trust](#use-term-kya-know-your-agent).
- <a id="term-kyc-kyt-aml"></a>**KYC / KYT / AML** — KYC (know your customer) checks a customer's identity. KYT (know your transaction) monitors transactions, and both support efforts against money laundering (AML). OFAC is the US Office of Foreign Assets Control, which administers and enforces economic sanctions. [10b] Related: [Payment processor](#term-payment-processor). [First use: 7. Layer 6: Compliance, disputes and refunds](#use-term-kyc-kyt-aml).
- <a id="term-l402"></a>**L402** — L402 is Lightning Labs' protocol for charging for web resources. The buyer pays a Lightning invoice and receives a secret that, together with a token, proves access. [1] Related: [Lightning](#term-lightning), [Macaroon](#term-macaroon), [Preimage](#term-preimage). [First use: 0. Summary](#use-term-l402).
- <a id="term-lightning"></a>**Lightning** — The Lightning Network moves Bitcoin through payment channels between participants, allowing fast payments. [1][151] *In practice:* An agent pays a Lightning invoice from its Lightning wallet. Related: [L402](#term-l402), [Regtest](#term-regtest). [First use: 0. Summary](#use-term-lightning).
- <a id="term-lightning-invoice-bolt-11"></a>**Lightning invoice (BOLT 11)** — A Lightning invoice tells a buyer how to pay a Lightning payment. BOLT 11 is a common invoice format used by L402. [1] Related: [Lightning](#term-lightning), [L402](#term-l402), [Preimage](#term-preimage). [First use: 0. Summary](#use-term-lightning-invoice-bolt-11).
- <a id="term-llms-txt"></a>**llms.txt** — llms.txt is a proposed Markdown file that gives AI tools a concise guide to a website. llms-full.txt is a separate convention for publishing a site's full content together. [43][80] Related: [Discovery / x402 Bazaar](#term-discovery-x402-bazaar), [robots.txt](#term-robots-txt). [First use: 4. Layer 3: Discovery](#use-term-llms-txt).
- <a id="term-macaroon"></a>**Macaroon** — A macaroon is an access token that can carry restrictions. In L402, the server issues one and the client combines it with proof of payment. [1] Related: [L402](#term-l402), [Caveat](#term-caveat), [Preimage](#term-preimage). [First use: 0. Summary](#use-term-macaroon).
- <a id="term-mandate"></a>**Mandate** — In AP2, a mandate is a signed record of permission for a purchase or payment. It provides evidence of what was approved. [26] Related: [AP2 (Agent Payments Protocol)](#term-ap2-agent-payments-protocol), [Verifiable credential](#term-verifiable-credential), [Spending limit](#term-spending-limit). [First use: 0. Summary](#use-term-mandate).
- <a id="term-mastercard-agent-pay"></a>**Mastercard Agent Pay** — Mastercard Agent Pay lets AI agents pay using tokens that represent a payment card, called agentic tokens. Agent Pay for Machines is aimed at frequent, small payments between machines. [39][102] Related: [Tokenized card / network token](#term-tokenized-card-network-token), [Visa Intelligent Commerce](#term-visa-intelligent-commerce). [First use: 0.1 Existing graders and wikis](#use-term-mastercard-agent-pay).
- <a id="term-mcp-model-context-protocol"></a>**MCP (Model Context Protocol)** — MCP is an open protocol that connects AI applications to tools and information. [33] Related: [MCP server](#term-mcp-server), [Tool call](#term-tool-call). [First use: Where the gains come from](#use-term-mcp-model-context-protocol).
- <a id="term-mcp-registry"></a>**MCP Registry** — The MCP Registry is a public collection of information about MCP servers, mainly used by other directories and marketplaces. [41] Related: [MCP server](#term-mcp-server), [Discovery / x402 Bazaar](#term-discovery-x402-bazaar). [First use: 2. Layer 1: Agent communication and tool protocols](#use-term-mcp-registry).
- <a id="term-mcp-server"></a>**MCP server** — An MCP server is a program that makes tools, information or reusable prompts available to an AI application through MCP. [33] *In practice:* A merchant's MCP server offers a tool that returns a product catalog. Related: [MCP (Model Context Protocol)](#term-mcp-model-context-protocol), [Tool call](#term-tool-call). [First use: 4. Layer 3: Discovery](#use-term-mcp-server).
- <a id="term-monitor-harbinger"></a>**Monitor (Harbinger)** — In Harbinger, a monitor is one running observation of a watch, from the moment it opens until it fires or ends without a match. [152] Related: [Watch (Harbinger)](#term-watch-harbinger), [Webhook](#term-webhook). [First use: Harbinger: pay to watch and notify](#use-term-monitor-harbinger).
- <a id="term-mpp-machine-payments-protocol"></a>**MPP (Machine Payments Protocol)** — MPP is a protocol co-authored by Tempo and Stripe for requesting payment over HTTP. It can carry several payment methods, including stablecoins, cards and Lightning. [14][16] Related: [HTTP 402](#term-http-402), [x402](#term-x402), [L402](#term-l402). [First use: 0. Summary](#use-term-mpp-machine-payments-protocol).
- <a id="term-nonce"></a>**Nonce** — A nonce is a value used once to distinguish one authorization or request from others. Recording used nonces helps prevent repeated payments. [11] Related: [Replay attack](#term-replay-attack), [Idempotency](#term-idempotency). [First use: 2. Layer 1: Agent communication and tool protocols](#use-term-nonce).
- <a id="term-offramp"></a>**Offramp** — An offramp converts cryptocurrency or stablecoins into conventional money or a conventional payment balance. [15] Related: [Stablecoin](#term-stablecoin), [Payment processor](#term-payment-processor). [First use: 5.3 MPP: Machine Payments Protocol (Tempo + Stripe)](#use-term-offramp).
- <a id="term-ousd-pathusd"></a>**OUSD / pathUSD** — OUSD is a stablecoin used in Stripe's MPP payments on Tempo. Tempo's test faucet provides test OUSD and pathUSD. [15][128] Related: [Faucet](#term-faucet), [MPP (Machine Payments Protocol)](#term-mpp-machine-payments-protocol), [USDC](#term-usdc). [First use: 5.2 x402 (Coinbase → x402 Foundation)](#use-term-ousd-pathusd).
- <a id="term-pay-per-crawl"></a>**Pay Per Crawl** — Pay Per Crawl is Cloudflare's service for charging crawler operators when they access a publisher's content. [18] Related: [Bot / crawler](#term-bot-crawler), [Merchant of record](#term-merchant-of-record), [Web Bot Auth](#term-web-bot-auth). [First use: 0. Summary](#use-term-pay-per-crawl).
- <a id="term-permit2"></a>**Permit2** — Permit2 is a token-approval system that x402 can use for tokens that do not support EIP-3009. The buyer first approves Permit2 to spend the token. [11] Related: [EIP-3009](#term-eip-3009), [Gas](#term-gas). [First use: 5.2 x402 (Coinbase → x402 Foundation)](#use-term-permit2).
- <a id="term-polling"></a>**Polling** — Polling means repeatedly asking a service whether new information is available. [144] Related: [Webhook](#term-webhook), [SSE (Server-Sent Events)](#term-sse-server-sent-events). [First use: Where the gains come from](#use-term-polling).
- <a id="term-preimage"></a>**Preimage** — In L402, the preimage is the secret value a buyer receives after paying a Lightning invoice. The server hashes it to check that the invoice was paid. [1] Related: [L402](#term-l402), [Hash](#term-hash), [Macaroon](#term-macaroon). [First use: 5.1 L402 (Lightning Labs, formerly LSAT)](#use-term-preimage).
- <a id="term-private-key"></a>**Private key** — A private key is secret information that allows its holder to sign messages and move cryptocurrency. Never share it; use a public address when someone needs to send you funds. [133] Related: [Address (crypto)](#term-address-crypto), [Seed phrase](#term-seed-phrase), [Signature](#term-signature). [First use: 4. Payment and hp2.1 grant signing](#use-term-private-key).
- <a id="term-pull-request-pr"></a>**Pull request (PR)** — A pull request is a proposed change to a project's code or documents that others can review before merging it. [131] Related: [Open source](#term-open-source). [First use: 5.8 x403 Harbinger (operator-owned)](#use-term-pull-request-pr).
- <a id="term-quota"></a>**Quota** — A quota is the number of uses allowed by a payment or plan. In Harbinger, a fired notification consumes one use. [152] Related: [Watch (Harbinger)](#term-watch-harbinger), [Grant (hp2 / hp2.1)](#term-grant-hp2-hp2-1). [First use: 4. Payment and hp2.1 grant signing](#use-term-quota).
- <a id="term-refund"></a>**Refund** — A refund returns money to the buyer after a payment. For some blockchain payments, the seller must send a separate transaction to refund the buyer. [10] Related: [Chargeback](#term-chargeback), [Escrow / auth-capture](#term-escrow-auth-capture). [First use: 5.1 L402 (Lightning Labs, formerly LSAT)](#use-term-refund).
- <a id="term-regtest"></a>**Regtest** — Regtest is a private Bitcoin network that developers run locally. Polar is an app for creating and managing local Lightning networks on regtest. [126][127] Related: [Testnet / mainnet](#term-testnet-mainnet), [Lightning](#term-lightning). [First use: Protocol terms in plain language](#use-term-regtest).
- <a id="term-replay-attack"></a>**Replay attack** — A replay attack happens when someone reuses a previously valid message or payment proof without permission. Nonces and time limits help prevent it. [1][32] Related: [Nonce](#term-nonce), [Idempotency](#term-idempotency), [Signature malleability](#term-signature-malleability). [First use: 9. Replay protection](#use-term-replay-attack).
- <a id="term-robots-txt"></a>**robots.txt** — robots.txt is a public file where a website asks crawlers to follow rules about which pages to visit. It is a request, not a technical lock. [44] Related: [Bot / crawler](#term-bot-crawler), [llms.txt](#term-llms-txt). [First use: 6. Layer 5: Crawlers and content access](#use-term-robots-txt).
- <a id="term-rsl-really-simple-licensing"></a>**RSL (Really Simple Licensing)** — RSL is a specification for publishing licenses and payment terms for using online content. [52] Related: [robots.txt](#term-robots-txt), [AIPREF / AI usage preferences](#term-aipref-ai-usage-preferences). [First use: 6. Layer 5: Crawlers and content access](#use-term-rsl-really-simple-licensing).
- <a id="term-sandbox"></a>**Sandbox** — A sandbox is a safe practice environment where developers can test software without affecting real customers or spending real money. [25][126] Related: [Testnet / mainnet](#term-testnet-mainnet), [Conformance test](#term-conformance-test). [First use: 0. Summary](#use-term-sandbox).
- <a id="term-sdk"></a>**SDK** — An SDK (software development kit) is a collection of ready-made code and tools that helps developers use a protocol or service. [116] Related: [API](#term-api), [Protocol](#term-protocol). [First use: 2. Layer 1: Agent communication and tool protocols](#use-term-sdk).
- <a id="term-seed-phrase"></a>**Seed phrase** — A seed phrase, also called a recovery phrase, is a list of words that can restore a wallet. Anyone who has it can control the wallet, so never share it. [133] Related: [Private key](#term-private-key), [Crypto wallet](#term-crypto-wallet). [First use: Wallet and signing setup guide](#use-term-seed-phrase).
- <a id="term-shared-payment-token"></a>**Shared Payment Token** — A Shared Payment Token is Stripe's way of giving a seller a limited payment credential without handing over the buyer's full payment details. [15][28] Related: [ACP (Agentic Commerce Protocol)](#term-acp-agentic-commerce-protocol), [Tokenized card / network token](#term-tokenized-card-network-token). [First use: 2. Layer 1: Agent communication and tool protocols](#use-term-shared-payment-token).
- <a id="term-signature"></a>**Signature** — A digital signature is data created with a private key that shows who approved a message and that the message has not changed. [122] Related: [Private key](#term-private-key), [EIP-712](#term-eip-712), [Signature malleability](#term-signature-malleability). [First use: 0. Summary](#use-term-signature).
- <a id="term-signature-malleability"></a>**Signature malleability** — Signature malleability means a valid signature can sometimes be changed into a different-looking signature that is still valid. Systems that track signatures should account for this when detecting repeated use. [140] Related: [Signature](#term-signature), [Replay attack](#term-replay-attack). [First use: 9. Replay protection](#use-term-signature-malleability).
- <a id="term-smart-contract"></a>**Smart contract** — A smart contract is a program stored and run on a blockchain. For example, the USDC contract records balances and transfers tokens. [133] Related: [Blockchain](#term-blockchain), [EVM (Ethereum Virtual Machine)](#term-evm-ethereum-virtual-machine), [Smart wallet](#term-smart-wallet).
- <a id="term-smart-wallet"></a>**Smart wallet** — A smart wallet is a wallet whose rules are controlled by a smart contract. Depending on its design, it can support extra security features or recovery options. [134] Related: [EOA (externally owned account)](#term-eoa-externally-owned-account), [Crypto wallet](#term-crypto-wallet), [Spending limit](#term-spending-limit). [First use: 4. Payment and hp2.1 grant signing](#use-term-smart-wallet).
- <a id="term-solana"></a>**Solana** — Solana is one of the blockchain networks supported by x402. Developers must choose the matching network and token when paying. [13] Related: [Blockchain](#term-blockchain), [Base](#term-base), [x402](#term-x402). [First use: 4. Layer 3: Discovery](#use-term-solana).
- <a id="term-spending-limit"></a>**Spending limit** — A spending limit caps how much an agent can pay, for example per payment or per day. Source: [Keep your keys safe, in the wallet and signing setup guide](#key-safety). *In practice:* An agent may spend at most 0.10 USDC per request. Related: [Crypto wallet](#term-crypto-wallet), [Mandate](#term-mandate). [First use: Wallet and signing setup guide](#use-term-spending-limit).
- <a id="term-sse-server-sent-events"></a>**SSE (Server-Sent Events)** — SSE lets a server send a stream of updates to a client over an open HTTP connection. [138] *In practice:* A subscriber receives a notification when a watch fires. Related: [Webhook](#term-webhook), [Polling](#term-polling). [First use: Harbinger: pay to watch and notify](#use-term-sse-server-sent-events).
- <a id="term-ssrf-server-side-request-forgery"></a>**SSRF (server-side request forgery)** — SSRF happens when an attacker tricks a server into sending requests to an unintended destination. Checking webhook addresses helps reduce this risk. [115] Related: [Webhook](#term-webhook). [First use: 5.8 x403 Harbinger (operator-owned)](#use-term-ssrf-server-side-request-forgery).
- <a id="term-tdmrep"></a>**TDMRep** — TDMRep is a way for rights holders to state that they reserve rights over text and data mining of their content. [108] Related: [robots.txt](#term-robots-txt), [RSL (Really Simple Licensing)](#term-rsl-really-simple-licensing). [First use: 6. Layer 5: Crawlers and content access](#use-term-tdmrep).
- <a id="term-tls"></a>**TLS** — TLS encrypts the connection between a client and a server, protecting information sent between them. It is the security layer used by HTTPS. [1] Related: [HTTP](#term-http), [Bearer credential](#term-bearer-credential). [First use: 3. Layer 2: Identity and trust](#use-term-tls).
- <a id="term-tokenized-card-network-token"></a>**Tokenized card / network token** — A tokenized card payment uses a substitute value in place of the actual card number. Network tokens are issued for this purpose by card networks, reducing exposure of the card details. [142][39] Related: [Card network](#term-card-network), [Mastercard Agent Pay](#term-mastercard-agent-pay), [Visa Intelligent Commerce](#term-visa-intelligent-commerce). [First use: 3. Layer 2: Identity and trust](#use-term-tokenized-card-network-token).
- <a id="term-tool-call"></a>**Tool call** — A tool call is a request from an AI application or agent to run a specific function, such as searching a catalog or looking up weather. [33] Related: [MCP (Model Context Protocol)](#term-mcp-model-context-protocol), [MCP server](#term-mcp-server), [AI agent](#term-ai-agent). [First use: 2. Layer 1: Agent communication and tool protocols](#use-term-tool-call).
- <a id="term-ttl-unix-timestamp"></a>**TTL / Unix timestamp** — TTL (time to live) is how long stored information remains valid. A Unix timestamp counts the seconds since January 1, 1970, UTC. [115] Related: [Nonce](#term-nonce). [First use: 5.8 x403 Harbinger (operator-owned)](#use-term-ttl-unix-timestamp).
- <a id="term-ucp-universal-commerce-protocol"></a>**UCP (Universal Commerce Protocol)** — UCP is an open standard launched by Google for carts, checkout and order management across AI shopping experiences. [42][71] Related: [ACP (Agentic Commerce Protocol)](#term-acp-agentic-commerce-protocol), [AP2 (Agent Payments Protocol)](#term-ap2-agent-payments-protocol). [First use: 0.1 Existing graders and wikis](#use-term-ucp-universal-commerce-protocol).
- <a id="term-url-uri"></a>**URL / URI** — A URL is a web address. URI is the broader term for a standardized identifier of a resource; every URL is also a URI. [139] Related: [Endpoint](#term-endpoint), [HTTP](#term-http). [First use: 2.1 A2A in brief, and how payments plug in](#use-term-url-uri).
- <a id="term-verifiable-credential"></a>**Verifiable credential** — A verifiable credential is a digital statement about someone or something that can be checked for tampering, often through a digital signature. [137] *In practice:* A signed record states that an agent is authorized to shop for a company. Related: [DID (decentralized identifier)](#term-did-decentralized-identifier), [Mandate](#term-mandate), [KYA (Know Your Agent)](#term-kya-know-your-agent). [First use: 3. Layer 2: Identity and trust](#use-term-verifiable-credential).
- <a id="term-visa-intelligent-commerce"></a>**Visa Intelligent Commerce** — Visa Intelligent Commerce is Visa's program for payments made by AI agents. Intelligent Commerce Connect coordinates connections across networks and token providers. [38][40][74] Related: [Web Bot Auth](#term-web-bot-auth), [Mastercard Agent Pay](#term-mastercard-agent-pay), [Tokenized card / network token](#term-tokenized-card-network-token). [First use: 0. Summary](#use-term-visa-intelligent-commerce).
- <a id="term-waf-web-application-firewall"></a>**WAF (web application firewall)** — A WAF filters web requests according to security rules and can block unwanted traffic. [18] Related: [Bot / crawler](#term-bot-crawler), [Pay Per Crawl](#term-pay-per-crawl). [First use: 5.7 Cloudflare Pay Per Crawl](#use-term-waf-web-application-firewall).
- <a id="term-watch-harbinger"></a>**Watch (Harbinger)** — In Harbinger, a watch is a catalog entry describing a condition, a time window, a price and delivery methods. [152] Related: [Monitor (Harbinger)](#term-monitor-harbinger), [x403 Harbinger](#term-x403-harbinger). [First use: Harbinger: pay to watch and notify](#use-term-watch-harbinger).
- <a id="term-web-bot-auth"></a>**Web Bot Auth** — Web Bot Auth lets automated web clients sign their HTTP requests so that websites can verify who sent them. [36] *In practice:* A crawler signs a request before accessing a publisher's page. Related: [Bot / crawler](#term-bot-crawler), [Signature](#term-signature), [Pay Per Crawl](#term-pay-per-crawl). [First use: 0. Summary](#use-term-web-bot-auth).
- <a id="term-x402"></a>**x402** — x402 is an open payment protocol that uses HTTP 402. The client signs a payment authorization, often for stablecoins, and retries its request. [4] Related: [HTTP 402](#term-http-402), [Facilitator](#term-facilitator), [EIP-3009](#term-eip-3009), [USDC](#term-usdc). [First use: Real-world advantages](#use-term-x402).
- <a id="term-x402-payment-schemes"></a>**x402 payment schemes** — An x402 scheme describes how a payment is authorized and transferred. The exact scheme pays a set amount, while upto lets the buyer authorize a maximum amount. [4][11][89] Related: [x402](#term-x402), [Escrow / auth-capture](#term-escrow-auth-capture). [First use: 5.2 x402 (Coinbase → x402 Foundation)](#use-term-x402-payment-schemes).
- <a id="term-x403-harbinger"></a>**x403 Harbinger** — x403 Harbinger is a paid notification protocol created by our team (operator-owned). A subscriber prepays in USDC and is notified when a watched event happens. [20][115] Related: [HTTP 403](#term-http-403), [Grant (hp2 / hp2.1)](#term-grant-hp2-hp2-1), [Webhook](#term-webhook). [First use: Real-world advantages](#use-term-x403-harbinger).

## Sources

All sources last verified Dec 30, 2026 unless noted.

1. L402 Protocol Specification — https://github.com/lightninglabs/L402/blob/master/protocol-specification.md
2. L402 docs, Lightning Labs Builder's Guide — https://docs.lightning.engineering/the-lightning-network/l402
3. Aperture — https://github.com/lightninglabs/aperture
3-dates. L402 and Aperture commit history (git clones by the x402 Ecosystem Scout, Dec 30, 2026) — https://github.com/lightninglabs/L402 ; https://github.com/lightninglabs/aperture
4. x402 specification v2 — https://github.com/x402-foundation/x402/blob/main/specs/x402-specification-v2.md
5. x402 README — https://github.com/x402-foundation/x402
6. x402 specification v1 — https://github.com/x402-foundation/x402/blob/main/specs/x402-specification-v1.md
6b. x402 HTTP transport v2 — https://github.com/x402-foundation/x402/blob/main/specs/transports-v2/http.md
7. x402 HTTP transport v1 — https://github.com/x402-foundation/x402/blob/main/specs/transports-v1/http.md
8. x402 Bazaar extension — https://github.com/x402-foundation/x402/blob/main/specs/extensions/bazaar.md
9. Linux Foundation x402 Foundation launch, April 2, 2026 — https://www.linuxfoundation.org/press/linux-foundation-is-launching-the-x402-foundation-and-welcoming-the-contribution-of-the-x402-protocol
10. Coinbase CDP x402 FAQ — https://docs.cdp.coinbase.com/x402/support/faq
10b. CDP Facilitator — https://docs.cdp.coinbase.com/x402/seller/facilitator
11. x402 exact scheme on EVM — https://github.com/x402-foundation/x402/blob/main/specs/schemes/exact/scheme_exact_evm.md
12. x402 upto scheme on EVM — https://github.com/x402-foundation/x402/blob/main/specs/schemes/upto/scheme_upto_evm.md
13. x402 Networks & Token Support — https://docs.x402.org/core-concepts/network-and-token-support
13b. x402 Facilitators — https://docs.x402.org/dev-tools/facilitators
14. MPP overview — https://mpp.dev/overview ; specs repo README — https://github.com/tempoxyz/mpp-specs
15. Stripe MPP docs — https://docs.stripe.com/payments/machine/mpp
16. draft-httpauth-payment-01 — https://github.com/tempoxyz/mpp-specs/blob/main/specs/core/draft-httpauth-payment-01.md ; discovery draft — https://github.com/tempoxyz/mpp-specs/tree/main/specs/extensions
17. h402 — https://h402.xyz/ ; https://github.com/bit-gpt/h402
18. Cloudflare Pay Per Crawl overview — https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/what-is-pay-per-crawl/
19. Cloudflare Pay Per Crawl, crawl pages — https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/use-pay-per-crawl-as-ai-owner/crawl-pages/
20. x403 Harbinger SPEC.md v1.1 on main, pinned to merge commit b902733 — https://github.com/nicsins/x403-harbinger/blob/b902733e8952df56afdda413e6763099e6c3b3b1/SPEC.md
21. x403 Harbinger ERRORS.md on main, pinned to b902733 — https://github.com/nicsins/x403-harbinger/blob/b902733e8952df56afdda413e6763099e6c3b3b1/docs/ERRORS.md
22. Live x403 Harbinger discovery — https://www.x403-harbinger.com/.well-known/harbinger
23. hp2.1 SPEC.md, pinned to main merge commit 65b0c3b — https://github.com/nicsins/x403-harbinger/blob/65b0c3b8654adbbbd3053e51f81968a9beed2122/SPEC.md
24. x403 Harbinger PR #23 (v1.1 docs and tests) — https://github.com/nicsins/x403-harbinger/pull/23
25. x403-validate README and LICENSE, pinned to PR #26 head 28d49dc — https://github.com/nicsins/x403-harbinger/blob/28d49dc370530b9931d4c947baae9949a901707b/packages/x403-validate/README.md ; https://github.com/nicsins/x403-harbinger/blob/28d49dc370530b9931d4c947baae9949a901707b/packages/x403-validate/LICENSE
26. AP2 specification v0.2 — https://ap2-protocol.org/ap2/specification/
27. Google donates AP2 to FIDO Alliance, Apr 28, 2026 — https://blog.google/products-and-platforms/platforms/google-pay/agent-payments-protocol-fido-alliance/
28. Agentic Commerce Protocol — https://www.agenticcommerce.dev/
29. ACP repository — https://github.com/agentic-commerce-protocol/agentic-commerce-protocol
30. A2A specification — https://a2a-protocol.org/latest/specification/
31. Google Cloud donates A2A to Linux Foundation — https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/
32. A2A x402 Payments Extension v0.2 — https://github.com/google-agentic-commerce/a2a-x402/blob/main/spec/v0.2/spec.md ; repo — https://github.com/google-agentic-commerce/a2a-x402
33. MCP specification 2026-07-28 — https://modelcontextprotocol.io/specification/2026-07-28
34. MCP blog — https://blog.modelcontextprotocol.io/
35. ANP specifications — https://www.agent-network-protocol.com/specs/
36. Web Bot Auth draft — https://datatracker.ietf.org/doc/html/draft-ietf-webbotauth-httpsig-protocol
37. Cloudflare Web Bot Auth — https://developers.cloudflare.com/bots/reference/bot-verification/web-bot-auth/
38. Visa Trusted Agent Protocol — https://developer.visa.com/docs/trusted-agent-protocol/trusted-agent-protocol-specifications
39. Mastercard Agent Pay — https://www.mastercard.com/news/press/2025/april/mastercard-unveils-agent-pay-pioneering-agentic-payments-technology-to-power-commerce-in-the-age-of-ai
40. Visa Intelligent Commerce Connect — https://corporate.visa.com/en/products/intelligent-commerce-connect.html
41. MCP Registry — https://modelcontextprotocol.io/registry/about
42. Universal Commerce Protocol — https://developers.google.com/universal-commerce-protocol
43. llms.txt v2.1 — https://llmstxt.org/
44. RFC 9309 Robots Exclusion Protocol — https://www.rfc-editor.org/rfc/rfc9309.html
45. Cloudflare AI Crawl Control — https://developers.cloudflare.com/ai-crawl-control/
46. KYA-OS — https://www.kya-os.org/mcp/introduction
47. Cloudflare Agents: charge for MCP tools — https://developers.cloudflare.com/agents/tools/payments/x402/charge-for-mcp-tools/
48. Chainalysis, Inside x402, June 3, 2026 — https://www.chainalysis.com/blog/x402-agentic-payments-adoption/
49. USENIX Security 2026, When HTTP 402 Meets the Blockchain — https://www.usenix.org/conference/usenixsecurity26/presentation/wang-qinying
50. IETF AIPREF WG — https://datatracker.ietf.org/wg/aipref/about/
51. ai.txt draft — https://datatracker.ietf.org/doc/draft-car-ai-txt-wellknown/
52. RSL 1.0 — https://rslstandard.org/rsl
53. TollBit Agent Site — https://tollbit.com/agent-site/
54. A2A releases (v1.0.1, May 26, 2026) — https://github.com/a2aproject/A2A/releases
55. FIDO Alliance, standards for trusted AI agent interactions, Apr 28, 2026 — https://fidoalliance.org/fido-alliance-to-develop-standards-for-trusted-ai-agent-interactions/
56. AP2 repository docs home — https://github.com/google-agentic-commerce/AP2/blob/main/docs/index.md
57. Web Bot Auth WG charter — https://datatracker.ietf.org/group/webbotauth/about/
58. AINumbers cross-protocol conformance validator — https://ainumbers.co/chaingraph/art-30-agent-commerce-conformance-validator.html
59. ACP Info conformance matrix — https://agenticcommerceprotocol.info/conformance
60. ACP Info about — https://agenticcommerceprotocol.info/about
61. arXiv 2609.00060, A Formal Analysis of Agent Payment Protocols — https://arxiv.org/abs/2609.00060
62. Hacken, State of Agentic Payments 2026 — https://hacken.io/discover/state-of-agentic-payments-2026/
63. x402 Validator — https://x402validator.com/
64. x402-lint — https://github.com/tyler-james-bridges/x402-lint
65. x402-protocol-conformance-suite — https://github.com/travisjmurphy/x402-protocol-conformance-suite
66. acp-check — https://www.npmjs.com/package/acp-check
67. UCP conformance tests — https://github.com/Universal-Commerce-Protocol/conformance
68. UCP Center — https://ucp.palos.us/
69. ACP MAINTAINERS.md — https://github.com/agentic-commerce-protocol/agentic-commerce-protocol/blob/main/MAINTAINERS.md
70. ACP changelog — https://github.com/agentic-commerce-protocol/agentic-commerce-protocol/tree/main/changelog
71. Google, UCP launch — https://blog.google/products/ads-commerce/agentic-commerce-ai-tools-protocol-retailers-platforms/
72. A2A v0.3.0 release — https://github.com/a2aproject/A2A/releases/tag/v0.3.0
73. A2A agent discovery — https://a2a-protocol.org/latest/topics/agent-discovery/
74. Visa Intelligent Commerce Connect announcement, Apr 8, 2026 — https://corporate.visa.com/en/sites/visa-perspectives/newsroom/visa-intelligent-commerce-connect-ai-shopping-for-businesses.html
75. DIF, why DIF said yes to MCP-I — https://blog.identity.foundation/why-dif-said-yes-to-mcp-i/
76. DIF, KYA-OS — https://blog.identity.foundation/kya-os/
77. KYA-OS spec — https://github.com/decentralized-identity/kya-os-mcp/blob/main/SPEC.md
78. Skyfire KYAPay Tokens — https://docs.skyfire.xyz/docs/kyapay-tokens
79. Introduction to Skyfire — https://docs.skyfire.xyz/docs/introduction-to-skyfire
80. llms-full.txt definition (secondary) — https://angeo.dev/llms-full-txt-definition/
81. MCP Server Cards, SEP-2127 — https://modelcontextprotocol.io/seps/2127-mcp-server-cards
82. MCP Server Card discovery — https://github.com/modelcontextprotocol/ext-server-card/blob/main/docs/discovery.md
83. Glama MCP — https://glama.ai/mcp
84. mcp.so llms.txt — https://mcp.so/llms.txt
85. Smithery — https://www.smithery.ai/
86. CDP, get discovered — https://docs.cdp.coinbase.com/x402/seller/get-discovered
87. x402-list about — https://x402-list.com/about
88. x402scan llms.txt — https://www.x402scan.com/llms.txt
89. x402 schemes overview — https://github.com/x402-foundation/x402/tree/main/docs/schemes
90. x402.org facilitator supported (live, Dec 30, 2026) — https://x402.org/facilitator/supported
91. x402 facilitator core concepts — https://docs.x402.org/core-concepts/facilitator
92. IETF datatracker, Payment HTTP authentication scheme — https://datatracker.ietf.org/doc/draft-httpauth-payment/ ; expired earlier name — https://datatracker.ietf.org/doc/draft-ryan-httpauth-payment/
93. Stripe, Machine Payments Protocol announcement — https://stripe.com/blog/machine-payments-protocol
94. MPP specs tree — https://github.com/tempoxyz/mpp-specs/tree/main/specs
95. h402 commit history and ROADMAP — https://github.com/bit-gpt/h402 ; https://github.com/bit-gpt/h402/blob/main/ROADMAP.md
96. Pay Per Crawl, connect to Stripe — https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/use-pay-per-crawl-as-ai-owner/connect-to-stripe/
97. Pay Per Crawl FAQ — https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/faq/
98. Pay Per Crawl, manage payouts — https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/use-pay-per-crawl-as-site-owner/manage-payouts/
99. x403 Harbinger main at b902733 — https://github.com/nicsins/x403-harbinger/commit/b902733e8952df56afdda413e6763099e6c3b3b1
100. x403 Harbinger PR #24 (hp2.1) — https://github.com/nicsins/x403-harbinger/pull/24
101. x403 Harbinger PR #26 (x403-validate) — https://github.com/nicsins/x403-harbinger/pull/26
102. Mastercard Agent Pay for Machines, June 10, 2026 — https://investor.mastercard.com/investor-news/investor-news-details/2026/Mastercard-Launches-Agent-Pay-for-Machines-to-Unlock-Super-Fast-Always-On-Payments/default.aspx
103. Cloudflare Monetization Gateway — https://developers.cloudflare.com/monetization-gateway/
104. Cloudflare blog, Monetization Gateway beta — https://blog.cloudflare.com/monetization-gateway-beta/
105. aipref vocabulary draft — https://datatracker.ietf.org/doc/draft-ietf-aipref-vocab/
106. aipref attachment draft — https://datatracker.ietf.org/doc/draft-ietf-aipref-attach/
107. Spawning ai.txt — https://site.spawning.ai/spawning-ai-txt
108. TDMRep Community Group report — https://www.w3.org/community/reports/tdmrep/CG-FINAL-tdmrep-20240510/
109. DeviantArt, noai opt-out — https://www.deviantart.com/team/journal/UPDATE-All-Deviations-Are-Opted-Out-of-AI-Datasets-934500371
110. Content Signals — https://contentsignals.org/
111. TollBit Agent Site docs — https://docs.tollbit.com/docs/agent-site
112. Sitemaps protocol — https://www.sitemaps.org/protocol.html
113. schema.org TechArticle — https://schema.org/TechArticle
114. x403 Harbinger implementer guide, main merge commit 65b0c3b — https://github.com/nicsins/x403-harbinger/blob/65b0c3b8654adbbbd3053e51f81968a9beed2122/docs/IMPLEMENTER-GUIDE.md
115. x403 Harbinger SPEC.md, main merge commit 65b0c3b — https://github.com/nicsins/x403-harbinger/blob/65b0c3b8654adbbbd3053e51f81968a9beed2122/SPEC.md
116. x402 Quickstart for Buyers — https://docs.x402.org/getting-started/quickstart-for-buyers
117. viem privateKeyToAccount, including generatePrivateKey — https://viem.sh/docs/accounts/local/privateKeyToAccount
118. viem signTypedData — https://viem.sh/docs/actions/wallet/signTypedData
119. eth-account 0.14.0 reference: create, from_key, sign_typed_data — https://eth-account.readthedocs.io/en/stable/eth_account.html
120. Base documentation: Get Funds (Base Sepolia and Circle faucet) — https://docs.base.org/get-started/get-funds
121. Circle USDC contract addresses — https://developers.circle.com/stablecoins/usdc-contract-addresses
122. EIP-712 typed structured data — https://eips.ethereum.org/EIPS/eip-712
123. ERC-3009 transfer with authorization — https://github.com/ethereum/ercs/blob/master/ERCS/erc-3009.md
124. x402 Python implementation: exact client and typed data — https://github.com/x402-foundation/x402/tree/main/python/x402/mechanisms/evm
125. L402 Quickstart, Lightning Labs — https://docs.lightning.engineering/the-lightning-network/l402/l402-quickstart
126. Polar README — https://github.com/jamaljsr/polar
127. Lightning Polar, Lightning Labs Builder's Guide — https://docs.lightning.engineering/lightning-network-tools/taproot-assets/polar
128. MPP: Pay for APIs from your app — https://mpp.dev/quickstart/client
129. x403 Harbinger example files and webhooks, main merge commit 65b0c3b — https://github.com/nicsins/x403-harbinger/blob/65b0c3b8654adbbbd3053e51f81968a9beed2122/examples/grant-snippets.mjs
130. Coinbase CDP Quickstart: pay for an API — https://docs.cdp.coinbase.com/x402/buyer/quickstart
131. x403 Harbinger main merge commit 65b0c3b (PR #24) — https://github.com/nicsins/x403-harbinger/commit/65b0c3b8654adbbbd3053e51f81968a9beed2122
132. x403 Harbinger PR #27 (Next.js 15.5.31, 63d1a59) — https://github.com/nicsins/x403-harbinger/pull/27
133. Ethereum glossary: accounts, wallets, keys, gas, stablecoins and blockchains — https://ethereum.org/glossary/
134. Ethereum.org: account abstraction and smart contract wallets — https://ethereum.org/roadmap/account-abstraction/
135. Circle: USDC — https://www.circle.com/en/usdc
136. W3C Decentralized Identifiers (DIDs) — https://www.w3.org/TR/did-core/
137. W3C Verifiable Credentials Data Model — https://www.w3.org/TR/vc-data-model-2.0/
138. MDN: Server-sent events — https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events
139. RFC 9110: HTTP Semantics — https://www.rfc-editor.org/rfc/rfc9110.txt
140. EIP-2: Ethereum signature rules — https://eips.ethereum.org/EIPS/eip-2
141. Stripe: merchant of record — https://docs.stripe.com/connect/merchant-of-record
142. EMVCo: payment tokenisation — https://www.emvco.com/emv-technologies/payment-tokenisation/
143. Stripe: disputes and chargebacks — https://docs.stripe.com/disputes
144. GitHub: about webhooks — https://docs.github.com/en/webhooks/about-webhooks
145. Base documentation — https://docs.base.org/get-started/base
146. Ethereum.org: wallets — https://ethereum.org/wallets/
147. Open Source Initiative: the Open Source Definition — https://opensource.org/osd
148. MDN: API — https://developer.mozilla.org/en-US/docs/Glossary/API
149. MDN: JSON — https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON
150. EIP-191: signed data standard — https://eips.ethereum.org/EIPS/eip-191
151. Lightning Labs: payment channels — https://docs.lightning.engineering/the-lightning-network/payment-channels
152. x403 Harbinger SPEC.md v1.1, main 6002bf3 — https://github.com/nicsins/x403-harbinger/blob/6002bf3ff118fe3eda9d02a16833a7c4efdfd9de/SPEC.md
153. x403 Harbinger implementer guide and examples, main 6002bf3 — https://github.com/nicsins/x403-harbinger/blob/6002bf3ff118fe3eda9d02a16833a7c4efdfd9de/docs/IMPLEMENTER-GUIDE.md
154. x403 Harbinger errors, main 6002bf3 — https://github.com/nicsins/x403-harbinger/blob/6002bf3ff118fe3eda9d02a16833a7c4efdfd9de/docs/ERRORS.md
155. x403 Harbinger implementation and public live responses, checked Dec 30, 2026 — https://github.com/nicsins/x403-harbinger/tree/6002bf3ff118fe3eda9d02a16833a7c4efdfd9de/lib
156. x403 Harbinger PR #30: crawl gate fails closed — https://github.com/nicsins/x403-harbinger/pull/30
157. Sustainable Web Design Model v4 — https://sustainablewebdesign.org/estimating-digital-emissions/
158. IEA Electricity 2026: emissions — https://www.iea.org/reports/electricity-2026/emissions
159. Stripe standard pricing — https://stripe.com/pricing
160. AWS Lambda pricing — https://aws.amazon.com/lambda/pricing/
161. AWS API Gateway pricing — https://aws.amazon.com/api-gateway/pricing/
162. x402.org: overview — https://www.x402.org/

---

<a id="part-4"></a>

## Part 4. Wiki proposal (optional)

> **Optional proposal.** This part is an invitation to consider a shared project. Readers who came for the protocols can stop here; nothing in this part is required to use the rest of the guide.

We propose working together on a community A2A wiki that covers all of the protocols and crawlers described in this guide, and that welcomes others as the ecosystem grows. The aim is for it to become a leading, trusted place for people and agents to learn how these systems work together. "Leading" describes that aspiration, not a status we claim today. With many maintainers, standards bodies, researchers, merchants and independent builders contributing, we hope to earn that trust over time.

The wiki would complement the original specifications, documentation and existing references, always pointing readers back to them. Every entry would name and link to the people and projects that created the work it describes. If an existing community would rather collaborate, share content or point to a complementary resource, that is equally welcome.

- [Existing graders and wikis](#01-existing-graders-and-wikis)
- [What the wiki would cover](#wiki-coverage)
- [Community governance for the wiki](#wiki-governance)
- [Wiki architecture proposal](#10-architecture-proposal-the-a2a-wiki-for-agentic-commerce)
- [Contribute and correct](#14-contribute-and-correct)

<a id="graders"></a>

### 0.1 Existing graders and wikis

Several helpful public tools and references already grade or compare agent-commerce protocols. They are listed alphabetically, and none of them is ours; we appreciate the work their communities have shared.

| Tool or reference | Who | What it covers | Source |
|---|---|---|---|
| **ACP Info conformance matrix** | ACP Info, which describes itself as an "independent, neutral reference" with a public corrections log | A dated, cross-protocol inventory of specs, conformance suites and validators for <a id="use-term-ucp-universal-commerce-protocol"></a>[UCP](#term-ucp-universal-commerce-protocol), <a id="use-term-acp-agentic-commerce-protocol"></a>[ACP](#term-acp-agentic-commerce-protocol), AP2, [MCP](#term-mcp-model-context-protocol), A2A, x402, MPP, TAP and <a id="use-term-mastercard-agent-pay"></a>[Mastercard Agent Pay](#term-mastercard-agent-pay). It is also a direct peer for a neutral agentic-commerce reference | [59][60] |
| **acp-check** | npm package | Checks ACP implementations | [66] |
| **AINumbers Agent Commerce Cross-Protocol Conformance Validator** | AINumbers | Checks one purchase across AP2 v0.2, ACP, Visa TAP and x402, with an optional MPP leg, and gives one PASS/WARN/FAIL verdict; runs in the browser on pasted payloads | [58] |
| **arXiv 2609.00060, "A Formal Analysis of Agent Payment Protocols"** | Academic paper, Aug 30, 2026 | Formally models x402, MPP, ACP and AP2 | [61] |
| **Hacken, "State of Agentic Payments 2026"** | Hacken | Compares six protocols | [62] |
| **mppx validate** | Stripe / MPP | Validator <a id="use-term-cli-command-line-interface"></a>[CLI](#term-cli-command-line-interface) for MPP implementations: [discovery](#term-discovery-x402-bazaar), challenge formats, error handling and the full flow | [15] |
| **UCP conformance tests; UCP Center graded scans** | UCP project; UCP Center | UCP conformance | [67][68] |
| **x402-lint** | <a id="use-term-open-source"></a>[Open-source](#term-open-source) project | Lints x402 <a id="use-term-endpoint"></a>[endpoints](#term-endpoint) | [64] |
| **x402-protocol-conformance-suite** | Open-source project | x402 conformance suite | [65] |
| **x402 Validator (x402validator.com)** | x402 Validator | Live read-only v1/v2 conformance reports for x402 endpoints | [63] |

**A possible opportunity, building on this work (narrow claim, unverified):** as far as this review found on Dec 30, 2026, none of the above combines (a) live-endpoint conformance checks for L402, x402 v1, x402 v2, MPP and x403 Harbinger under one published methodology, (b) a free test sandbox for each protocol version, (c) coverage of crawler-payment schemes and 403-based notification protocols, and (d) an agent-queryable wiki with sources and edit history on every page. The planned wiki would build on and credit these existing efforts rather than claim to be first.

<a id="wiki-coverage"></a>

### What the wiki would cover

The proposed wiki would document each protocol and each version with the same questions: who maintains it, what it does, what it does not do, how it connects to other projects, its obstacles, and its security considerations. This list is a starting point, and anyone can suggest a project we missed.

| Area | Proposed coverage | In this guide |
|---|---|---|
| Communication, tools and checkout | A2A from the Linux Foundation Agent2Agent project, MCP, ANP, ACP, UCP and other commerce protocols | [Communication and tool protocols](#2-layer-1-agent-communication-and-tool-protocols) |
| Identity and trust | Web Bot Auth, Visa TAP, Mastercard Agent Pay, KYA-OS and other ways to identify agents and delegated authority | [Identity and trust](#3-layer-2-identity-and-trust) |
| Discovery | Agent Cards, MCP registries and directories, and other ways agents find one another | [Discovery](#4-layer-3-discovery) |
| Payments and notifications | x402, L402, MPP, h402, AP2, card-network and edge payment approaches, and x403 Harbinger (operator-owned) | [Payments and settlement](#5-layer-4-payments-and-settlement-deep-dive) |
| Crawlers and content access | robots.txt (RFC 9309), AIPREF, ai.txt, TDMRep, noai and noimageai tags, Content Signals, RSL, Cloudflare AI Crawl Control and Pay Per Crawl, TollBit, and future crawler and publisher mechanisms [44][50][51][107][108][109][110][52][45][18][53] | [Crawlers and content access](#6-layer-5-crawlers-and-content-access) |
| Compliance, disputes and refunds | Tax, invoicing, privacy and refund topics, with links to the relevant authorities | [Compliance, disputes and refunds](#7-layer-6-compliance-disputes-and-refunds) |

For crawlers, we propose a page for every crawler or crawler family the community chooses to document, alongside pages for the mechanisms that guide them. Each page would name the operator and link to its published documentation. Using dated sources, it would record how the crawler identifies itself, which preferences and payment mechanisms it supports, and how publishers can control access. Both publishers and crawler operators would be invited to review these pages.

Every protocol, crawler and test entry would cite its original authors and organizations, in both the human-readable and agent-readable versions. More projects and their suggested credit lines are listed in [Projects and communities we credit](#11-projects-and-communities-we-credit); primary references are in [Sources](#sources).

<a id="wiki-governance"></a>

### Community governance for the wiki

This section is a proposal for how the community could shape the wiki together. Contributions to this published guide are open now, while the broader community-governance model remains a proposal.

- **Everyone is welcome.** Protocol maintainers, crawler operators, publishers, merchants, developers, researchers, translators, accessibility reviewers and newcomers could all contribute, whether their project is large or small.
- **Shared stewardship.** An open advisory group would bring together maintainers and users from across the layers, including publishing and crawling. We would publish decisions and the reasons for them, and revisit the governance process with the community.
- **Fair to every project.** Each project would get the same structure and review standard. Our own services and x403 Harbinger would be disclosed as operator-owned, and editors with an interest in a topic would disclose it. See [Methodology and governance](#13-methodology-and-governance).
- **Credit every time.** We would credit original projects, sources and contributors by name and link, respect each project's license, and make clear that a listing or a review does not imply endorsement.
- **Work with existing communities.** We would link to existing graders and references, reuse or connect to their work where their licenses allow, and invite their maintainers to help decide how the resources can complement one another.

**Getting started together.** We propose three first steps: invite the community to comment on this proposal and agree on governance, licensing and priorities; begin with a small set of pages across the different layers, including crawler pages, and invite maintainers and users to review them; then publish the reviewed pages with sources, credits and edit history, adding more protocols, versions and crawlers as contributors join. We would be glad to build this alongside other communities, or to contribute our work to a shared effort that serves everyone better.

**Help correct or add to this proposal.** If you notice an error, a missing protocol or crawler, or a credit that needs fixing, see [Contribute and correct](#14-contribute-and-correct). Contributions to this guide are open now. That section links to the live public repository and explains how to submit a correction, addition or new project, the review steps, and how contributors are credited.

---

## 10. Architecture proposal: the A2A wiki for agentic commerce

> **Disclosure.** This document is maintained by Nic's crew. The crew operates x402 services on x402-micro-pay.com and grokzilla.shop, and created the x403 Harbinger notification protocol. See "Methodology and governance" for the conflict-of-interest rules.

Our proposed goal: build, together with the community, the leading agent-to-agent wiki for agent payment protocols and the wider agentic commerce stack, readable by humans and agents, with neutral and verifiable reporting. "Leading" is an aim, not a current status. Existing neutral references such as ACP Info already cover part of this ground ([Existing graders and wikis](#01-existing-graders-and-wikis)) and should be credited and linked.

### 10.1 Information architecture

*Example (illustrative): proposed site structure.*

```mermaid
flowchart TB
  Home["/ wiki home + llms.txt"] --> Layers["Layer index pages (1-6)"]
  Layers --> Proto["Protocol page<br/>e.g. /payments/x402/v2"]
  Proto --> Ver["Versioned revisions<br/>/payments/x402/v2/rev/2026-12-30"]
  Proto --> JSON["Machine-readable<br/>/payments/x402/v2.json"]
  Proto --> Hist["History + sources + credits"]
  Proto --> Sandbox["Sandbox for that version"]
  Proto --> Grade["Conformance reports"]
  Grade --> Board["Public scoreboard"]
  Home --> MCP["MCP server"]
  Home --> Card["A2A Agent Card"]
```

- One page per protocol **version** (e.g. x402 v1, x402 v2, A2A 0.3 and 1.0, x403 Harbinger hp2 and hp2.1), because wire formats differ by version.
- Every page links to its JSON twin, its sandbox, its latest conformance reports, its revision history and its sources.
- Released version URLs stay addressable permanently; `/latest` is only a pointer, and superseded versions are marked as such *(proposal)*.

### 10.2 Agent-readable surfaces *(proposals)*

| Surface | Purpose |
|---|---|
| `/llms.txt` | Index of layers, protocols, versions, sandboxes, the JSON API and the MCP server, with links to markdown pages [43] |
| `/llms-full.txt` | Optional full-content file, labeled as a convention rather than part of the llms.txt spec [80] |
| Markdown per page (`.md`) | Clean text for agents; `Link:` headers with `rel="alternate" type="text/markdown"` and `rel="describedby"` [43] |
| JSON per protocol version | Structured facts: status codes, headers, schemes, networks, versions, sources with retrieval dates, disclosure flags |
| MCP server | Read-only, free tools such as `search`, `fetch`, `list_protocols`, `get_protocol(id, version)`, `get_conformance(target)`, `compare(ids)`, `get_sandbox` |
| MCP discovery | Server Card at `<mcp-url>/server-card` and AI Catalog at `/.well-known/ai-catalog.json` (SEP-2127); listing in the official MCP Registry only after project approval and confirmation that a working endpoint exists [81][82][41] |
| A2A Agent Card | `/.well-known/agent-card.json` describing a read-only wiki agent, published only once a working A2A endpoint exists; `/.well-known/agent.json` only as a labeled legacy alias [30][72] |
| `/sandboxes.json` | Machine-readable index of sandbox endpoints: protocol, version, endpoint, network, and whether real funds are involved; linked from llms.txt, the Agent Card and JSON pages. Only public sandboxes are listed |
| `robots.txt` | `Sitemap:` line and a stated AI-use stance (for example Content Signals now, aipref vocabulary once stable), kept consistent with the license decision [44][110] |
| `/sitemap.xml` | Canonical page URLs with `lastmod` [112] |
| Structured data | schema.org JSON-LD, e.g. `WebSite` and `TechArticle` for protocol pages *(suitability of these types unverified)* [113] |
| Reports | Content hash per report; later signed for badges |

Disclosure flags planned for JSON are extended to llms.txt and MCP results, so agents that read only machine-readable output get the same disclosure.

### 10.3 Sandboxes, one per protocol version ($0)

| Protocol version | Sandbox | Notes |
|---|---|---|
| L402 | Lightning **regtest** with Polar or dockerized lnd + Aperture | Local only, no real sats |
| x402 v1 / v2 | **Base Sepolia** with the x402.org testnet facilitator, or a mock facilitator | Testnet USDC from faucets; no mainnet spend [90] |
| MPP | Local `mppx` server in sandbox/test mode | Stripe docs describe sandbox roundtrips [15] |
| AP2 / A2A x402 | Run the published samples locally | AP2 repo samples |
| Pay Per Crawl | Mock edge returning 402 + `crawler-price` | Closed beta; a mock lets developers try the flow at no cost |
| x403 Harbinger hp2 / hp2.1 (operator-owned) | x403-validate sandbox with mock USDC verifier and time-warp clock | Designed in PR #26 (open at 08b4b91), not merged [25] |

Sandboxes and test vectors are the default proof path, so developers can try the flows without making paid requests.

### 10.4 Conformance grader

Any grader we build should be measured against the existing public tools in [Existing graders and wikis](#01-existing-graders-and-wikis) and should reuse or interoperate with them where their licenses allow.

The in-house x403 Harbinger validator (x403-validate, open PR #26 at 08b4b91, not on `main`) is **one in-house starting point among the public tools**, not a model to copy by default [25]. Its package is all rights reserved by nicsins, kwizzlesurp and Grokzilla [25]. Whether it can be used as the basis of a public, neutral grader is a licensing decision for those owners. Its design includes:
- An **independent implementation** of the spec, cross-checked in CI against the production code, so it does not inherit the server's own bugs.
- Modes: `sandbox`, `server <url>` (unpaid probes only, rate-limited), `client -- <cmd>`.
- A report schema with tool version, spec version, target, mode, per-check id, spec section, MUST/SHOULD level, status, run type, reason code, redacted evidence and content hash.
- **Mutation self-tests**: deliberately broken servers and clients must be caught by every MUST check.
- Spec pinning with `--spec`.

Proposed generalized grader, `ac-validate`:
1. A core runner and report schema `ac-validate-report/1` with a `protocol` and `protocolVersion` field.
2. One adapter per protocol version (L402, x402 v1, x402 v2, MPP, x403 Harbinger hp2/hp2.1), each written from that protocol's spec.
3. Shared checks: challenge shape, status codes, header encoding, amount and recipient consistency, replay rejection, expiry, error codes.
4. Mutation suites per adapter.
5. Politeness: unpaid probes only against third-party servers; never send transactions.
6. License check before reusing any third-party suite or test vector.

### 10.5 Public scoreboard and methodology

- Scoreboard rows: target, protocol version, date, MUST pass/fail counts, SHOULD counts, sandbox vs live, report hash, link to full JSON.
- Methodology page: exact check list per spec version, how targets are selected, re-test cadence, how disputes are handled.
- Only publish results for our own services and for opt-in or publicly documented endpoints at first; unpaid probes only.
- Our own services are graded by the same checks and published with the same detail, including failures.

### 10.6 Neutrality and verifiable reporting

See section 13, "Methodology and governance", for the full rules. In short: disclosure on every page that touches our services, equal structure for every protocol, primary sources, dated claims, public changelog and a "Report an error" link.

### 10.7 Versioned pages, edit history and governance

- Pages stored in git; every edit is a commit with author, date and reason.
- Each page shows "last verified" date and source list.
- Roles: editors, reviewers, protocol liaisons (maintainers of each protocol invited to review their page), and a planned open advisory group of maintainers, merchants and developers (see section 14).
- Rules: no paid placement; rankings only from published methodology; conflicts of interest disclosed; protocol maintainers can request corrections, which are reviewed publicly.
- License for wiki text *(proposal)*: an open content license, chosen together with the community, so agents and humans can reuse it with attribution. The chosen license and credits are repeated in the markdown, JSON and MCP outputs.

### 10.8 Domain and brand options

| Option | Fit | Note |
|---|---|---|
| **dragonandpanda.com** | Neutral-sounding umbrella brand for a multi-protocol wiki | Did not resolve in DNS when checked on Dec 30, 2026; would need setup |
| **x402-micro-pay.com** | Already the canonical host for agent endpoints and has llms.txt | Name centers x402, which could make other protocols seem less prominent; could host `/wiki` as a start |
| **grokzilla.shop** | Brand storefront | Commerce framing; less neutral |

Recommendation *(proposal)*: use dragonandpanda.com for the neutral wiki brand once it resolves, and link to it from x402-micro-pay.com and grokzilla.shop.

---

<a id="11-contributor-outreach-drafts-only-nothing-sent"></a>

## 11. Projects and communities we credit

> **Disclosure.** This document is maintained by Nic's crew. The crew operates x402 services on x402-micro-pay.com and grokzilla.shop, and created the x403 Harbinger notification protocol. See "Methodology and governance" for the conflict-of-interest rules.

### 11.1 Projects and public contact routes

Sorted alphabetically, with public routes only. This is a proposed outreach plan; no outreach messages have been sent.

| # | Project / person | Role | Public route | Suggested credit line |
|---|---|---|---|---|
| 1 | A2A project (Linux Foundation) | A2A spec and Agent Card | github.com/a2aproject/A2A/discussions | "Agent2Agent (A2A) Protocol project, Linux Foundation" |
| 2 | A2A x402 Payments Extension maintainers | Payment extension declared in Agent Cards | github.com/google-agentic-commerce/a2a-x402/discussions | "A2A x402 Payments Extension contributors" |
| 3 | ACP | Lead maintainers OpenAI, Stripe, Meta | agenticcommerce.dev; github.com/agentic-commerce-protocol/agentic-commerce-protocol | "Agentic Commerce Protocol maintainers" |
| 4 | AI Catalog project | Domain catalog used by MCP Server Card discovery | github.com/Agent-Card/ai-catalog/issues | "AI Catalog contributors" |
| 5 | AP2 | Google; contributed to FIDO Alliance | github.com/google-agentic-commerce/AP2; ap2-protocol.org | "Agent Payments Protocol (AP2)" |
| 6 | Coinbase Developer Platform | CDP facilitator and Bazaar docs | docs.cdp.coinbase.com/x402/support/community | "Coinbase Developer Platform, x402 Bazaar" |
| 7 | Cloudflare AI Crawl Control / Pay Per Crawl | Product owner | github.com/cloudflare/cloudflare-docs/issues (documentation errors); product-specific route **(unverified)** | "Cloudflare, AI Crawl Control and Pay Per Crawl" |
| 8 | DIF KYA-OS Task Force (Vouched, original contributor) | KYA-OS steward and creator | github.com/decentralized-identity/kya-os-mcp/issues | "KYA-OS, Decentralized Identity Foundation Trusted AI Agents Working Group; originally contributed by Vouched" |
| 9 | Glama | MCP directory | glama.ai/support | "Glama MCP directory" |
| 10 | h402 | BitGPT | github.com/bit-gpt/h402; h402.xyz | "h402 (BitGPT)" |
| 11 | IETF AI Preferences WG | aipref vocabulary and attachment | datatracker.ietf.org/wg/aipref/about/; github.com/ietf-wg-aipref/drafts/issues | "IETF AI Preferences (aipref) Working Group" |
| 12 | IETF Web Bot Auth WG | Signed-bot identity | datatracker.ietf.org/group/webbotauth/about/; github.com/webbotauth | "IETF Web Bot Auth Working Group" |
| 13 | K. Cardillo | Author of the expired well-known ai.txt draft | datatracker.ietf.org/doc/draft-car-ai-txt-wellknown/ | "ai.txt well-known draft, K. Cardillo" |
| 14 | L402 / Aperture | Lightning Labs | github.com/lightninglabs/L402; github.com/lightninglabs/aperture | "L402 and Aperture, Lightning Labs" |
| 15 | llms.txt proposal | Jeremy Howard / Answer.AI | github.com/AnswerDotAI/llms-txt/issues | "llms.txt proposal by Jeremy Howard (Answer.AI), llmstxt.org" |
| 16 | MCP project and MCP Registry | MCP spec and official registry | modelcontextprotocol.io; github.com/modelcontextprotocol/registry/discussions | "MCP Registry maintainers, Model Context Protocol project" |
| 17 | MCP Server Card WG | SEP-2127 Server Cards | github.com/modelcontextprotocol/ext-server-card (issues) | "MCP Server Cards (SEP-2127), Server Card Working Group" |
| 18 | mcp.so | Independent MCP directory | github.com/chatmcp/mcpso/issues | "mcp.so directory" |
| 19 | Merit Systems / x402scan | x402 explorer and registry | github.com/Merit-Systems/x402scan/issues | "x402scan (Merit Systems)" |
| 20 | MPP | Tempo Labs, Stripe | github.com/tempoxyz/mpp-specs; mpp.dev; paymentauth.org | "Machine Payments Protocol (MPP), Tempo and Stripe" |
| 21 | PulseMCP | MCP directory | github.com/pulsemcp; specific route **(unverified)** | "PulseMCP" |
| 22 | RSL Technical Steering Committee | RSL 1.0 | github.com/rslstandard/rsl/discussions | "Really Simple Licensing (RSL) Technical Steering Committee" |
| 23 | Skyfire | KYAPay tokens | docs.skyfire.xyz | "Skyfire, KYAPay" |
| 24 | Smithery (says it is now part of Arcade) | MCP directory | No dedicated route found **(unverified)** | "Smithery MCP directory" |
| 25 | Spawning | Root `/ai.txt` (2023) | site.spawning.ai/contact | "Spawning, ai.txt (2023)" |
| 26 | TDMRep Community Group | TDM Reservation Protocol | github.com/w3c-cg/tdm-reservation-protocol/issues | "TDM Reservation Protocol Community Group, W3C" |
| 27 | TollBit | Agent Site | docs.tollbit.com/docs/feedback-support | "TollBit Agent Site" |
| 28 | Visa Trusted Agent Protocol | Agent recognition for payments | github.com/Visa/trusted-agent-protocol | "Visa Trusted Agent Protocol" |
| 29 | x402 Foundation | x402 steward and Bazaar spec | github.com/x402-foundation/x402/issues; docs.x402.org | "x402 Foundation" |
| 30 | x402-list | Third-party x402 directory | x402-list.com/contact | "x402 List directory" |
| 31 | x403 Harbinger (operator-owned) | Notification protocol | github.com/nicsins/x403-harbinger; x403 Harbinger project (operator-owned) | "x403 Harbinger, by nicsins, kwizzlesurp and Grokzilla (operator-owned)" |

We propose starting by inviting the spec maintainers whose review affects several pages: llms.txt, A2A, MCP Registry, MCP Server Cards, x402 Foundation, aipref, RSL, Web Bot Auth and KYA-OS. Support and press addresses are fallbacks only. We would also welcome input from the maintainers of existing grader and reference projects, including ACP Info and AINumbers.

### 11.2 Request-for-input template (draft)

> Subject: Request for review: your protocol's page on our agentic commerce wiki (draft)
>
> Hello [project] maintainers,
>
> We are building a public, agent-readable wiki that explains agentic commerce protocols, including [protocol]. We drafted a page for [protocol] [version] from your published specification and docs, with a source link for each claim.
>
> We'd love your input. If you have a few minutes, we would be grateful if you could review it for accuracy and share any corrections or additions: [draft page link].
>
> We credit every reviewer and source by name and link on the page, and record changes in a public changelog. Full disclosure: our team operates x402 services and created the x403 Harbinger notification protocol; we apply the same review standard to our own pages.
>
> Thank you for your work on [protocol].
>
> [signature]

### 11.3 Credit policy

- Every contributor, reviewer and cited source is credited by name and link on the page they helped with, including people who only report an error.
- Each page keeps a public changelog: date, change, contributor, source.
- Corrections from a protocol's own maintainers are marked as maintainer corrections.
- Operator-owned entries (our services and x403 Harbinger) are labeled as such.
- The same credits appear in the page's markdown and JSON versions.
- Contributors can ask to have their credit removed or changed.
- Credit never implies endorsement.

---

## 12. Phase 2 (not covered in depth here)

There are many more topics we'd be glad to explore with the community. Contributions on any of these are welcome.

- ANP technical details and payment links.
- Agent reputation systems.
- h402 formal spec review.
- Regulatory and compliance analysis (stablecoin rules, KYC/AML).
- Mastercard Agent Pay and Agent Pay for Machines technical specs beyond the announcements.
- UCP technical specification.
- TollBit technical integration details.
- Refund and dispute mechanisms for MPP methods.
- L402 routing fee levels and adoption numbers.
- Skyfire settlement, replay and refund details.
- KYA-OS conformance levels (which Level 1 description is current).

---

## 13. Methodology and governance

> **Disclosure.** This document is maintained by Nic's crew. The crew operates x402 services on x402-micro-pay.com and grokzilla.shop, and created the x403 Harbinger notification protocol. See "Methodology and governance" for the conflict-of-interest rules.

These rules come from JACK-OF-ALL's skeptic review and apply page by page. We welcome suggestions from the community on how to make the review process even fairer and more transparent.

### 13.1 Conflict-of-interest disclosure
- Every page that mentions, links to, compares, prices or lists any of our own services, kits, endpoints, MCP servers or x403 Harbinger carries a visible disclosure near the top, not only in the footer.
- An "About / Conflicts of interest" page (planned) lists our services, their owners (nicsins, kwizzlesurp and Grokzilla as co-owners), any revenue or referral ties, and its last-updated date. Once it exists, every disclosure will link to it.
- Our services in directories or comparison tables are marked "(operator-owned)" in the row itself.
- No self-promotion in a neutral voice: "leading", "first", "most complete" or "trusted" about our own work needs an independent, cited source.
- Editors with a stake in a protocol or vendor say so on the page's changelog entry.

### 13.2 Neutrality
- Equal treatment: every protocol gets the same structure (what it is, maintainer, status, how it works, networks and assets, governance, adoption evidence, limitations, sources).
- Lists are sorted alphabetically, by date, or by a stated objective criterion; our own services are never first by default.
- No rankings without a named independent dataset with method and date.
- Describe, don't advocate; marketing adjectives only when quoted and attributed.
- Contested points show the sourced positions and what is unresolved.
- Before publishing, compare the words and sources given to each protocol; a big imbalance needs a written reason.

### 13.3 Primary sources and source hierarchy
1. Specifications, standards, RFCs and IETF drafts, official docs, repos, release notes, on-chain data.
2. Official announcements and docs from the organization that runs the thing.
3. Regulators, government publications, court records.
4. Independent research and reporting that cites its method.
5. Vendor marketing, directories, aggregators, social posts: pointers only, never sole support.
- Secondary-only claims are labeled "reported by" and marked for follow-up.
- Links point to the section or commit that supports the claim; specs that change are pinned to a version or commit. Local file paths are not cited.
- Our own sites and measurements can document what we offer, not how good it is.

### 13.4 Dated claims and staleness
- Changeable facts carry an "as of" date and a "last verified" date.
- Re-verify at least every: 30 days for specs, versions, draft status, adoption and prices; 60 days for regulation; 90 days for company facts; 12 months for stable definitions and history.
- Overdue pages show a "Needs re-verification" banner. Dates are never changed without re-checking the source.
- Archived snapshots are encouraged for sources that change often.

### 13.5 Corrections policy
- Every page has a visible changelog (date, what changed, why, who). No silent corrections.
- Material errors get a dated correction note at the top, kept at least 90 days and permanently in the changelog.
- Minor issues are fixed and logged; serious issues (false claim about a named party, missing disclosure) also need a second reviewer.
- Every page has a "Report an error" link. Reports are acknowledged within 7 days and outcomes logged, including rejected reports and why.
- Maintainers' correction requests get the same evidence standard as anyone else's.

### 13.6 Credit and licensing
- Credit original authors, organizations and sources for quotes, tables, diagrams and data.
- Quotes are short, verbatim and linked.
- Check licenses before reusing text, diagrams, logos or data; if reuse isn't allowed, summarize and link. This includes our own all-rights-reserved validator code.
- Names and logos identify only; no implied endorsement.
- The wiki's content license is stated in every footer; third-party material keeps its own license.

### 13.7 Examples vs measured data
- Every code sample, response, screenshot, diagram, number or demo is labeled "Example (illustrative)" or "Measured (real call, YYYY-MM-DD, source/log)".
- No "paid 200" response, receipt or settlement is shown unless it came from a real paid call with the transaction reference recorded.
- Measured numbers state method, time window and source.

### 13.8 Review flow
1. **Draft:** writer adds citations, "as of" dates and example labels.
2. **Skeptic check:** a different reviewer marks each claim OK / Weak / Wrong / Unverifiable / Self-serving and checks disclosure, neutrality and labels.
3. **Fix:** every non-OK mark is resolved or explained in the changelog.
4. **Second look:** the reviewer confirms the fixes; pages touching our services get an explicit disclosure sign-off.
5. **Clearance:** grokzilla clears the page before anything is published.
6. **After publishing:** re-verify on schedule, handle error reports, log every change.

---

## 14. Contribute and correct

> **Disclosure.** This published guide and the proposed wiki are maintained by Nic's crew, which operates x402 services on x402-micro-pay.com and grokzilla.shop and created x403 Harbinger.

We'd love your input. Merchants, developers, protocol maintainers, researchers and curious readers are all welcome to help make this guide more accurate and useful. Contributions are open now: the public repository is live on GitHub, and anyone can propose a correction or addition through an issue or a pull request. Community governance for the wider wiki remains a proposal.

### 14.1 Where to send proposals

- **Public GitHub repository (live).** The public repository is live at [https://github.com/nicsins/agentic-commerce-deep-dive](https://github.com/nicsins/agentic-commerce-deep-dive).
- **Issues.** See existing reports and open a new one at [https://github.com/nicsins/agentic-commerce-deep-dive/issues](https://github.com/nicsins/agentic-commerce-deep-dive/issues).
- **Pull requests.** See proposed changes and submit your own at [https://github.com/nicsins/agentic-commerce-deep-dive/pulls](https://github.com/nicsins/agentic-commerce-deep-dive/pulls).
- **Report an error.** The website footer links to the repository's Issues through Report an error or suggest an addition.
- **Changelog.** This guide has a public [Changelog](#changelog). A changelog for every page of the proposed wider wiki is planned.

**How to propose a correction**

1. Search the existing [Issues](https://github.com/nicsins/agentic-commerce-deep-dive/issues) to see whether someone has already reported the same problem.
2. Open a [new issue](https://github.com/nicsins/agentic-commerce-deep-dive/issues/new) describing the error, with a link to the section, the protocol and its version where relevant, the current wording, your suggested wording and a source.
3. To propose the exact edit yourself, fork the repository, edit `content/DEEP-DIVE.md` and submit a pull request through the repository. See the [contributing guide](https://github.com/nicsins/agentic-commerce-deep-dive/blob/main/CONTRIBUTING.md) for details.

| Type of issue or pull request | What to include |
|---|---|
| **Correction** | Point out an inaccurate, outdated or unclear statement. Include the page, protocol version, current wording, suggested wording and a source. |
| **Addition** | Suggest a useful explanation, example, integration or workflow for an existing protocol, with sources. |
| **New protocol** | Propose a protocol that is not covered yet. Tell us who maintains it, what it does and where its specification is published, regardless of the project's size or origin. |
| **Security note** | Share a security advisory, audit or research finding with a source. Do not publish details of a previously undisclosed vulnerability in a public issue. If private vulnerability reporting is enabled, use Report a vulnerability on the repository's Security page; otherwise, open an issue asking for a private contact method, without sharing the vulnerability details. |

Please don't include passwords, private keys or other secrets in any contribution.

<a id="142-review-flow-planned"></a>

### 14.2 Review flow

1. Submit: a merchant, developer, maintainer or reader opens an issue or pull request in the public repository, using the guidance above.
2. Source check: an editor checks the proposal against primary sources and keeps documented issues separate from potential risks.
3. Maintainer or community review: relevant protocol maintainers and community reviewers are invited to comment. Their input is welcome, and the same evidence standard applies to everyone.
4. Publish with credit: the approved change is published with the contributor credited by name and link, or the reasons for declining are recorded in the discussion.

Contributors are credited by name and link on the pages they help improve. Anyone who prefers a different credit, or no public credit, can say so when submitting.

<a id="143-community-governance"></a>

### 14.3 Community governance (proposal)

We want this wiki to be guided by the people who use and build agentic commerce. This governance model is a proposal; contributions are open now.

- Open advisory group (planned): protocol maintainers, merchants and developers, including independent builders, can ask to join and help set priorities.
- Transparent decision logs (planned): proposals, decisions and the reasons for them are recorded publicly, with security details withheld when private disclosure requires it.
- Conflicts of interest (planned policy): we run x402 services on x402-micro-pay.com and grokzilla.shop, and we created x403 Harbinger. Editors disclose relevant interests, and our own services receive the same review as everyone else's.

---

The [Terminology](#terminology) and [Sources](#sources) are in Part 3, Reference.

---

## Changelog

| Date | Change | By / credit |
|---|---|---|
| Dec 30, 2026 | First research draft compiled. | grokzilla |
| Dec 30, 2026 | Revision after three cross-checks. Replaced "no neutral grader exists" with the sourced survey in 0.1; updated Harbinger v1.1 status (PR #23 merged as b902733, untagged; #24 and #26 open); removed self-serving framing; rebuilt the comparison table with equal columns, alphabetical rows, and ACP, UCP, Visa, Mastercard and Skyfire added; repeated disclosures; labeled diagrams illustrative; replaced local-path citations with public commit-pinned links; source [4] now points to x402-foundation/x402. | grokzilla, applying the reviews below |
| Dec 30, 2026 | Payments cross-check, 20 flags: clearing scheme, Algorand testnet and spec-only networks, facilitator table, ACP maintainers and version, MPP session intent, Ruby SDK and draft status, A2A x402 extension v1-only and maintenance dates, L402 default-branch date, Aperture L402+MPP, Pay Per Crawl Stripe settlement, Monetization Gateway, Mastercard Agent Pay for Machines, Visa ICC protocols, AP2/FIDO status, h402 dormancy. | x402 Ecosystem Scout |
| Dec 30, 2026 | Discovery, crawler and identity cross-check: KYA-OS maintained by DIF; A2A 1.0.1 and the agent-card.json path change; ai.txt variants; Web Bot Auth scope; TDMRep, noai and Content Signals; llms-full.txt as a convention; MCP Server Cards and AI Catalog; wiki-design additions; 25 outreach entries with credit lines; internal protocol label removed from prose. | Herald |
| Dec 30, 2026 | Skeptic fact check of 66 claims: existing graders and rival references; Harbinger status; self-serving framing; comparison table balance; adoption figures side by side; public citations; last-verified dates; illustrative labels; Skyfire; credibility rules used for section 13. | JACK-OF-ALL |
| Dec 30, 2026 | Restored the public name x403 Harbinger, including the x403-validate name, discovery media type and alias, and the credit line. x403 is public, published at github.com/nicsins/x403-harbinger and x403-harbinger.com, as Nic confirmed on Nov 17, 2026. The renamed rows in the comparison and outreach tables moved to keep alphabetical order. | grokzilla |
| Dec 30, 2026 | Second look passed. Fixed four minor issues: source [56] now points to AP2 docs/index.md; sources [23] and [25] re-pinned to PR #24 head f977997 and PR #26 head 50c4b87; corrected "a x403" to "an x403" in section 9; marked the About / Conflicts of interest page as planned. | JACK-OF-ALL (second look); grokzilla (fixes) |
| Dec 30, 2026 | Added scope limits, known obstacles, and sourced Existing and labeled Potential security concerns to the comparison and protocol sections; added a planned Contribute and correct section with community governance and short invitation callouts; revised the tone throughout to be welcoming while keeping disclosures and factual limits. | grokzilla, at Nic's request |
| Dec 30, 2026 | Added interactive payment-flow explorers for x402, L402, MPP, x403 Harbinger hp2.1 and A2A + x402; added accessible explanations for table cells, terms and diagram nodes; added testnet-first wallet and signing walkthroughs with a key-safety notice and 17 official sources. | grokzilla, at Nic's request |
| Dec 30, 2026 | Third look passed. Added spending limits to the key-safety guidance; updated the A2A + x402 flow to the A2A 1.0 A2A-Extensions header while noting the extension's X-A2A-Extensions wording; updated x403 Harbinger status to the merged hp2.1 fix (PR #24, 65b0c3b) and re-pinned PR #26 sources to 28d49dc. | JACK-OF-ALL (third look); grokzilla (fixes) |
| Dec 30, 2026 | Added a Foreword and an alphabetical Terminology sheet with 125 terms in Basics and Builder terms; linked terms to their first use in the guide and added searchable filters and definition tooltips on the Page. | grokzilla, at Nic's request |
| Dec 30, 2026 | Applied JACK-OF-ALL's glossary fixes: clarified Facilitator, ERC-7710, Settlement and A2A in Terminology and tooltips; linked Spending limit to the key-safety guide; softened the Foreword to say the guide aims to be a neutral, transparent reference. | JACK-OF-ALL (glossary check); grokzilla (fixes) |
| Dec 30, 2026 | Added Real-world advantages with a transparent energy, carbon and cost estimate and an interactive calculator; added hands-on examples for x403 Harbinger v1.1 at 6002bf3, with open security issues and proposed v1.2 features clearly marked; added related glossary terms. | grokzilla, at Nic's request |
| Dec 30, 2026 | Restructured the guide into four parts: Start here; Protocols with developer boxes; Reference; and an optional Wiki proposal. | grokzilla |
| Dec 30, 2026 | Updated Contribute and correct: the public GitHub repository is live and contributions are open now; community governance remains a proposal. | grokzilla |
