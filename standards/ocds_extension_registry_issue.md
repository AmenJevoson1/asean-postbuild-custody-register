# Extension Registration Proposal: Post-Build Custody, Documentary Silence, and Structural O&M Variance (`postbuild_custody`)

- **Target Repository**: `https://github.com/open-contracting/extension_registry` (Issue submission for `extensions.csv` and `extension_versions.csv`)
- **Cross-Linked OC4IDS Issue**: Cross-linked issue URL to be added in the GitHub thread upon filing (`open-contracting/infrastructure`)
- **Author**: Amen Jevoson (Independent Researcher; ORCID: `0009-0004-3188-8230`)
- **Contact URL**: `https://orcid.org/0009-0004-3188-8230`
- **Packaging Template Convention**: Modeled on `open-contracting/standard_extension_template` (`extension.json`, `codelists/*.csv`, JSON Schema 07, and reproducible documentation)
- **License**: Apache-2.0 (schema, code, and validation suite) / CC-BY-4.0 (empirical register documentation and record cards)

---

## 1. Proposed Registry Metadata (`extensions.csv` and `extension_versions.csv`)

| Registry Field | Proposed Value |
| :--- | :--- |
| `Id` | `postbuild_custody` (companion OC4IDS package identifier: `oc4ids_postbuild_custody`) |
| `Category` | `project` / `implementation` (post-completion asset stewardship and O&M monitoring) |
| `Core` | `False` (Community extension) |
| `Compatibility` | `OC4IDS 0.9` (packaged using the OCDS `extension.json` and `standard_extension_template` convention because OC4IDS currently provides no standalone formal extension registry) |
| `Extension Repository URL` | `https://github.com/AmenJevoson1/oc4ids-postbuild-custody-extension` |
| `Live Observatory Register URL` | `https://amenjevoson1.github.io/asean-postbuild-custody-register/` |
| `Companion Register Repository` | `https://github.com/AmenJevoson1/asean-postbuild-custody-register` |

---

## 2. Why This Submission Uses the OCDS Extension Registry Pattern

Core OC4IDS 0.9 already covers project completion (`completion/endDate`, `completion/finalValue`, and `completion/finalScope`), operational lifecycle statuses (`maintenance`, `decommissioning`, and `decommissioned`), and post-construction procurement links via OCDS `contractingProcesses`. Because OC4IDS currently maintains a permissive core schema without a standalone formal extension registry, official guidance directs community publishers to adopt the OCDS extension structure (`extension.json`, CSV codelists, and JSON Schema).

This submission registers a reproducible community extension packaged under that OCDS template convention and pairs it with a linked specification proposal in `open-contracting/infrastructure`. The extension keeps all core OC4IDS and OCDS fields intact (`additionalProperties: true` at root) and introduces three optional, strictly validated additive objects:

1. `postCompletionCustody`: Encodes public-to-public custody transfer after completion, temporary delivery-body dissolution (`deliveryAuthorityStatus`), landholding authority survival, statutory handover clocks, inter-agency impasse mechanisms, and `declaredUnbound` status for co-located uncontracted site parcels.
2. `documentarySilenceWindows`: Encodes audited post-completion procurement portal windows as first-class records, separating completed contract awards (`verifiableContractAwardIds`) from open maintenance tender solicitations (`verifiableTenderIds`) and verified `portalSilent` windows ("no verifiable completed contract awards, capturing both non-disclosure and failed or unclosed bidding cycles"), and computes the Documentary Silence Ratio (DSR).
3. `structuralOMVariance`: Encodes Supreme Audit Institution (SAI) verified divergence between pre-construction feasibility O&M baselines and recurring operational upkeep requirements, paired with `escrowTriggerStatus`, `budgetCeilingStatus`, and a `NullableValue` contract requiring `amount: null` and an explicit `nullRationale` whenever no verified official figure exists.

---

## 3. Package Inventory (`standard_extension_template` Checklist)

- `extension.json`: Manifest specifying `name`, `description`, `documentationUrl`, `compatibility` (`["0.9"]`), `schemas`, `codelists`, and `contactPoint`.
- `schema/postbuild-custody-schema.json`: Additive JSON Schema (2018-03 / schema 07) defining `postCompletionCustody`, `documentarySilenceWindows`, `structuralOMVariance`, `NullableValue`, and `ArchiveSnapshot`.
- `codelists/` (five closed CSV codelists with `Code,Title,Description` headers):
  - `custodyStatus.csv` (`transferred`, `interimStewardship`, `impasse`, `reassigned`, `declaredUnbound`)
  - `evidenceTier.csv` (`verifiedPublicProcurementRecord`, `documentedStatutoryMilestoneOnly`)
  - `windowState.csv` (`portalDocumented`, `portalSilent`, `declaredUnbound`, `notAudited`)
  - `escrowTriggerStatus.csv` (`activeFunded`, `triggered`, `absent`, `pendingVerification`, `notApplicable`)
  - `budgetCeilingStatus.csv` (`withinCeiling`, `breached`, `unappropriated`, `pendingVerification`, `notApplicable`)
- `register/cards.json` and `register/cards/ASEAN-PBC-2026-001.md` through `ASEAN-PBC-2026-008.md`: Eight live empirical and statutory reference cards across the Philippines (Tier 1 verified 2019-2026 New Clark City procurement sequence and co-located 1,620-hectare Pax Silica `Declared-Unbound` record) and Tier 2 ASEAN comparators (Singapore, Indonesia, Vietnam, and ASEAN Cross-Border Watchlist), with zero unverified monetary amounts.
- Automated validation suites verifying JSON Schema compliance, JS syntax, evidence-tier separation, and zero-fabrication monetary rules.

---

## 4. Requested Action from Registry Maintainers

1. Advise whether OC4IDS-targeted extensions packaged with OCDS `extension.json` manifests should be indexed directly in `open-contracting/extension_registry` (`extensions.csv` / `extension_versions.csv`) under a designated category or tracked solely through `open-contracting/infrastructure` until a formal OC4IDS registry launches.
2. Review the manifest (`extension.json`), codelist naming conventions, and schema namespace (`postbuild_custody`) for alignment with OCP extension tooling and the Extension Explorer.
3. Cross-reference review comments with the companion modeling proposal in `open-contracting/infrastructure`.
