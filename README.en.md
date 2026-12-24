# Paper2Data

[Web App](https://paper2data.kniplab.com) · [English Overview](https://paper2data.kniplab.com/en) · [中文](README.md) · [Sample PDF](examples/synthetic/questionnaire-sample.pdf) · [Data Workbook](examples/synthetic/extracted-data.xlsx) · [Codebook Template](templates/codebook.csv)

**Paper2Data** is a batch recognition and structured Excel export tool for shared-layout paper questionnaires — no pre-printed OMR bubble sheets required. Import scanned PDFs or images, extract fields across batches using a shared template, verify uncertain marks page by page against the original scan, and export one clean row per completed questionnaire.

The production web service runs at [paper2data.kniplab.com](https://paper2data.kniplab.com). This open-source companion repository provides **paper survey intake/review/handover checklists**, a **two-page synthetic survey demo (`00123`)**, and a **dependency-free Python validator** for research teams.

## Reconcile the Synthetic Sample (`00123`)

Compare [page 1](examples/synthetic/page-1.png) and [page 2](examples/synthetic/page-2.png) against the [codebook workbook](examples/synthetic/codebook.xlsx). Both pages carry form ID `00123` and merge into a single row:

| form_id | format | places | enjoyment | minutes | club | club_status |
| --- | --- | --- | --- | --- | --- | --- |
| 00123 | A | A,C | 4 | | | REVIEW |

- **Leading-zero IDs**: Import `form_id` explicitly as text so `00123` is never truncated. In the [CSV mirror](examples/synthetic/extracted-data.csv), multiple-choice `"A,C"` stays in a single cell.
- **Blank vs. explicit zero**: An unanswered numeric item (`minutes`) stays empty, whereas a written `0` is preserved as `0`.
- **Ambiguous marks flagged for human review**: Because both options on the reading-club item have marks, `club` is left blank and `club_status` is flagged `REVIEW` for human adjudication rather than silently guessed.

## Run Offline Validation

Using Python 3.9+ (standard library only, zero network calls):

```sh
python3 scripts/validate.py --self-test
python3 scripts/validate.py
python3 scripts/validate.py examples/synthetic/extracted-data.csv --expected 1
```

Running `python3 scripts/validate.py --final` intentionally exits with status code `1` because `00123` still has an unresolved `REVIEW` flag — demonstrating the pre-handover quality gate. Adapt [templates/codebook.csv](templates/codebook.csv) and `scripts/validate.py` for your study's schema, and always keep real respondent files outside public repositories.

## Workflow Checklists

- [Intake & Pilot Scan](checklists/intake.md) — verify permissions, layout versions, expected pages per form, and missing-page isolation.
- [Source-Image Review & Adjudication](checklists/review.md) — separate skipped, blank, and corrected items; preserve audit trails or double-entry records.
- [Handover & Retention](checklists/handover.md) — reconcile form IDs, reopen exported files in target statistical software, and document retention/deletion schedules.

## Privacy & License

Never upload real respondent scans, personal data, or linkage keys to GitHub issues or pull requests. Before using cloud processing, review your IRB/institutional rules and the [Paper2Data Security & Data Handling Overview](https://paper2data.kniplab.com/security).

Released under the [MIT License](LICENSE).
