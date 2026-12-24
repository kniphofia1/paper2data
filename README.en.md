# Paper survey codebook and review checklist

[中文](README.md) · [Sample PDF](examples/synthetic/questionnaire-sample.pdf) · [Data workbook](examples/synthetic/extracted-data.xlsx) · [Codebook template](templates/codebook.csv)

Keep one row per completed form, even when a form spans several scans. Use these checklists for a manual entry pilot, independent double entry or a shared-layout extraction workflow. The two-page reading survey is entirely synthetic. Its preset answers demonstrate a review convention and cannot measure recognition accuracy.

## Reconcile the sample

Compare [page 1](examples/synthetic/page-1.png) and [page 2](examples/synthetic/page-2.png) against the [workbook dictionary](examples/synthetic/codebook.xlsx). Both pages belong to form `00123`.

| form_id | format | places | enjoyment | minutes | club | club_status |
| --- | --- | --- | --- | --- | --- | --- |
| 00123 | A | A,C | 4 | | | REVIEW |

Import the ID as text. In the [CSV mirror](examples/synthetic/extracted-data.csv), the quoted value `"A,C"` occupies one cell. A blank reading time is missing, while an explicit zero is a valid response. Both club choices have marks. Leave the answer blank and flag it for adjudication. The sample therefore passes draft checks and fails the final handover check.

## Run locally

From the repository root, use Python 3.9+ with its standard library. No installation of external packages, account or network access is needed.

```sh
python3 scripts/validate.py --self-test
python3 scripts/validate.py
python3 scripts/validate.py examples/synthetic/extracted-data.csv --expected 1
```

The default check compares the two bundled XLSX files, CSVs and [four-file ZIP](examples/synthetic/synthetic-demo.zip). Expect one form and one pending review. Run `python3 scripts/validate.py --final` to see the deliberate rejection with exit code 1. For another UTF-8 CSV with this exact schema, use `python3 scripts/validate.py my-data.csv --expected 120 --final`. Replace 120 with the count from your intake log. Keep real records outside the repository.

The validator checks column order, row count, five-digit text IDs, uniqueness, allowed choices, multiple-choice order, scale range, whole minutes and unresolved answers. Its workbook reader is limited to the bundled examples. Adapt the dictionary, code and tests together for different missing-value policies, skip logic or composite keys. No script here verifies page ownership or the correctness of a human decision.

## Before release

- [Intake](checklists/intake.md) — document permission, layout versions, page counts and exceptions. Isolate missing or out-of-order pages before grouping.
- [Review](checklists/review.md) — compare every page with the source. Keep original values, decisions and reviewer records. Retain independent entry when the study requires it.
- [Handover](checklists/handover.md) — reconcile IDs, reopen files in the recipient’s software and record retention or return dates.

The checklists include Chinese working forms and English decision notes. Maintained by the [Paper2Data](https://paper2data.kniplab.com) project team. The synthetic files match its [case study](https://paper2data.kniplab.com/case-study). No purchase is required. Never upload real survey responses, identifying scans or linkage keys to a public repository or issue. Confirm your study’s handling rules before using cloud processing. See the [data handling overview](https://paper2data.kniplab.com/security).

Released under the [MIT License](LICENSE).
