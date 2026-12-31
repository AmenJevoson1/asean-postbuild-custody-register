# Incentive-Compatible Bilateral Handover Escrow (ICBHE): Model Multilateral Loan Covenant Term Sheet

**Document Class:** Open-Access Model Covenant Schedule (Non-Binding Technical Prototype)  
**Prepared By:** Amen Jevoson, Independent Researcher | ORCID: `0009-0004-3188-8230` | `AmenJevoson@gmail.com`  
**Observatory:** ASEAN Post-Build Custody Observatory (Open-Data Initiative)  
**Publication Date:** December 31, 2026 | **Licenses:** CC-BY-4.0 (text) / Apache-2.0 (companion code and schemas)  
**Companion Specification:** `https://doi.org/10.5281/zenodo.25789516` | Interactive Simulator: `icbhe_simulator.html`

> **Independence and Non-Endorsement Notice.** This model term sheet is an independent, zero-funding academic and technical contribution prepared solely from zero-privilege public records. It is not commissioned by, negotiated with, affiliated with, or endorsed by the Asian Development Bank (ADB), the ASEAN Infrastructure Fund (AIF), the Monetary Authority of Singapore (MAS), the Ministry of Finance of Singapore (MOF), Infrastructure Asia, or any national government or Supreme Audit Institution (SAI). Nothing herein constitutes legal, credit, procurement, or investment advice, and no allegation of misconduct is made against any authority or counterparty.

---

## 1. Facility Scope, Perimeter, and Anti-Circumvention Rule

