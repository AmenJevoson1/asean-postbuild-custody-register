# ASEAN Post-Build Custody & Silence Register

**Public Open-Verification Observatory for Post-Completion Infrastructure Custody, Documentary Silence, and OC4IDS 0.9 Alignment**

- **Maintainer**: Amen Jevoson (Independent Researcher; ORCID: [0009-0004-3188-8230](https://orcid.org/0009-0004-3188-8230))
- **Live Observatory Interface**: `docs/index.html` (GitHub Pages ready: `https://amenjevoson1.github.io/asean-postbuild-custody-register/`)
- **Last Verified Date**: `2026-12-31`
- **Licensing**: Dual license (`CC-BY-4.0` for register cards, datasets, and documentation; `Apache-2.0` for static web interface and validation scripts)
- **Software Heritage Archival (ISO/IEC 18670)**: `[swh:1:snp:014918fed670b3300d95791e63d53c49fd8f9e33_VIA_ARCHIVE_SOFTWAREHERITAGE_ORG]`

---

## Non-Legal Academic Disclaimer

This register is an independent, reproducible academic and open-data observatory compiled solely from zero-privilege public records (procurement portals, statutory gazettes, agency releases, and archived public notices). It does not constitute legal, financial, or audit advice and does not allege misconduct, impropriety, or unlawful conduct by any public authority, official, or counterparty. Zero unverified monetary figures appear in any card, JSON object, table, or note. Documented errata, overlooked public award notices, statutory amendments, and peer verification records from public agencies, Supreme Audit Institutions, and researchers are actively welcomed through the Peer Verification and Errata Protocol below.

---

## 1. Observatory Scope and Three-State Observability

Major transport corridors, civic venues, and industrial zones across the Association of Southeast Asian Nations (ASEAN) have moved past physical construction into multi-decade operating and maintenance (O&M) phases. When temporary delivery bodies dissolve or user revenues fall short, public-to-public (P2P) custody transitions often remain open without dedicated multi-year operating budgets.

Standard procurement logs discard empty operating years as missing data. This register instead classifies each post-completion observation into reproducible, mutually exclusive states:

- **`Declared-Unbound`**: Announced initiatives or co-located parcels carrying official public confirmation of no binding agreement and no letter of intent. Excluded from annual Documentary Silence Ratio (DSR) denominators.
- **`Portal-Silent`**: Active post-completion operating years showing **no verifiable completed contract awards, capturing both non-disclosure and failed or unclosed bidding cycles**.
- **`Interim-Unclosed`**: Active post-completion periods where permanent custody remains unclosed while public filings record short-term maintenance contracts, open tender solicitations, or non-binding inter-agency working groups.
- **`Audited-Closed`**: Permanent operational custody backed by verified multi-year public operating budgets and Supreme Audit Institution (SAI) oversight.
- **`Statutory-Baseline`**: Statutory instruments, regulatory boundaries, or Tier 2 institutional milestones logged prior to tender-level procurement coding.

### Dual-Metric DSR Baseline (New Clark City Tier 1 Panel, 2019-2026)

Across the four verified annual O&M windows for the New Clark City Athletics Stadium and Aquatics Center (`2021`, `2023`, `2025`, `2026`; `N_verified = 4`), calendar years `2020` (uncoded post-Games transition), `2022` (uncoded continuous-contract rollover under the 2021 18-month maintenance contract), and `2024` (uncoded interim window pending primary completed-award verification) stay excluded rather than interpolated:

- **Conservative Portal-Activity DSR (`DSR_conservative`)**: `2 / 4 = 0.50` (50.0%, covering `Portal-Silent` years `2023` and `2025`).
- **Strict Completed-Award DSR (`DSR_strict`)**: `2 / 4 = 0.50` (50.0%, covering `Portal-Silent` years `2023` and `2025`; primary BCDA Notice of Award, Contract, and Notice to Proceed filings verify a 15-month interim maintenance contract under `BG2026-236`, awarded April 27, 2026 to `SAA SKY BUILDERS ONE PERSON CORPORATION` for May 15, 2026 to August 14, 2027, leaving permanent custody `Interim-Unclosed`).
- **Unclosed-Custody Ratio**: `4 / 4 = 1.00` (100.0%, zero `Audited-Closed` windows).

---

## 2. Verified Record Card Index (Strict Tier Separation)

| Record ID | Jurisdiction | Asset or Statutory Instrument | Custody State | Evidentiary Tier |
| :--- | :--- | :--- | :--- | :--- |
| [`ASEAN-PBC-2026-001`](register/cards/ASEAN-PBC-2026-001.md) | Philippines | New Clark City 2019 SEA Games Sports Precinct (2019-2026 Procurement Sequence & Inter-Agency Custody Interface) | `Interim-Unclosed` | Verified public procurement record (2019-2026; contracts, tenders, and silent windows) |
| [`ASEAN-PBC-2026-002`](register/cards/ASEAN-PBC-2026-002.md) | Philippines | New Clark City Sports Precinct Portal-Silent Annual Windows (2023 & 2025 Observability Record) | `Portal-Silent` | Verified public procurement record (2019-2026; contracts, tenders, and silent windows) |
| [`ASEAN-PBC-2026-003`](register/cards/ASEAN-PBC-2026-003.md) | Philippines | Republic Act No. 11966 & IRR (Dec 5, 2023 / Apr 6, 2024): Private-PPP Perimeter vs. P2P Boundary | `Statutory-Baseline` | Verified public procurement record (2019-2026; contracts, tenders, and silent windows) |
| [`ASEAN-PBC-2026-004`](register/cards/ASEAN-PBC-2026-004.md) | Philippines | Co-Located Pax Silica Industrial Hub (1,620-Hectare Declared-Unbound Record, Dec 2026) | `Declared-Unbound` | Verified public procurement record (2019-2026; contracts, tenders, and silent windows) |
| [`ASEAN-PBC-2026-005`](register/cards/ASEAN-PBC-2026-005.md) | Singapore | Singapore Sports Hub Early DBFO PPP Exit, SportSG Resumption, SINGA 2021 Sec. 11(4) & 2029 35th SEA Games | `Audited-Closed` | Documented statutory milestone only (tender-level coding in Fall 2027) |
| [`ASEAN-PBC-2026-006`](register/cards/ASEAN-PBC-2026-006.md) | Indonesia | Jakarta-Bandung High-Speed Rail Sovereign Guarantee Routing via PT KAI under PMK No. 89/2023 | `Statutory-Baseline` | Documented statutory milestone only (tender-level coding in Fall 2027) |
| [`ASEAN-PBC-2026-007`](register/cards/ASEAN-PBC-2026-007.md) | Vietnam | Hanoi & Ho Chi Minh City Urban Rail Systems (Handover Delays, Municipal Subsidies & TOD Pilots) | `Statutory-Baseline` | Documented statutory milestone only (tender-level coding in Fall 2027) |
| [`ASEAN-PBC-2026-008`](register/cards/ASEAN-PBC-2026-008.md) | ASEAN Cross-Border | 2026-2027 Chairmanship Handover Watchlist (SIAP 2026-2030, Oct 2026 SG-World Bank AMP & Johor Bahru-Singapore RTS Link) | `Statutory-Baseline` | Documented statutory milestone only (tender-level coding in Fall 2027) |

---

## 3. OC4IDS 0.9 Alignment and Additive Objects

Core Open Contracting for Infrastructure Data Standard (OC4IDS 0.9) already covers project completion (`completion/endDate`, `completion/finalValue`, and `completion/finalScope`), tracks `maintenance` and `decommissioning` / `decommissioned` statuses, and links discrete maintenance contracts via `contractingProcesses`. This register maps three additive, optional project-level objects without modifying core OC4IDS semantics:

1. `postCompletionCustody`: Inter-agency custody transfer, temporary delivery-body dissolution, statutory handover clocks, impasse coordination mechanisms, and `declaredUnbound` parcel declarations.
2. `documentarySilenceWindows`: Audited post-completion procurement portal windows separating completed awards, published maintenance tenders, uncoded rollover years, and `portalSilent` years, paired with dual-metric DSR reporting.
3. `structuralOMVariance`: SAI-verified divergence between feasibility O&M baselines and recurring operational requirements, with explicit `null` monetary containers whenever primary verified amounts are unavailable.

Ready-to-file Open Contracting Partnership community proposals reside under `standards/`:
- [`standards/ocds_extension_registry_issue.md`](standards/ocds_extension_registry_issue.md) (for `open-contracting/extension_registry`)
- [`standards/oc4ids_infrastructure_issue.md`](standards/oc4ids_infrastructure_issue.md) (for `open-contracting/infrastructure/issues`)

---

## 4. Peer Verification and Errata Protocol

Every card carries an explicit `falsification_or_update_trigger` naming the exact public-record event that updates or overturns its state label. Public agencies, Supreme Audit Institutions (COA, AGO Singapore, BPK, SAV), procurement portal administrators, and academic researchers are invited to submit documented errata by:

1. Opening a public GitHub Issue referencing the exact `record_id` (for example, `ASEAN-PBC-2026-002`), or using the built-in Errata Payload Generator inside `docs/index.html`.
2. Attaching a verifiable primary source URL (procurement portal Notice of Award, executed transfer deed, statutory gazette, or official audit report) and optional Wayback Machine snapshot URL.
3. Verified errata update the card's `custody_state`, `statutory_or_portal_sources`, `errata_verification_status`, and `last_verified_date` with a public revision log.

---

## 5. Repository Layout and Automated Validation

```text
asean-postbuild-custody-register-20261223/
├── README.md
├── CITATION.cff
├── LICENSE
├── DEPLOY_AND_SWHID_CHECKLIST.md
├── docs/
│   └── index.html
├── register/
│   ├── cards.json
│   └── cards/
│       ├── ASEAN-PBC-2026-001.md
│       ├── ...
│       └── ASEAN-PBC-2026-008.md
├── standards/
│   ├── ocds_extension_registry_issue.md
│   └── oc4ids_infrastructure_issue.md
└── tests/
    └── validate_register.py
```

Run the zero-dependency validation harness locally with Python 3.9+ and Node.js:

```bash
python3 tests/validate_register.py
```

---

## 6. Citation

Cite this register using `CITATION.cff`:

> Jevoson, A. (2026). *ASEAN Post-Build Custody & Silence Register* [Open-verification dataset and static observatory]. Independent Researcher. ORCID: 0009-0004-3188-8230. Licenses: CC-BY-4.0 (data and documentation) and Apache-2.0 (software).

## 6. Persistent Archives and Companion Outputs (6 DOIs)

- **ASEAN Post-Build Custody Register (Release 1.0.0)**: `https://doi.org/10.5281/zenodo.25680059`
- **Clean-Ledger Trilemma Replication (Release 1.0.0)**: `https://doi.org/10.5281/zenodo.25680084`
- **OC4IDS Post-Build Custody Extension (Release 1.0.0)**: `https://doi.org/10.5281/zenodo.25680106` (RFC `#529`: `https://github.com/open-contracting/infrastructure/issues/529`)
- **Post-Completion Procurement Perimeters Technical Note (UNCITRAL A/CN.9/1257)**: `https://doi.org/10.5281/zenodo.25789514`
- **Bilateral Moral Hazard Working Paper (ICBHE)**: `https://doi.org/10.5281/zenodo.25789516`
- **Pre-Registered 2027 Forecast and Coding Protocol (OSF)**: `https://doi.org/10.17605/OSF.IO/5P6QV`
- **Public Revision Log**: See [`ERRATA.md`](ERRATA.md).

## Interactive Calibration Tool & Model Covenant Term Sheet

- **Live 11-Portal Sentinel Snapshot (`docs/sentinel_latest.json`):** Zero-privilege live HTTP check recorded `2026-12-31T12:02:03Z` (`5` live HTTP 200 endpoints with SHA-256 header digests, `4` HTTP 403 automated-access gates, `2` TLS handshake exceptions recorded verbatim).
- **Interactive ICBHE Bilateral Handover Simulator (`docs/icbhe_simulator.html`):** Zero-dependency dimensionless browser tool comparing Status Quo, Unilateral Unconditional Escrow, and the four-clause ICBHE model across six sliders and three institutional presets.
- **Model Multilateral Loan Covenant Term Sheet (`standards/icbhe_multilateral_covenant_term_sheet.md` & `docs/Amen_Jevoson_ICBHE_Loan_Covenant_Term_Sheet_20261231.pdf`):** Four-page non-binding open-access technical schedule pairing ICBHE clauses with `OC4IDS` reporting and `custody_portal_handoff_uri` visibility pointers.
