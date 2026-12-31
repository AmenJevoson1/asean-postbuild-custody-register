---
record_id: "ASEAN-PBC-2026-002"
jurisdiction: "Philippines"
iso3: "PHL"
asset_or_instrument: "New Clark City Sports Precinct Portal-Silent Annual Windows (2023 and 2025 Observability Record)"
evidentiary_tier: "Verified public procurement record (2019-2026; contracts, tenders, and silent windows)"
tier_code: "Tier 1"
custody_state: "Portal-Silent"
observation_window: "2023 and 2025 (within 2019-2026 panel)"
last_verified_date: "2026-12-31"
maintainer: "Amen Jevoson (Independent Researcher, ORCID: 0009-0004-3188-8230)"
license: "CC-BY-4.0"
---

# ASEAN-PBC-2026-002: New Clark City Sports Precinct Portal-Silent Annual Windows (2023 and 2025 Observability Record)

| Field | Value |
| :--- | :--- |
| `record_id` | `ASEAN-PBC-2026-002` |
| `jurisdiction` | Philippines (`PHL`) |
| `asset_or_instrument` | New Clark City Sports Precinct Portal-Silent Annual Windows (2023 and 2025 Observability Record) |
| `evidentiary_tier` | Verified public procurement record (2019-2026; contracts, tenders, and silent windows) |
| `custody_state` | `Portal-Silent` |
| `observation_window` | 2023 and 2025 (within 2019-2026 panel) |
| `linked_ledger_ids` | `NCC-2023`, `NCC-2025`, `NCC-2026` |
| `errata_verification_status` | Tier 1 observability record verified from public portal queries (2023 and 2025); open for documented agency or peer errata submitting overlooked completed award notices. |
| `last_verified_date` | `2026-12-31` |

## Executive Summary

Isolates the two verified Portal-Silent operating years (2023 and 2025) on public procurement portals for the New Clark City Athletics Stadium and Aquatics Center. Treats portal absence as an explicit observability category rather than missing data and records both conservative (0.50) and strict completed-award (0.50) Documentary Silence Ratio (DSR) bounds.

## Observed Boundary Gap

In standard procurement databases, an empty award ledger during an active operating year is indistinguishable from uncollected data. In 2023 and 2025, public portals for the New Clark City sports precinct show no verifiable completed contract awards, capturing both non-disclosure and failed or unclosed bidding cycles. Separating completed awards (2021), interim short-term awards (a 15-month interim maintenance contract under BG2026-236 in 2026), uncoded transition, rollover, or interim years (2020, 2022, 2024), and Portal-Silent windows (2023, 2025) makes disclosure gaps reproducible without inferring motive or fabricating outlays.

## Verified Timeline and Window Classification

| Period | Classification | Public Record Note |
| :--- | :--- | :--- |
| `2023` | `NO_VERIFIABLE_COMPLETED_AWARD / Portal-Silent` | Audited public portals show no verifiable completed contract awards, capturing both non-disclosure and failed or unclosed bidding cycles. |
| `2025` | `NO_VERIFIABLE_COMPLETED_AWARD / Portal-Silent` | Audited public portals show no verifiable completed contract awards, capturing both non-disclosure and failed or unclosed bidding cycles. |
| `2026 (Sensitivity Comparison)` | `VERIFIED_CONTRACT_AWARD / Interim-Unclosed` | Primary BCDA records document a 15-month interim maintenance contract under BG2026-236 (awarded April 27, 2026; term May 15, 2026 to August 14, 2027); excluded from both DSR_conservative (2/4 = 0.50) and DSR_strict (2/4 = 0.50) while remaining Interim-Unclosed. |

## Documentary Silence Ratio (DSR) Metrics

- **Applicability**: `computed`
- **Verified Annual Windows (`N_verified`)**: `4`
- **Conservative Portal-Activity DSR (`DSR_conservative`)**: `0.50`
- **Strict Completed-Award DSR (`DSR_strict`)**: `0.50`
- **Unclosed-Custody Ratio**: `1.00`
- **Methodological Note**: DSR_conservative = 2 / 4 = 0.50 (2023, 2025 Portal-Silent); DSR_strict = 2 / 4 = 0.50 (2023 and 2025 Portal-Silent; 2026 interim award executed April 27, 2026 under BG2026-236). Unobserved 2020, continuous-contract rollover 2022, and interim 2024 remain uncoded.

