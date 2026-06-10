<div class="pagebreak"></div>

# Part I — Tax Reform 101: From Five Taxes to a Dual VAT, in the Time It Takes to Raise a Child

*Readers fluent in EC 132/LC 214 can skip to Part II. For everyone else, this section is the minimum viable understanding required to model anything in Brazilian consumer/internet for the next eight years.*

## 1.1 What exactly is being replaced — and why it was killing online commerce in particular

Brazil's current consumption tax stack is a five-layer accident of history: **ICMS** (a state VAT-like tax with 27 different legislations, internal rates of 17-22%, interstate rates of 4/7/12%, and an industry of special regimes), **ISS** (a municipal services tax of 2-5% across 5,570 municipalities), **PIS and Cofins** (federal contributions with two coexisting regimes — cumulative at 3.65% and non-cumulative at 9.25% — and case law thick enough to have produced the largest tax dispute in world history, the "thesis of the century" on ICMS in the PIS/Cofins base), and **IPI** (a federal manufacturing excise). Together they raise roughly **R$1.5 trillion a year — about 13% of GDP** — through mechanisms that tax exports, tax investment, cascade through supply chains, and change at state lines.

![Figure 7 — Consumption tax revenue being replaced](figures/fig04_taxes_replaced.png)

*Source: National accounts and Receita Federal data, 2024, our compilation*

Three pathologies of the old system matter disproportionately for e-commerce:

