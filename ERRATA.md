# Public Errata Log

All substantive corrections to this register are recorded below with dates and primary public-record references. Zero monetary values appear in this log.

## Entry E-2026-12-31-01 (New Clark City `BG2026-236` Classification Update)

- **Affected Records**: `ASEAN-PBC-2026-001`, `ASEAN-PBC-2026-002`, `README.md`, `docs/index.html`, `register/cards.json`
- **Previous Coding (2026-12-23)**: Calendar year `2026` was coded as `VERIFIED_TENDER_SOLICITATION / Interim-Unclosed` based on the February 2026 solicitation notice for `BG2026-236`, yielding `DSR_strict = 3 / 4 = 0.75`.
- **Updated Coding (2026-12-31)**: Primary BCDA public-portal filings document an executed 15-month interim maintenance contract under `BG2026-236` (Notice of Award dated April 27, 2026 to `SAA SKY BUILDERS ONE PERSON CORPORATION`; Notice to Proceed operating term May 15, 2026 to August 14, 2027). Calendar year `2026` is updated to `VERIFIED_CONTRACT_AWARD / Interim-Unclosed`.
- **Metric Impact**:
  - `DSR_conservative`: unchanged at `2 / 4 = 0.50` (`2023` and `2025` remain `Portal-Silent`).
  - `DSR_strict`: revised from `3 / 4 = 0.75` to `2 / 4 = 0.50`.
  - `Unclosed-Custody Ratio`: unchanged at `4 / 4 = 1.00` (permanent public-to-public custody transfer remains open past August 14, 2027).
- **Non-Interpolation Policy**: Calendar years `2020`, `2022` rollover, and `2024` interim remain excluded from `N_verified`.
- **Primary Portal Reference**: `https://bcda.gov.ph/bids/procurement-operations-and-maintenance-service-provider-new-clark-city-sports-facilities`
