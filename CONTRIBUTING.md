# Contributing and Co-Validation Guide

**Initiative:** ASEAN Post-Build Custody Observatory  
**Maintainer:** Amen Jevoson (ORCID: `0009-0004-3188-8230`)  
**Contact:** `AmenJevoson@gmail.com`

## 1. Who Can Contribute

The Observatory welcomes independent verification, primary-source pointers, and schema feedback from:
- Southeast Asian local-government and subnational transparency monitors (including OGP Local and CoST practitioners);
- Public-finance, administrative-law, and open-contracting researchers;
- Independent engineers and civil-society auditors tracking completed public infrastructure.

Participation carries no fee, requires no institutional contract, and confers full credit on any co-validated record card or schema issue.

## 2. How to Submit a Record Update or Co-Validation Review

Every proposed record or correction must follow four checks:
1. **Primary Source Required:** Supply a direct official URL, gazette number, tender/project ID, or archived snapshot date. Secondary news articles may flag an event for review but cannot alone close a custody state.
2. **Exact Distinction of Procurement Stage:** Label notices explicitly as *solicitation/tender*, *failed bidding*, *awarded contract*, *executed handover*, or *statutory appropriation*. Never treat an open tender as an award.
3. **JSON Schema Conformance:** Proposed `OC4IDS` extension instances must pass the automated validation suite (`tests/validate.py` in `oc4ids-postbuild-custody-extension`) with zero schema errors, zero semantic errors, and zero forbidden placeholders.
4. **Neutral, Non-Accusatory Tone:** Describe observable institutional boundaries and missing filings neutrally. Do not allege corruption, illegality, or intent absent an official judicial or Supreme Audit Institution ruling.

## 3. Co-Validation Workflow for Local Civic Partners

For subnational partners piloting post-completion monitoring on 1 to 3 completed civic assets:
1. Share public asset identifiers (name, completion year, owning authority, operating body).
2. Confirm which public procurement portal carries ongoing maintenance tenders (and whether any operating subsidiary procures on a separate corporate portal).
3. Review the Observatory's drafted OC4IDS-compatible record card and flag any factual corrections prior to public archival.

## 4. Attribution and Licensing

Contributors retain moral authorship over their verification notes and are credited by name and affiliation (if requested) on the corresponding record card. Contributions submitted to the public repositories are released under `CC-BY-4.0` (data and record cards) or `Apache-2.0` (schemas and code) unless otherwise stated.
