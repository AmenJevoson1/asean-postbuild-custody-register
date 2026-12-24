# Five-Minute Public Launch, OCP Submission, and UNESCO SWHID Checklist

Follow these five sequential steps from `./` once you are ready to publish the **ASEAN Post-Build Custody & Silence Register**.

---

## Step 1: Run Final Local Automated Verification (30 seconds)

```bash
cd ./asean-postbuild-custody-register-20261223
python3 tests/validate_register.py
```

Check that the script exits with code `0` and prints `OVERALL STATUS: PASS`. Open `docs/index.html` in a local browser to visually inspect all 8 record cards, search filters, APA/BibTeX copy buttons, and the Errata Payload Generator.

---

## Step 2: Create the Public GitHub Repository and Push `main` (1 minute)

1. Create a new public GitHub repository named `asean-postbuild-custody-register` under your GitHub account (`amenjevoson`) with no template files initialized.
2. Push this local directory to `main`:

```bash
git init -b main
git add .
git commit -m "Initial public release: ASEAN Post-Build Custody & Silence Register (8 verified cards)"
git remote add origin https://github.com/AmenJevoson1/asean-postbuild-custody-register.git
git push -u origin main
```

---

## Step 3: Enable GitHub Pages on `/docs` (1 minute)

1. Open `https://github.com/AmenJevoson1/asean-postbuild-custody-register/settings/pages`.
2. Under **Build and deployment**, select **Source**: `Deploy from a branch`.
3. Select **Branch**: `main`, **Folder**: `/docs`, then click **Save**.
4. Wait roughly 60 seconds and open `https://amenjevoson1.github.io/asean-postbuild-custody-register/` to verify live rendering of all 8 cards (`ASEAN-PBC-2026-001` through `ASEAN-PBC-2026-008`).
5. Ensure GitHub **Issues** remain enabled in repository settings so agencies, auditors, and researchers can file documented errata against any Record ID.

---

## Step 4: File the Two Linked Open Contracting Partnership Issues (1.5 minutes)

1. Open `https://github.com/open-contracting/infrastructure/issues/new` and paste the contents of `standards/oc4ids_infrastructure_issue.md`. Submit the issue and copy its live URL.
2. Open `https://github.com/open-contracting/extension_registry/issues/new` and paste the contents of `standards/ocds_extension_registry_issue.md`, replacing `[INSERT_OC4IDS_INFRASTRUCTURE_ISSUE_URL_AFTER_FILING]` with the URL from Step 4.1. Submit the issue and copy its live URL.
3. Edit the first issue on `open-contracting/infrastructure` to replace `[INSERT_EXTENSION_REGISTRY_ISSUE_URL_AFTER_FILING]` with the live `extension_registry` issue URL so both Open Contracting Partnership threads remain bidirectionally linked.

---

## Step 5: Mint an Instant UNESCO-Backed `ISO/IEC 18670` SWHID via Software Heritage (1 minute)

Software Heritage (partnered with UNESCO and standardized under `ISO/IEC 18670`) archives public Git repositories permanently and mints intrinsic cryptographic Software Heritage Persistent Identifiers (`SWHID`) at zero cost:

1. Visit `https://archive.softwareheritage.org/save/`.
2. Select **Origin type**: `git`.
3. Paste **Origin URL**: `https://github.com/AmenJevoson1/asean-postbuild-custody-register`.
4. Click **Submit**.
5. Once ingestion status reaches **succeeded** (typically within minutes), open the archived snapshot page on `archive.softwareheritage.org`, click **Permalinks** on the right panel, and copy the directory or revision SWHID (format: `swh:1:rev:...` or `swh:1:dir:...`).
6. Update `CITATION.cff` (`identifiers[0].value`) and `README.md` with the minted SWHID, commit, and push a clean metadata update.

---

## Optional Follow-Up: Wayback Machine Archival Capture

Capture Internet Archive Wayback Machine snapshots (`https://web.archive.org/save/`) for each cited official portal and statutory URL listed in `register/cards.json`, then replace `Pending pre-release Wayback Machine capture` with the archived URL and UTC timestamp in a dated revision commit.
