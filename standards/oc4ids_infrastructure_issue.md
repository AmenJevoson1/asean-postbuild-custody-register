# Proposal: Additive Post-Completion Custody, Documentary Silence Windows, and Structural O&M Variance Objects for OC4IDS 0.9

- **Target Repository**: `https://github.com/open-contracting/infrastructure/issues`
- **Cross-Linked Registry Submission**: Cross-linked issue URL to be added in the GitHub thread upon filing (`open-contracting/extension_registry`)
- **Author**: Amen Jevoson (Independent Researcher; ORCID: `0009-0004-3188-8230`)
- **Target Standard**: Open Contracting for Infrastructure Data Standard (OC4IDS 0.9)
- **Live Reference Register**: `https://amenjevoson1.github.io/asean-postbuild-custody-register/`
- **Companion Extension Repository**: `https://github.com/AmenJevoson1/oc4ids-postbuild-custody-extension`

---

## 1. Alignment with Existing OC4IDS 0.9 Coverage

Core OC4IDS 0.9 already provides lifecycle coverage past construction delivery. `project-schema.json` defines the `completion` object (`completion/endDate`, `completion/finalValue`, and `completion/finalScope`), the `projectStatus` codelist covers `maintenance`, `decommissioning`, and `decommissioned`, and completed projects can link post-construction maintenance procurements through OCDS `contractingProcesses`.

This proposal does not alter core OC4IDS semantics or claim that OC4IDS ends at construction completion. Instead, it introduces three optional, additive project-level objects (`postCompletionCustody`, `documentarySilenceWindows`, and `structuralOMVariance`) packaged in the OCDS extension layout (`extension.json`, `codelists/*.csv`, JSON Schema 07) to address three public-to-public (P2P) post-completion observability gaps documented in Southeast Asian public procurement records.

---

## 2. Three Post-Completion Modeling Gaps Addressed

### 2.1 Inter-Agency Custody Handover and Delivery-Body Dissolution (`postCompletionCustody`)

Core `parties` lists participating organizations and roles (`publicAuthority`, `procuringEntity`, `implementingAgency`), while `projectStatus: "maintenance"` flags an operating facility. Neither structure records whether formal title and recurring operational custody transferred between public entities after physical completion, whether a temporary capital-delivery committee dissolved before handover closed, whether a statutory handover deadline applies or remains uncodified, or whether a co-located industrial parcel carries an official public confirmation of no binding agreement and no letter of intent (`declaredUnbound`).

Adding `postCompletionCustody` captures `custodyStatus`, `evidenceTier`, `landholdingAuthority`, `deliveryAuthority`, `deliveryAuthorityStatus` (`active`, `dissolved`, `merged`, `mandateExpired`), `designatedSuccessor`, `currentCustodian`, `statutoryClock`, `impasseDetails`, and `bindingCommitmentState`, while referencing existing root `parties[].id` entries.

### 2.2 Verifiable Portal Silence vs. Uncollected Data (`documentarySilenceWindows`)

When a completed facility shows an empty `contractingProcesses` array during an operating year, data users cannot distinguish four distinct states: (a) records were never collected, (b) the parcel is announced but uncontracted with no built asset, (c) a maintenance tender was published without a completed award, or (d) audited public procurement portals contain no verifiable completed contract awards, capturing both non-disclosure and failed or unclosed bidding cycles (`portalSilent`).

Adding `documentarySilenceWindows` records discrete post-completion operating windows (`Period`), closed `windowState` codes (`portalDocumented`, `portalSilent`, `declaredUnbound`, `notAudited`), `procurementInstrumentType` (`completedContractAward`, `maintenanceTender`, `none`, `notAudited`), separate `verifiableContractAwardIds` and `verifiableTenderIds` arrays, `ArchiveSnapshot` pointers, and project-level Documentary Silence Ratio (DSR) metrics. Unobserved or continuous-contract rollover years stay explicitly uncoded outside the denominator rather than interpolated.

### 2.3 Audited Structural O&M Variance and Zero-Fabrication Monetary Fields (`structuralOMVariance`)

`completion/finalValue` captures capital delivery cost, while linked OCDS contracts log discrete maintenance tenders. Neither captures Supreme Audit Institution (SAI) verification of structural O&M divergence relative to feasibility baselines, nor whether a funded post-completion escrow (`escrowTriggerStatus`) or recurring operating budget ceiling (`budgetCeilingStatus`) covers ongoing upkeep.

`structuralOMVariance` pairs `saiVerification` (`saiVerified`, `saiOrganization`, `auditReportReference`, `auditPublicationDate`) with `feasibilityBaselineAnnualOM`, `observedOrAuditedAnnualOM`, `structuralVarianceRatio`, `escrowTriggerStatus`, and `budgetCeilingStatus`. Every monetary object follows a `NullableValue` contract requiring `amount: null` and an explicit `nullRationale` whenever no verified official figure exists.

---

## 3. Empirical Reference Package (ASEAN Post-Build Custody & Silence Register)

The live companion register publishes eight reproducible cards (`ASEAN-PBC-2026-001` through `ASEAN-PBC-2026-008`) separating Tier 1 verified procurement records from Tier 2 statutory milestones scheduled for tender-level coding in Fall 2027:

