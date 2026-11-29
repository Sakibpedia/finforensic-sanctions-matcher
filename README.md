# Sanctions List Matcher

Offline fuzzy matching of counterparty names against a user-supplied watchlist.

Part of the **Financial Forensics Suite** by S M Nazmuz Sakib: 20 offline, auditable analytical tools for banking and finance.

![Sanctions List Matcher cover](docs/cover.png)

## Scope, ethics and responsible use

This tool analyses financial data **you are authorised to process**. It runs
entirely offline, makes no network calls, and never uploads records.

- Use it for defensive investigation, internal audit and education only.
- Statistical flags are leads for a qualified human investigator, never proof
  of fraud, and never an automated basis for denying a customer service.
- Validate every model and threshold on your own data and document false
  positives before using results operationally.
- Respect applicable privacy, banking-secrecy and AML regulations.

## Windows executable

Download `finforensic-sanctions-matcher.exe` from this repository's [Releases](../../releases) page, or build it yourself with PyInstaller. No Python installation is required to run the EXE.

```powershell
.\finforensic-sanctions-matcher.exe --input transactions.csv --output report.json
```

![Demo](docs/demo.mp4)

## Run from source

```bash
pip install -e ".[test]"
python cli.py --input transactions.csv --output report.json
pytest -q
```

finforensic-sanctions-matcher.exe --input screening.csv --output matches.json --threshold 0.9

## Detailed use cases

1. Screen a counterparty export against a watchlist you already hold locally.
2. Produce a review queue of near matches with similarity scores.
3. Test matching thresholds without exposing customer data to a third party.
4. Demonstrate why fuzzy matching still requires human confirmation.

## Input format

A CSV file with columns appropriate to the analysis, or a JSON list of objects. The tool writes a JSON report with a `summary` field.

## Copyright

Copyright (c) 2026 S M Nazmuz Sakib. All rights reserved.
Contact: sakibpedia@gmail.com
Licensed under the MIT License — see [LICENSE](LICENSE).


## Full desktop application (v2.0)

This repository is a complete Windows desktop application, not just a command-line script.

### Launch the GUI

Run the `v2.0.0` EXE from Releases (or `python gui_app.py` from source). The app has
three tabs:

- **Results** — every field of the analysis report in a sortable table
- **Chart** — a native chart of the main numeric series
- **History / Cases** — every run stored in SQLite, plus saved case notes

### Persistence

Runs are stored in `finforensic-sanctions-matcher-cases.db` (SQLite) through `finforensic_core.db.CaseStore`.
The CLI accepts `--db` and `--case` so automated runs land in the same investigation file.

### Machine learning

A trained `IsolationForest` pipeline (`models/risk_model.joblib`) supplies an additional
risk score alongside the deterministic analysis. It is trained offline on synthetic
feature vectors, bundled with the EXE, and can be retrained with:

```bash
python train_model.py
```

### GUI screenshot

![Desktop application](docs/gui.png)


## Full desktop application (v3.0)

Version 3 adds the workflow features professionals asked for. It supersedes v2.

- **Configurable AML typologies** in `rules.json` (thresholds, operators, weights)
- **Alert queue** with statuses (new / investigating / escalated / closed),
  disposition, reviewer and SLA due time
- **Explanations** that combine deterministic rule hits with the trained ML score
- **Model monitoring** with Population Stability Index drift checks
- **Audit log** of every run, alert change, case note and report draft
- **Draft report** generator with a mandatory human-review disclaimer
- **Synthetic scenario generator** for rule testing and training
- **Native Tkinter GUI** with Results, Chart, Alert queue, Explanations,
  History/Cases and Model monitoring tabs

```powershell
# GUI
.\finforensic-sanctions-matcher-gui.exe

# CLI with everything enabled
python cli.py --synthetic 200 --ml --alerts --drift --case "Weekly review" `
  --report draft.html --output report.json
```

Custom rules (JSON list or `{"rules": [...]}`) can be supplied with `--rules rules.json`.

![Desktop application v3](docs/gui.png)

Copyright (c) 2026 S M Nazmuz Sakib. All rights reserved.
Contact: sakibpedia@gmail.com