- **ICMS Substituição Tributária (ST).** For dozens of categories (beauty, electronics, auto parts, beverages), the state collects ICMS *upfront* from the manufacturer/importer on a guessed retail price (the MVA margin). Online sellers — whose realized prices are often below the guessed margin — systematically overpay and then fight for refunds. ST is also the reason category tax treatment, not logistics, has dictated many sellers' product mix.
- **DIFAL and the interstate maze.** Since e-commerce ships across state lines by default, every B2C interstate sale triggers a rate differential calculation (DIFAL) owed to the destination state, with its own registrations, guias and deadlines — multiplied by up to 27 states. This is the single largest compliance complaint of mid-sized online sellers.
- **The fiscal war.** States bid for distribution centers with ICMS credits and deferrals (Espírito Santo's FUNDAP and import benefits, Santa Catarina's TTDs, Minas Gerais' e-commerce regimes). The result: warehouse geography that optimizes tax, not delivery time — and a cost advantage available only to players big enough to negotiate it.

The system's aggregate drag is well documented: ~1,501 hours/year of compliance for a mid-size firm (Figure 1), an estimated **R$5+ trillion stock of tax litigation (~75% of GDP)**, and an efficiency loss that mainstream estimates (Ministério da Fazenda, academic studies) put at **+4% to +12% of long-run GDP** once the reform matures. Whatever the true number, the direction is uncontroversial — which is precisely why the reform passed after 30 years of failed attempts.

## 1.2 What replaces it: CBS + IBS + IS, and the design features that matter

Constitutional Amendment **EC 132/2023** (December 2023) and its first regulation, **Complementary Law 214/2025** (January 2025), create a textbook dual VAT:

![Figure 8 — From five overlapping taxes to a dual VAT + excise](figures/fig08_old_vs_new.png)

*Source: EC 132/2023, LC 214/2025, our illustration*

- **CBS** (Contribuição sobre Bens e Serviços): the *federal* leg, replacing PIS, Cofins and (in effect) IPI. Reference rate currently estimated around **9.3%**.
- **IBS** (Imposto sobre Bens e Serviços): the *state + municipal* leg, replacing ICMS and ISS, administered by a national **Comitê Gestor (CGIBS)** created definitively by **LC 227/2026** (sanctioned January 13, 2026, together with the IBS administrative-litigation rules and revenue-distribution mechanics). Reference rate currently estimated around **18.7%**.
- **IS** (Imposto Seletivo): a federal excise on goods/services harmful to health or the environment (tobacco, alcohol, sugary drinks, mining, betting…), from 2027.

Combined reference rate: the Ministry of Finance's 2024 technical estimate was **26.5%** (IBS 17.7% + CBS 8.8%); more recent estimates cluster around **~28%**, reflecting the exemptions added in Congress. Either way, Brazil lands at the **top of the world VAT table** (Figure 3) — with a constitutional "review clause" obliging rate-reduction proposals if the burden exceeds the 2024 baseline when measured in 2031.

The design features — more than the rate — are what rewires commerce:

1. **Full, immediate, financial input credits.** Anything a business buys with IBS/CBS on the invoice generates credit (the main exception: personal-use items). Credits are tied to *tax actually paid* — which is what makes split payment (below) the keystone of the system.
2. **Destination principle.** Revenue accrues to where the *buyer* is, not where the seller or warehouse is. Combined with uniform national rules, this kills the rationale for the fiscal war — and for tax-driven DC placement.
3. **Tax "por fora", visible on every invoice.** Prices and taxes decouple; e-invoices (NF-e/NFC-e/NFS-e) carry dedicated IBS/CBS fields — mandatory in layouts since **January 2026** (NT 2025.002 and successors).
4. **Split payment.** At financial settlement, the payment arrangement can segregate the tax slice and remit it directly — see Section 1.4.
5. **Differentiated regimes.** Zero rate on the national basic food basket; **60% rate reductions** for health, education, medicines, agricultural inputs, etc.; **30% reduction** for regulated professions; specific regimes for fuels, financial services, real estate, hotels; **cashback** of CBS (100%) and IBS (minimum 20%) on utilities for low-income (CadÚnico) households; a **"nanoentrepreneur"** carve-out (individuals below R$40.5k/year are not IBS/CBS taxpayers); and the continuation of Simples Nacional and the Manaus Free Trade Zone with adapted mechanics.

## 1.3 The timeline: an eight-year live migration with three cliff edges

The transition (Figure 2) is deliberately gradual, but it is not smooth — it has three discrete cliffs that matter for modeling:

**Figure 9 — Transition cheat-sheet for modeling purposes**

| Year | What changes | Why it matters for e-commerce |
|---|---|---|
| **2026** (now) | CBS 0.9% + IBS 0.1% "test rates"; amounts reported on every e-invoice (payment waived for firms compliant with reporting obligations); offsettable against PIS/Cofins | Forces every seller, platform and ERP to *run the new math in production* — the de facto certification year for the software layer |
| **2027** | **Cliff #1.** CBS at full rate; PIS/Cofins extinct; IPI zeroed (except Manaus); IS begins; **split payment goes live (opt-in, Pix/boleto first)**; Simples hybrid elections (made Sep-26) take effect | Federal leg (~9.3%) switches overnight; services and platform fees feel it first; the float starts draining |
| **2029-2032** | **Cliff #2 (a ramp).** ICMS/ISS shrink 10% per year (to 90/80/70/60% of current), IBS scales up proportionally; fiscal-war benefits melt at the same pace (compensation fund pays certified benefits) | The interstate/ST/incentive unwind — DC re-optimization, ST categories repricing, B2B credit dynamics dominate |
| **2033** | **Cliff #3.** ICMS and ISS extinct; IBS at full rate; destination principle complete | Steady state: ~28% dual VAT, world's most digitized collection system |

*Source: EC 132/2023, LC 214/2025, Receita Federal 2026 guidance, our framing*

![Figure 10 — Fiscal-war incentives phase out with ICMS itself](figures/fig16_fiscal_war.png)

*Source: EC 132/2023 (transition rules), our illustration*

A subtlety worth flagging: **2026 is not "nothing happening."** The test-rate year obliges correct IBS/CBS calculation and reporting on every document, with the waiver of payment conditional on compliance. Tax authorities are effectively running a national integration test — and building, transaction by transaction, the most granular map of seller behavior Brazil has ever had. The enforcement asymmetry of 2027+ starts with the data collected in 2026.

## 1.4 Split payment: the most consequential payments-system change since Pix

LC 214/2025 (arts. 31 et seq.) introduces **split payment**: at settlement, the payment service provider segregates the IBS/CBS amount indicated on the transaction's fiscal document and remits it directly to the tax authority, with the seller receiving the net. Receita Federal guidance and the 2026 regulation confirm a **2027 start, opt-in and phased**: initially via Pix, boleto and account transfers; cards and other arrangements in subsequent phases (~2030-31 in our base case); three operating modes ("intelligent" — reconciled against the invoice in real time, "simplified" — a fixed percentage with later true-up, and manual remittance by the buyer in B2B).

Three properties make split payment the reform's center of gravity:

- **It closes the credit-fraud loop.** Buyers' input credits become conditional on tax *actually collected* — split payment is how sellers guarantee their invoices generate usable credits, which means **B2B buyers will demand split-enabled sellers**. "Opt-in" is legally true and commercially misleading: the credit mechanics make adoption self-enforcing up the supply chain.
- **It removes the float** (Figure 4). Today a seller collects the full price and remits taxes around day 20-25 of the following month — an average **~38 days of float on ~28% of the ticket**. Split payment takes that to ~zero on covered rails. We quantify the seller-level working capital shock in Part III.
- **It runs through the marketplace stack.** In marketplace transactions, the regulation contemplates multi-party splits — tax slice, platform commission, sub-acquirer fees and seller net all carved at settlement. The entity operationally positioned to orchestrate that is the platform/PSP, not the seller. This is the technical foundation of the platform-as-tax-infrastructure thesis that runs through this report.

<div class="pagebreak"></div>

# Part II — Why Marketplaces Sit at the Epicenter

## 2.1 The collision course: a R$380bn market built partly on the seams of the old system

Brazilian e-commerce closed 2025 at roughly **R$380bn in GMV (+15% y/y)**, having compounded ~23% a year since 2019. Marketplaces intermediate an estimated 75-80% of it. Mercado Libre leads with ~47% of GMV among domestic players (~36% including cross-border platforms), followed by Shopee (~14%), Amazon (~10%), Magalu (~9%), Shein (~5%) and a long tail that includes Casas Bahia, Americanas and the May-2025 entrant TikTok Shop.

![Figure 11 — Brazil e-commerce GMV, 2019-2028E](figures/fig05_ecommerce_gmv.png)

*Source: ABComm/Conversion/NeoFeed compilations, our estimates for 2026-28*

![Figure 12 — GMV share by platform, 2025E](figures/fig06_market_share.png)

*Source: BTG Pactual and Conversion estimates as reported by press, our triangulation — treat as approximate*

It is impossible to understand the reform's impact without acknowledging an uncomfortable fact: **part of the online price advantage Brazilian consumers enjoyed over the last decade was tax-shaped.** Four seams of the old system flowed straight into marketplace economics:

1. **Regime arbitrage at the long tail.** A large share of marketplace sellers operate under Simples/MEI (we estimate ~80% of active sellers, though only ~35% of 3P GMV; Figure 15 in Part III), paying effective consumption-tax rates far below the regular regime — economically rational, legally intended, but also the foundation for widespread *under-declaration* and *CNPJ-splitting* ("pejotização do estoque") that thrived where enforcement was hard.
2. **Outright informality.** Unregistered sellers (CPF-based accounts, no invoices) historically accounted for a meaningful slice of long-tail GMV in categories like phone accessories, cosmetics and apparel — estimates vary wildly; platforms have been tightening since 2023-24, but enforcement was *the platform's choice*, not its obligation.
3. **Cross-border de-minimis.** Until mid-2024, sub-US$50 parcels entered effectively tax-free, powering Shein/Shopee/AliExpress's ~6%→~20% share gain (Figure 13). The August 2024 "taxa das blusinhas" (20% import duty + 17% ICMS) compressed but did not close the gap — and notably, the Asian platforms kept growing through it.
4. **Tax-optimized logistics.** Import benefits (ES, SC) and ST/deferral regimes (MG and others) subsidized the DC footprints of large players and import-heavy sellers alike.

![Figure 13 — Cross-border platforms' share of Brazilian e-commerce](figures/fig22_crossborder.png)

*Source: Conversion, NeoFeed, company disclosures, our estimates*

The reform systematically closes seams 2, 3 and 4, and re-prices seam 1. That is why we call this the great *replatforming*: the competitive baseline of online retail in Brazil is being reset by law, on a published schedule.

## 2.2 The platform becomes legally part of the tax chain (LC 214 arts. 22+, LC 227/2026)

The conceptual novelty of LC 214/2025 for our sector is that it defines the **digital platform** as a tax actor. A platform is in scope when it intermediates remote sales **and controls at least one essential element of the operation** — charging/payment, terms and conditions, or delivery. (Pure advertising venues and price comparators are out of scope.) Once in scope, the platform has two heads of liability:

![Figure 14 — Platform liability decision tree](figures/fig10_liability_tree.png)

*Source: LC 214/2025 arts. 22 et seq., LC 227/2026 adjustments, our illustration*

- **Substitute for foreign suppliers.** For cross-border sales intermediated by the platform, the platform itself is liable for IBS/CBS — full stop. This formalizes and extends the Remessa Conforme logic: the marketplace is the importer-of-record's tax agent, and "the seller is in Shenzhen" stops being a collection problem for the Brazilian fisc.
- **Jointly liable for non-compliant domestic sellers.** If a domestic seller fails to issue the fiscal document or is not a registered taxpayer when required, the platform answers for the unpaid IBS/CBS. **LC 227/2026 refined the drafting** to anchor the platform's exposure to the seller's documentary compliance — a relief versus broader readings of the original text, but the commercial consequence stands: *a seller without clean invoices is now a contingent liability on the platform's books.*

Add the platform's **reporting obligations** (operation-level data to tax authorities, including for transactions where it is not liable) and its central role in **split payment orchestration**, and the result is a structural reassignment: **the marketplace shifts from neutral intermediary to co-responsible tax infrastructure.** Internationally, this rhymes with the EU's DAC7/VAT e-commerce package and the US marketplace-facilitator laws — but Brazil's version is more muscular, because it couples liability with real-time settlement capture.

## 2.3 First-order consequences for how platforms run their marketplaces

We see five direct operational consequences, all of which begin before 2027:

1. **Onboarding hardens.** CPF-based selling above the nano threshold, missing CNPJs, and invoice-less listings migrate from "growth lever" to "uninsurable risk." Expect documentary KYC at e-commerce scale: regime status, invoice-issuance capability, split-payment enablement as listing prerequisites.
2. **The platform must read tax regimes.** Commission VAT crediting (Part IV), split mechanics, and liability all vary with the seller's regime (regular / hybrid / Simples / MEI / nano). Seller-regime intelligence becomes a core platform dataset — and a moat for whoever models it best.
3. **Fiscal services become a product.** Invoice issuance, regime advisory, split reconciliation, credit management: platforms can build/buy these (deepening lock-in and adding ARPU) or push sellers to third-party software (feeding the ecosystem of Part V). The big platforms will do both.
4. **Category mix gets re-screened.** Categories whose long-tail economics depended on informality or ST quirks (accessories, cosmetics resale, gray-market electronics) face GMV-at-risk reviews; categories gaining from credit mechanics (anything B2B-adjacent: MRO, office, construction materials) get investment.
5. **Compliance becomes a competitive weapon.** Once liability is symmetric across platforms, the differentiator is who can keep *more* of the long tail alive at *lower* friction — which is a data/software/fintech problem. Scale wins it.

The next two parts work through the financial mechanics for each side of the platform: first the sellers (Part III), then the platforms themselves (Part IV).