- **Tier 1 Verified Public Procurement Record (Philippines, 2019-2026)**: New Clark City Athletics Stadium and Aquatics Center (Capas, Tarlac), completed for the December 2019 30th SEA Games, where the organizing committee dissolved post-Games and BCDA retained landholding. Verified annual O&M windows (`N_verified = 5`: `2021`, `2023`, `2024`, `2025`, `2026`; with `2020` uncoded and `2022` uncoded as continuous-contract rollover from the 2021 18-month maintenance contract) include an 18-month contract in 2021, an uncoded 2024 interim window pending primary award verification plus a 15-month contract in 2024, `Portal-Silent` years in 2023 and 2025 ("no verifiable completed contract awards, capturing both non-disclosure and failed or unclosed bidding cycles"), a December 2025 BCDA-PSC Joint Technical Working Group (JTWG) memorandum, and a 15-month maintenance tender in 2026. Dual-metric DSR equals `DSR_conservative = 2 / 5 = 0.40` and `DSR_strict = 3 / 5 = 0.60`, with `Unclosed-Custody Ratio = 5 / 5 = 1.00`. Statutory oversight under Republic Act No. 11966 (signed December 5, 2023; IRR effective April 6, 2024) stays bounded to the private-PPP perimeter. Co-located Pax Silica (1,620-hectare semiconductor and advanced-manufacturing hub; December 2026 BCDA public confirmation of "no binding agreement and no letter of intent") is coded `Declared-Unbound` outside the DSR denominator.
- **Tier 2 Statutory Milestones (Fall 2027 Tender Coding)**: Singapore (December 2022 early DBFO PPP exit on Singapore Sports Hub and SportSG operational resumption ahead of the 2029 35th SEA Games, paired with SINGA 2021 Section 11(4) repair/maintenance borrowing exclusion and the 2027 ASEAN 60th-Anniversary Chairmanship), Indonesia (`PMK No. 89/2023` sovereign guarantee routing via `PT KAI` on Jakarta-Bandung High-Speed Rail), Vietnam (Hanoi and Ho Chi Minh City metro handover delays, municipal subsidies, and TOD pilots), and the ASEAN Cross-Border Watchlist (SIAP 2026-2030, October 2026 Singapore-World Bank AMP, and Johor Bahru-Singapore RTS Link scheduled passenger transition). Zero unverified monetary amounts appear in any record.

```json
{
  "id": "oc4ids-ph-ncc-sports-2019-2026",
  "status": "maintenance",
  "completion": { "endDate": "2019-12-11T00:00:00Z" },
  "postCompletionCustody": {
    "custodyStatus": "impasse",
    "evidenceTier": "verifiedPublicProcurementRecord",
    "landholdingAuthority": { "id": "PH-BCDA", "name": "Bases Conversion and Development Authority (BCDA)" },
    "deliveryAuthority": { "id": "PH-SEAG-OC", "name": "30th SEA Games Organizing Committee" },
    "deliveryAuthorityStatus": "dissolved",
    "designatedSuccessor": { "id": "PH-PSC", "name": "Philippine Sports Commission (PSC)" },
    "statutoryClock": { "triggerDate": "2019-12-11", "statutoryDeadline": null, "clockState": "uncodified" },
    "impasseDetails": {
      "impasseReason": "Organizing committee dissolved post-Games; BCDA retained landholding while permanent operating handover to PSC remained unclosed through 2026.",
      "coordinationMechanisms": [{ "name": "BCDA-PSC Joint Technical Working Group (JTWG)", "date": "2025-12-01", "status": "active" }]
    }
  },
  "documentarySilenceWindows": {
    "accountingUnit": "calendarYear",
    "dsrApplicability": "computed",
    "verifiedAnnualWindows": ["2021", "2023", "2024", "2025", "2026"],
    "uncodedExcludedYears": ["2020", "2022"],
    "auditedUnitsCount": 5,
    "silentUnitsCount": 2,
    "dsrConservative": 0.4,
    "dsrStrictAward": 0.6
  },
  "structuralOMVariance": {
    "assessmentStatus": "preliminaryUnverified",
    "saiVerification": { "saiVerified": false, "saiOrganization": null, "auditReportReference": null, "auditPublicationDate": null },
    "feasibilityBaselineAnnualOM": { "amount": null, "currency": null, "amountVerificationStatus": "unverifiedNotRecorded", "nullRationale": "No primary official feasibility O&M baseline figure verified in public portals." },
    "observedOrAuditedAnnualOM": { "amount": null, "currency": null, "amountVerificationStatus": "unverifiedNotRecorded", "nullRationale": "No consolidated official annual O&M audit total published across 2019-2026." },
    "structuralVarianceRatio": null,
    "escrowTriggerStatus": "absent",
    "budgetCeilingStatus": "unappropriated"
  }
}
```

---

## 4. Three Questions for OC4IDS Maintainers

1. **Extension registry packaging**: Until OC4IDS launches a dedicated extension registry, should community extensions supply `project-schema.json` merge patches alongside `extension.json` and cross-file in `open-contracting/extension_registry`, or maintain standalone package-level validation schemas?
2. **Codelist alignment**: Do the proposed `custodyStatus`, `evidenceTier`, and `windowState` codelists overlap with planned updates to core OC4IDS `projectStatus` or `partyRole` codelists?
3. **Explicit null rationales and dual DSR reporting**: Does separating `verifiableContractAwardIds` from `verifiableTenderIds` (supporting both conservative portal-silence and strict completed-award DSR) alongside `NullableValue` (`amountVerificationStatus` + `nullRationale`) align with OCP disclosure guidance?