| Term | Model Specification |
| :--- | :--- |
| **Eligible Asset Class** | Non-self-liquidating public-to-public (P2P) civic, sports, cultural, intermodal municipal, or regional-event infrastructure assets whose expected user charges do not recover full 20-to-40-year operating and maintenance (O&M) obligations and whose construction entity differs from the permanent operator. |
| **Covered Institutional Seam** | Transfers exiting temporary delivery bodies or statutory land-development authorities into downstream line ministries, national commissions, or municipal governments. Distinct from private-to-public concessions governed by Maintenance Reserve Accounts (MRAs), Present-Value-of-Revenue (PVR) contracts, decommissioning trusts, or PPP statutes such as Philippine Republic Act No. 11966 (effective IRR: April 6, 2024). |
| **Consolidated Anti-Circumvention Perimeter** | Coverage attaches at the project-originating sovereign or consolidated public-sector boundary, including state-owned enterprises (SOEs), statutory landholding agencies, and special-purpose vehicles (SPVs). Routing assets off-budget does not exempt an entity from covenant triggers (informed by Indonesia's Jakarta-Bandung High-Speed Rail guarantee shift under Ministry of Finance Regulation PMK No. 89/2023 via PT KAI). |
| **Illustrative Entry Vehicles** | Sovereign and subnational investment loans, co-financing agreements, and regional blended-finance facilities executed with multilateral development banks (such as ADB or AIF) or Singapore-anchored infrastructure structuring platforms, piloted initially on discrete assets with explicit origination-stage custody splits. |
| **Non-Retroactivity** | Applies prospectively to newly approved facilities reaching appraisal and financial close after covenant adoption; legacy unclosed assets may opt into voluntary `OC4IDS` disclosure reporting under Section 3. |

### Why Standard Concession Clauses Are Excluded from This Schedule

Conventional infrastructure safeguards rely on private equity cushions, billable user fees, or terminal site closure. None resolves simultaneous bilateral moral hazard across a public-sector boundary: upstream sponsors capture short-term inauguration credit by understating multi-decade O&M costs, while unilateral unconditional escrows allow downstream receivers to delay sign-off and convert transition reserves into recurring operating grants.

---

## 2. Operative Four-Clause ICBHE Covenant Schedule

All four clauses below operate as a single coupled package. Omitting any single clause reopens either upstream cost shifting or downstream strategic hold-up.

| Clause | Trigger / Event | Operative Mechanism | Safeguard Against Gaming |
| :--- | :--- | :--- | :--- |
| **Clause 1: Ex-Ante Capital Ring-Fencing (with Standby Option)** | Appraisal approval and financial close whenever Planned Permanent Operator != Delivery Entity. | Carve a capped, actuarially sized Lifecycle Transition Escrow out of initial project capital financing before construction disbursement. Where sovereign borrowing spreads exceed reserve yields materially, substitute an irrevocable multilateral standby liquidity facility sized to bounded transition exposure rather than idle cash. | Prevents sponsors from presenting artificially low upfront capital budgets while exporting recurring liabilities onto future treasuries; caps sovereign negative carry. |
| **Clause 2: Independent SAI Structural Trigger & Statutory Clock** | Physical completion handover inspection, OR expiry of the fixed Statutory Sign-Off Clock (e.g., 12 months post-completion, configurable per asset class). | Neither upstream sponsor nor downstream receiver may release escrowed balances unilaterally. An independent Supreme Audit Institution (SAI) audits **design-induced structural O&M variance** relative to the approved feasibility baseline. If formal acceptance stalls past the statutory clock, mandatory structural adjudication activates automatically. | Excludes discretionary post-handover payroll inflation; stops passive stalling inside indefinite inter-agency working groups (such as post-completion temporary task forces). |
| **Clause 3: Phased Conditional Release & Zero-Transfer Cutoff** | Receipt of written SAI Certification of Structural Variance exceeding the covenanted baseline threshold. | Disburse strictly in bounded annual tranches restricted to two eligible uses: (a) physical rightsizing or energy-efficiency reconfiguration that lowers recurring upkeep, or (b) audited core transitional O&M across a finite adjustment window. **Unverified handover refusals yield zero escrow transfer.** Unspent balances revert to sovereign debt retirement or treasury capital reserves upon window closure. | Eliminates the financial payoff to strategic hold-up and prevents conversion of capital reserves into permanent general-budget subsidies. |
| **Clause 4: Upstream MTEF Ceiling Linkage & EIRR Gate** | Certified structural O&M overrun attributable to appraisal understatement. | Reduce or defer the original approving agency's future discretionary capital-budget ceiling inside the Medium-Term Expenditure Framework (MTEF) proportionally to the certified variance. Pair with binding ex-ante Economic Internal Rate of Return (EIRR) appraisal gates prior to construction approval. | Targets permanent institutional budget envelopes across political cycles; blocks sponsors from padding feasibility O&M estimates because inflated O&M lowers ex-ante EIRR and screens out unviable builds. |

### Reference Baseline Context (Dimensionless Policy Anchoring)

Across verified public procurement records for the New Clark City sports precinct in the Philippines (`2021, 2023, 2025, 2026`; `2020`, `2022` rollover, and `2024` interim excluded without interpolation), permanent public-to-public custody remained unclosed across all four coded annual windows (`Unclosed-Custody Ratio = 4/4 = 1.00`), with two `Portal-Silent` years (`2023` and `2025`; `DSR_conservative = DSR_strict = 2/4 = 0.50`) even after the April 27, 2026 interim 15-month maintenance award (`BG2026-236`, expiring August 14, 2027). Co-located industrial corridor announcement `Pax Silica` (`1,620 ha`) remains coded `Declared-Unbound` following December 2026 public record disclosure of no binding agreement and no letter of intent. Zero monetary values appear in this model schedule.

---

## 3. Machine-Readable Reporting & Cross-Portal Visibility Covenant

To preserve auditability across multi-year maintenance horizons without disclosing confidential pricing or altering core data standards, borrowing entities adopt three optional additive objects aligned with `OC4IDS 0.9` (community RFC `#529`; archive `10.5281/zenodo.25680106`):

1. **`postCompletionCustody`:** Records `deliveryAuthorityStatus`, `landholdingAuthority`, `designatedSuccessor`, `custodyStatus` (`Audited-Closed`, `Interim-Unclosed`, `Portal-Silent`, `Declared-Unbound`, or `Statutory-Baseline`), and statutory clock milestones (`clockExpiryDate`, `clockState`).
2. **`documentarySilenceWindows`:** Separates verified completed contract awards from open solicitations, failed biddings, uncoded rollover years, and observable portal silence so automated databases and AI tools never flatten verified absence into missing `NULL` rows.
3. **`structuralOMVariance`:** Logs feasibility O&M baseline identifier, SAI audit date, certified variance flag, and escrow tranche release status (with optional omission of sensitive unit pricing where commercial confidentiality applies).

### Cross-Portal Handoff Pointer (`custody_portal_handoff_uri`)

Live API verification on December 29, 2026 against Singapore's official open-data procurement dataset (`data.gov.sg`, resource ID `d_acde1106003906a75c3fa052592f2fcb`, `18,464` rows) showed exact agency filters for `Sport Singapore` and `Singapore Sports Council` returning `0` rows while routine venue upkeep operates lawfully through wholly owned corporate subsidiary `The Kallang Group Pte. Ltd.` on `SESAMi World Connect 2.0`. Publishing one lightweight `custody_portal_handoff_uri` mapping statutory parent boards to subsidiary e-procurement gateways prevents automated ESG trackers and lenders from misclassifying disciplined jurisdictions as non-transparent.

### Public `ERRATA` Unlock Channel

All custody classifications remain strictly factual records of observable public filings. Any borrowing authority, ministry, SAI, or researcher may trigger reclassification exclusively by filing a primary verifiable public URI (executed handover deed, recurring budget appropriation line, Notice of Award, or statutory amendment) into the public observatory errata ledger (`ERRATA.md`).

### Live Zero-Privilege 11-Portal Probe Baseline (`2026-12-31T12:02:03Z`)

Automated monitoring distinguishes open public endpoints, automated-access HTTP gates, and legacy TLS handshake quirks without bypassing any access control:

| Portal ID | Jurisdiction | Endpoint | Access / Result | SHA-256 Prefix |
| :--- | :--- | :--- | :--- | :--- |
| `PH-BCDA-MAIN` | Philippines | `bcda.gov.ph` | `live_public` (HTTP 200) | `cc20783c4bca70fc` |
| `PH-PHILGEPS-NOTICES` | Philippines | `notices.philgeps.gov.ph` | `live_public` (HTTP 200) | `f0e8a3ef7af3f589` |
| `PH-PSC-MAIN` | Philippines | `psc.gov.ph` | `HTTP 403` access gate | `null` |
| `PH-PPP-CENTER` | Philippines | `ppp.gov.ph` | `HTTP 403` access gate | `null` |
| `PH-OFFICIAL-GAZETTE` | Philippines | `officialgazette.gov.ph` | `HTTP 403` access gate | `null` |
| `SG-GEBIZ` | Singapore | `gebiz.gov.sg` | `live_public` (HTTP 200) | `cfe4c49182b14d62` |
| `SG-SESAMI-TKG` | Singapore | `swc.sesami.online/login` | Corporate TLS self-signed chain | `null` |
| `SG-SPORTSG` | Singapore | `sportsingapore.gov.sg` | `live_public` (HTTP 200) | `66b2911e62ef35d6` |
| `SG-SSO-SINGA2021` | Singapore | `sso.agc.gov.sg` | `HTTP 403` access gate | `null` |
| `ID-JDIH-KEMENKEU` | Indonesia | `jdih.kemenkeu.go.id` | `live_public` (HTTP 200) | `7602ccda9ff2bc5c` |
| `VN-VNEPS` | Vietnam | `muasamcong.mpi.gov.vn` | Legacy TLS `DH_KEY_TOO_SMALL` | `null` |

---

## 4. Operational Risk Bounds, Conditions Precedent & Verification References

### Operational Limits and Contractual Mitigations

| Risk Channel | Failure Mode | Contractual Mitigation |
| :--- | :--- | :--- |
| **Sovereign Negative Carry** | Idle cash reserves earn less than sovereign borrowing rates, crowding out preventive upkeep or social budgets. | Cap escrow sizing to bounded rightsizing and transition exposure (never full 20-year capitalization); authorize multilateral standby liquidity facilities when borrowing spreads widen. |
| **Variable SAI Independence & Custodian Capture** | Off-treasury reserves face diversion risks or constrained national audit follow-up. | Ring-fence custody accounts under lender fiduciary controls; substitute joint external technical verification panels alongside national SAIs where constitutional autonomy or engineering audit capacity is limited. |
| **Inter-Agency Coalition Collusion** | Aligned upstream and downstream leaderships suppress overrun notices until emergency bailouts arise. | Mandate automated publication of `documentarySilenceWindows`, `clockExpiryDate`, and `ERRATA` triggers inside open project reporting feeds aligned with `OC4IDS 0.9`. |
| **SOE / Off-Budget Arbitrage** | Sponsors shift prestige assets outside core ministry budgets to dodge Clause 1 and Clause 4. | Enforce consolidated public-sector project appraisal rules inside multilateral co-financing agreements before initial disbursement. |

### Conditions Precedent to First Pilot Disbursement

1. **Entity & Custody Mapping Complete:** Written identification of upstream builder, landholding entity, intended permanent operator, and public or corporate e-procurement gateway URI (`custody_portal_handoff_uri`).
2. **Feasibility O&M Baseline Locked:** Machine-readable baseline archive hashed and linked to project identifier prior to bid award.
3. **Audit Mandate & Clock Executed:** Binding agreement designating the SAI or joint independent technical panel plus explicit statutory sign-off clock duration.
4. **Public Errata Contact Designated:** Published agency or lender focal point authorized to submit primary-source updates or award filings.

### Companion Persistent Archives (Zero-Privilege Public Access)

- **Register Archive (Data):** Jevoson, A. (2026). *ASEAN Post-Build Custody Register*. Zenodo. `https://doi.org/10.5281/zenodo.25680059`
- **Replication Package (Code):** Jevoson, A. (2026). *Clean Ledger Trilemma in ASEAN Infrastructure: Replication Materials*. Zenodo. `https://doi.org/10.5281/zenodo.25680084`
- **OC4IDS Extension Specification:** Jevoson, A. (2026). *Extending OC4IDS for Post-Build Custody*. Zenodo. `https://doi.org/10.5281/zenodo.25680106` (RFC `#529`)
- **UNCITRAL Technical Note:** Jevoson, A. (2026). *Post-Completion Procurement Perimeters and Open-Contracting Visibility (`A/CN.9/1257`)*. Zenodo. `https://doi.org/10.5281/zenodo.25789514`
- **Mechanism Design Paper:** Jevoson, A. (2026). *Bilateral Moral Hazard in Public-to-Public Asset Handovers: An Incentive-Compatible Escrow Framework for Southeast Asian Infrastructure*. Zenodo. `https://doi.org/10.5281/zenodo.25789516`
- **Preregistered Protocol:** Jevoson, A. (2026). *Pre-Registered 2027 ASEAN Post-Build Custody Forecast and Four-Country Coding Protocol*. OSF. `https://doi.org/10.17605/OSF.IO/5P6QV`

*Preparation Disclosure:* All primary portal checks, statutory boundaries, and institutional clause designs were authored and verified by Amen Jevoson. Automated language tools were used solely for structured formatting and copy-editing.
