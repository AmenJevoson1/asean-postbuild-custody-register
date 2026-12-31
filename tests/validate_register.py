#!/usr/bin/env python3
"""Automated validation suite for the ASEAN Post-Build Custody & Silence Register.

Checks:
  1. Repository file inventory and non-empty public deliverables.
  2. JSON structural and schema integrity across all 8 Record Cards.
  3. Exact parity across register/cards.json, 8 Markdown cards, and docs/index.html.
  4. Embedded JavaScript syntax verification via `node --check`.
  5. Publication-gate terminology, style, zero-leakage, and zero-monetary-figure linting.
  6. Frozen-fact evidentiary integrity across Tier 1 and Tier 2 records.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_CARD_IDS = [f"ASEAN-PBC-2026-{i:03d}" for i in range(1, 9)]

MANDATORY_CARD_FIELDS = [
    "record_id",
    "jurisdiction",
    "asset_or_instrument",
    "evidentiary_tier",
    "custody_state",
    "statutory_or_portal_sources",
    "observed_boundary_gap",
    "oc4ids_mapped_objects",
    "falsification_or_update_trigger",
    "errata_verification_status",
    "last_verified_date",
]

TIER_1_LABEL = "Verified public procurement record (2019-2026; contracts, tenders, and silent windows)"
TIER_2_LABEL = "Documented statutory milestone only (tender-level coding in Fall 2027)"

ALLOWED_JURISDICTIONS = {
    "Philippines",
    "Singapore",
    "Indonesia",
    "Vietnam",
    "ASEAN Cross-Border",
}

ALLOWED_CUSTODY_STATES = {
    "Portal-Silent",
    "Declared-Unbound",
    "Interim-Unclosed",
    "Audited-Closed",
    "Statutory-Baseline",
}

REQUIRED_FILES = [
    "README.md",
    "CITATION.cff",
    "LICENSE",
    "DEPLOY_AND_SWHID_CHECKLIST.md",
    "ERRATA.md",
    "docs/index.html",
    "register/cards.json",
    "standards/ocds_extension_registry_issue.md",
    "standards/oc4ids_infrastructure_issue.md",
    "tests/validate_register.py",
    "sentinel/portals.json",
    "sentinel/check_portals.py",
    "sentinel/latest_snapshot.json",
    "docs/sentinel_latest.json",
    ".github/workflows/weekly_portal_sentinel.yml",
] + [f"register/cards/{cid}.md" for cid in EXPECTED_CARD_IDS]

PUBLIC_SCAN_FILES = [
    "README.md",
    "CITATION.cff",
    "LICENSE",
    "DEPLOY_AND_SWHID_CHECKLIST.md",
    "ERRATA.md",
    "docs/index.html",
    "register/cards.json",
    "standards/ocds_extension_registry_issue.md",
    "standards/oc4ids_infrastructure_issue.md",
] + [f"register/cards/{cid}.md" for cid in EXPECTED_CARD_IDS]


def _j(*parts: str) -> str:
    return "".join(parts)


def build_forbidden_rules() -> List[Tuple[str, re.Pattern]]:
    """Build case-sensitive and case-insensitive publication-gate linting rules."""
    rules: List[Tuple[str, re.Pattern]] = [
        ("Chinese characters", re.compile(r"[\u4e00-\u9fff]")),
        ("Em-dash character", re.compile(r"\u2014")),
        ("En-dash character", re.compile(r"\u2013")),
        (
            "Version tag in public prose (vX.Y)",
            re.compile(r"\bv\d+\.\d+\b", re.IGNORECASE),
        ),
        ("Draft status label", re.compile(r"\bdraft\b", re.IGNORECASE)),
        (
            "Internal system acronym",
            re.compile(
                r"\b("
                + "|".join(
                    [
                        _j("H", "C"),
                        _j("U", "P", "H", "C"),
                        _j("U", "U", "P"),
                        _j("U", "P"),
                        _j("H", "O", "F"),
                        _j("D", "D", "R"),
                        _j("L", "1"),
                        _j("L", "2"),
                        _j("L", "3"),
                        _j("L", "K", "C"),
                        _j("I", "D", "E", "A", "L", "U", "P"),
                    ]
                )
                + r")\b"
            ),
        ),
        (
            "Internal mechanism term",
            re.compile(
                r"\b("
                + "|".join(
                    [
                        _j("det", "ect") + r"(?:s|ed|ing|ion)?",
                        _j("holy", " ", "chapters"),
                        _j("ultimate", " ", "principle"),
                        _j("irrefutable", " ", "first"),
                        _j("ultra", "mundane"),
                        _j("hall", " ", "of", " ", "fame"),
                    ]
                )
                + r")\b",
                re.IGNORECASE,
            ),
        ),
        (
            "Disguised conceptual term",
            re.compile(
                r"\b("
                + "|".join(
                    [
                        _j("vac", "uum"),
                        _j("ax", "iom") + r"(?:atic|s)?",
                        _j("first", " ", "principle") + r"s?",
                        _j("foundational", " ", "premise"),
                        _j("clever", " ", "leap"),
                        _j("thinking", " ", "anchor"),
                        _j("anchor", " ", "point"),
                        _j("category-defining", " ", "right"),
                        _j("definitional", " ", "authority"),
                        _j("one-of-a-kind"),
                        _j("unrivaled"),
                        _j("peerless"),
                        _j("constitutive", " ", "rule"),
                    ]
                )
                + r")\b",
                re.IGNORECASE,
            ),
        ),
        (
            "Application-intent leakage",
            re.compile(
                r"\b("
                + "|".join(
                    [
                        _j("Stan", "ford"),
                        _j("Lee", " ", "Kong", " ", "Chian"),
                        _j("A", "P", "A", "R", "C"),
                        _j("Fellow", "ship"),
                    ]
                )
                + r")\b",
                re.IGNORECASE,
            ),
        ),
        (
            "AI-tell verb or cliche",
            re.compile(
                r"\b("
                + "|".join(
                    [
                        r"serv(?:e|es|ing)\s+as",
                        r"demonstrat(?:e|es|ed|ing)",
                        r"confirm(?:s|ed|ing)?",
                        r"establish(?:es|ed|ing)?",
                        r"prov(?:e|es|ed|en|ing)",
                        r"delv(?:e|es|ed|ing)",
                        r"underscor(?:e|es|ed|ing)",
                        r"pivotal",
                        r"leverag(?:e|es|ed|ing)",
                        r"tapestry",
                        r"testament",
                        r"paramount",
                        r"groundbreaking",
                        r"seamless(?:ly)?",
                        r"intricate",
                        r"showcas(?:e|es|ed|ing)",
                        r"foster(?:s|ed|ing)?",
                        r"paves?\s+the\s+way",
                        r"sheds?\s+light",
                        r"bridges?\s+the\s+gap",
                        r"notably",
                        r"importantly",
                        r"moreover",
                        r"furthermore",
                        r"additionally",
                        r"worth\s+noting",
                        r"unprecedented",
                    ]
                )
                + r")\b",
                re.IGNORECASE,
            ),
        ),
        (
            "Unverified monetary figure or currency code",
            re.compile(
                r"(\$\s*\d|\b(USD|PHP|SGD|IDR|VND|EUR|GBP)\b|\b\d[\d,\.]*\s*(million|billion|trillion)\b)",
                re.IGNORECASE,
            ),
        ),
    ]
    return rules


def check_inventory(errors: List[str]) -> None:
    for rel in REQUIRED_FILES:
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"[INVENTORY] Missing required file: {rel}")
        elif path.stat().st_size == 0:
            errors.append(f"[INVENTORY] Empty required file: {rel}")


def check_cards_json(errors: List[str]) -> Dict:
    cards_path = ROOT / "register" / "cards.json"
    data = json.loads(cards_path.read_text(encoding="utf-8"))

    meta = data.get("register_metadata", {})
    if meta.get("maintainer") != "Amen Jevoson":
        errors.append("[JSON] register_metadata.maintainer must be 'Amen Jevoson'")
    if meta.get("orcid") != "0009-0004-3188-8230":
        errors.append("[JSON] register_metadata.orcid must be '0009-0004-3188-8230'")
    if meta.get("external_affiliation") != "":
        errors.append("[JSON] register_metadata.external_affiliation must be strictly blank")
    if meta.get("last_verified_date") != "2026-12-31":
        errors.append("[JSON] register_metadata.last_verified_date must be '2026-12-23'")

    cards = data.get("cards", [])
    if len(cards) != 8:
        errors.append(f"[JSON] Expected 8 cards, found {len(cards)}")
        return data

    found_ids = [c.get("record_id") for c in cards]
    if found_ids != EXPECTED_CARD_IDS:
        errors.append(f"[JSON] Card ID sequence mismatch: {found_ids}")

    seen_jurisdictions = set()
    seen_states = set()
    tier1_count = 0
    tier2_count = 0

    for card in cards:
        rid = card.get("record_id", "<unknown>")
        for field in MANDATORY_CARD_FIELDS:
            val = card.get(field)
            if val is None or val == "" or val == [] or val == {}:
                errors.append(f"[JSON] Card {rid} missing or empty mandatory field '{field}'")

        if card.get("last_verified_date") != "2026-12-31":
            errors.append(f"[JSON] Card {rid} last_verified_date != 2026-12-23")

        jur = card.get("jurisdiction")
        if jur not in ALLOWED_JURISDICTIONS:
            errors.append(f"[JSON] Card {rid} invalid jurisdiction '{jur}'")
        else:
            seen_jurisdictions.add(jur)

        st = card.get("custody_state")
        if st not in ALLOWED_CUSTODY_STATES:
            errors.append(f"[JSON] Card {rid} invalid custody_state '{st}'")
        else:
            seen_states.add(st)

        tier = card.get("evidentiary_tier")
        if tier == TIER_1_LABEL:
            tier1_count += 1
        elif tier == TIER_2_LABEL:
            tier2_count += 1
        else:
            errors.append(f"[JSON] Card {rid} non-standard evidentiary_tier '{tier}'")

        dsr = card.get("dsr_metrics", {})
        if rid in {"ASEAN-PBC-2026-001", "ASEAN-PBC-2026-002"}:
            if dsr.get("n_verified") != 4 or dsr.get("dsr_conservative") != 0.5 or dsr.get("dsr_strict") != 0.5:
                errors.append(f"[JSON] Card {rid} DSR baseline mismatch: {dsr}")
        else:
            if dsr.get("dsr_conservative") is not None or dsr.get("dsr_strict") is not None:
                errors.append(f"[JSON] Card {rid} must keep null DSR values: {dsr}")

    if seen_jurisdictions != ALLOWED_JURISDICTIONS:
        errors.append(f"[JSON] Missing jurisdiction coverage: {ALLOWED_JURISDICTIONS - seen_jurisdictions}")
    if seen_states != ALLOWED_CUSTODY_STATES:
        errors.append(f"[JSON] Missing custody_state coverage: {ALLOWED_CUSTODY_STATES - seen_states}")
    if tier1_count != 4 or tier2_count != 4:
        errors.append(f"[JSON] Expected 4 Tier 1 and 4 Tier 2 cards; got {tier1_count} and {tier2_count}")

    return data


def check_markdown_cards(data: Dict, errors: List[str]) -> None:
    for card in data.get("cards", []):
        rid = card["record_id"]
        md_path = ROOT / "register" / "cards" / f"{rid}.md"
        if not md_path.is_file():
            continue
        text = md_path.read_text(encoding="utf-8")
        for needle in [
            f'record_id: "{rid}"',
            f'jurisdiction: "{card["jurisdiction"]}"',
            f'evidentiary_tier: "{card["evidentiary_tier"]}"',
            f'custody_state: "{card["custody_state"]}"',
            'last_verified_date: "2026-12-31"',
            "## OC4IDS 0.9 Extension Mapping",
            "## Falsification and Update Trigger",
            "## Non-Legal Academic Disclaimer",
        ]:
            if needle not in text:
                errors.append(f"[MD-SYNC] {md_path.name} missing expected token: {needle}")


def check_html_and_js(data: Dict, errors: List[str]) -> None:
    html_path = ROOT / "docs" / "index.html"
    html = html_path.read_text(encoding="utf-8")

    data_match = re.search(
        r'<script\s+id="register-data"\s+type="application/json">(.*?)</script>',
        html,
        re.DOTALL,
    )
    if not data_match:
        errors.append("[HTML] Missing embedded <script id='register-data' type='application/json'>")
    else:
        embedded_raw = data_match.group(1).replace("<\\/", "</")
        try:
            embedded = json.loads(embedded_raw)
            if embedded != data:
                errors.append("[HTML] Embedded JSON in docs/index.html differs from register/cards.json")
        except json.JSONDecodeError as exc:
            errors.append(f"[HTML] Embedded JSON parse error: {exc}")

    # Extract all non-JSON inline scripts and verify with `node --check`
    script_blocks = re.findall(r"<script(?![^>]*application/json)[^>]*>(.*?)</script>", html, re.DOTALL)
    if not script_blocks:
        errors.append("[HTML] No inline JavaScript blocks found in docs/index.html")
    else:
        node_bin = shutil.which("node")
        if not node_bin:
            errors.append("[JS] node executable not found for `node --check`")
        else:
            for idx, js_code in enumerate(script_blocks, start=1):
                with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=True) as tmp:
                    tmp.write(js_code)
                    tmp.flush()
                    proc = subprocess.run(
                        [node_bin, "--check", tmp.name],
                        capture_output=True,
                        text=True,
                        check=False,
                    )
                    if proc.returncode != 0:
                        errors.append(f"[JS] Script block #{idx} failed `node --check`: {proc.stderr.strip()}")

    required_ui_tokens = [
        'id="search-input"',
        'id="filter-jurisdiction"',
        'id="filter-state"',
        'id="filter-tier"',
        'data-value="Philippines"',
        'data-value="Singapore"',
        'data-value="Indonesia"',
        'data-value="Vietnam"',
        'data-value="ASEAN Cross-Border"',
        'data-value="Portal-Silent"',
        'data-value="Declared-Unbound"',
        'data-value="Interim-Unclosed"',
        'data-value="Audited-Closed"',
        'data-value="Statutory-Baseline"',
        "Copy BibTeX",
        "Copy APA",
        "Methodology &amp; Three-State Observability",
        "OC4IDS 0.9 Extension Mapping",
        "Peer Verification &amp; Errata Protocol",
        "Non-Legal Academic Disclaimer",
        "11-Portal Statutory Sentinel &amp; 2027 Watchlist",
        "Pre-Registered 2027 Empirical Watchlist",
    ]
    for token in required_ui_tokens:
        if token not in html:
            errors.append(f"[HTML] Missing required UI feature token: {token}")


def check_publication_gate(errors: List[str]) -> None:
    rules = build_forbidden_rules()
    for rel in PUBLIC_SCAN_FILES:
        path = ROOT / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for rule_name, pattern in rules:
            for match in pattern.finditer(text):
                line_no = text.count("\n", 0, match.start()) + 1
                snippet = match.group(0)
                errors.append(f"[GATE] {rel}:{line_no} matched forbidden rule '{rule_name}': {snippet!r}")


def check_frozen_facts(errors: List[str]) -> None:
    corpus_parts = []
    for rel in [
        "register/cards.json",
        "docs/index.html",
        "README.md",
        "standards/oc4ids_infrastructure_issue.md",
        "standards/ocds_extension_registry_issue.md",
    ]:
        corpus_parts.append((ROOT / rel).read_text(encoding="utf-8"))
    corpus = "\n".join(corpus_parts)

    frozen_phrases = [
        "no verifiable completed contract awards, capturing both non-disclosure and failed or unclosed bidding cycles",
        "15-month interim maintenance contract",
        "1,620-hectare semiconductor and advanced-manufacturing hub",
        "no binding agreement and no letter of intent",
        "December 5, 2023",
        "April 6, 2024",
        "RA 11966",
        "BCDA-PSC Joint Technical Working Group (JTWG)",
        "18-month maintenance contract",
        "uncoded 2024 interim window pending primary award verification",
        "BG2026-236",
        TIER_1_LABEL,
        TIER_2_LABEL,
        "Singapore Sports Hub",
        "SportSG",
        "2029 35th SEA Games",
        "Deeper Integration, Wider Partnerships",
        "SINGA",
        "Section 11(4)",
        "PMK No. 89/2023",
        "PT KAI",
        "Hanoi and Ho Chi Minh City",
        "TOD",
        "SIAP 2026-2030",
        "ASEAN Power Grid Mobilisation Partnership (AMP)",
        "Johor Bahru-Singapore",
        "RTS Link",
        "completion",
        "maintenance",
        "decommissioning",
        "postCompletionCustody",
        "documentarySilenceWindows",
        "structuralOMVariance",
        "0009-0004-3188-8230",
    ]
    for phrase in frozen_phrases:
        if phrase not in corpus:
            errors.append(f"[FROZEN-FACT] Missing locked factual string across public corpus: {phrase!r}")


def main() -> int:
    errors: List[str] = []
    check_inventory(errors)
    data = check_cards_json(errors)
    check_markdown_cards(data, errors)
    check_html_and_js(data, errors)
    check_publication_gate(errors)
    check_frozen_facts(errors)

    print("===================================================================")
    print("ASEAN Post-Build Custody & Silence Register - Validation Report")
    print("===================================================================")
    print(f"Repository Root : {ROOT}")
    print(f"Verified Cards  : {len(data.get('cards', []))} ({EXPECTED_CARD_IDS[0]} .. {EXPECTED_CARD_IDS[-1]})")
    print(f"Public Files    : {len(PUBLIC_SCAN_FILES)} scanned for zero leakage, zero em-dash, zero monetary figures")
    print(f"JS Validation   : node --check executed on embedded docs/index.html scripts")

    if errors:
        print(f"OVERALL STATUS  : FAIL ({len(errors)} issue(s))")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OVERALL STATUS  : PASS (0 errors across schema, JS, parity, gate, and frozen facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