## Statutory and Public Portal Sources

| Authority | Portal or Gazette | Document Scope | Official URL | Archival Status |
| :--- | :--- | :--- | :--- | :--- |
| Philippine Government Electronic Procurement System (PhilGEPS) | PhilGEPS 2023 and 2025 Sports-Venue Award Queries | Zero verifiable completed contract awards for New Clark City sports precinct maintenance in calendar years 2023 and 2025. | https://notices.philgeps.gov.ph | Pending pre-release Wayback Machine capture (checklist IDs WB-PHL-03, WB-PHL-06) |
| Bases Conversion and Development Authority (BCDA) | BCDA Bids and Awards Public Archive (2023 and 2025) | Corroborating portal check showing no verifiable completed contract awards in 2023 and 2025, distinct from the verified Dec 2021 18-month O&M award (Jan 2022-Jun 2023) and the 15-month interim maintenance contract under BG2026-236 (awarded Apr 27, 2026; term May 15, 2026 to Aug 14, 2027). | https://bcda.gov.ph | Pending pre-release Wayback Machine capture (checklist IDs WB-PHL-03, WB-PHL-06) |

## OC4IDS 0.9 Extension Mapping

**Core OC4IDS 0.9 Alignment**: Complements core OC4IDS 0.9 contractingProcesses, where an empty array alone cannot distinguish uncollected data, failed bidding, open solicitations, and verified portal absence.

**Mapped Additive Objects**:
- `documentarySilenceWindows (windowState: portalSilent for 2023 and 2025; verifiableContractAwardIds: []; procurementInstrumentType: none; archiveSnapshots linked to portal query captures)`
- `postCompletionCustody (links portal silence windows directly to ongoing Interim-Unclosed stewardship on BCDA-held land)`

## Falsification and Update Trigger

Reclassify either 2023 or 2025 from Portal-Silent to Interim-Unclosed (and lower DSR_conservative accordingly) if a primary PhilGEPS Notice of Award, BCDA executed maintenance contract, or COA-verified multi-year contract extension covering that full calendar year is published with verifiable identifiers.

## Peer Verification and Errata Protocol

**Current Status**: Tier 1 observability record verified from public portal queries (2023 and 2025); open for documented agency or peer errata submitting overlooked completed award notices.

Public agencies, Supreme Audit Institutions, procurement portal administrators, and independent researchers may submit documented errata, overlooked award notices, statutory amendments, or Wayback Machine archival links citing this Record ID (`ASEAN-PBC-2026-002`).

## Reproducible Citation

**APA**:
> Jevoson, A. (2026). ASEAN-PBC-2026-002: New Clark City Sports Precinct Portal-Silent Annual Windows (2023 and 2025 Observability Record) [Record card]. *ASEAN Post-Build Custody & Silence Register*. ORCID: 0009-0004-3188-8230. Last verified 2026-12-31.

**BibTeX**:
```bibtex
@misc{asean_pbc_2026_002,
  author       = {Jevoson, Amen},
  title        = {ASEAN-PBC-2026-002: New Clark City Sports Precinct Portal-Silent Annual Windows (2023 and 2025 Observability Record)},
  howpublished = {ASEAN Post-Build Custody \& Silence Register},
  year         = {2026},
  note         = {ORCID: 0009-0004-3188-8230; Last verified: 2026-12-31; License: CC-BY-4.0}
}
```

## Non-Legal Academic Disclaimer

Academic and open-data record compiled solely from public filings; does not constitute legal advice or allege misconduct. Portal-Silent records observable absence of verifiable completed awards without inferring intent. This register is an independent, reproducible academic and open-data observatory compiled solely from zero-privilege public records (procurement portals, statutory gazettes, agency releases, and archived public notices). It does not constitute legal, financial, or audit advice and does not allege misconduct, impropriety, or unlawful conduct by any public authority, official, or counterparty. Documented errata, archival updates, and peer verification records from public agencies, Supreme Audit Institutions, and researchers are actively welcomed.
