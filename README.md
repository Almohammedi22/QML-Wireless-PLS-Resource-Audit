# QML Wireless PLS Resource Audit

Data and code for the article *Quantum Machine Learning for Wireless Physical-Layer Optimization and Security: A Critical Review and Resource Audit* by A. Almohammedi, N. Hakim, R. Langar and W. Jaafar.

## Contents

Section, table and figure numbers below follow the article. The preprint numbers sections and tables with Roman numerals in the same order (for example, Section 2.3 is Section II-C).

| Path | Contents | Article |
| --- | --- | --- |
| `protocol.md` | Review protocol, the six search strings and the dated change log | Section 2 |
| `search/` | arXiv exports and recorded query strings of the 28 September 2026 searches, an API query helper, Table 2 comparison evidence and the records of the 7 November 2026 citation search | Section 2.2 |
| `workbooks/Workbook_1_Screening.xlsx` | Title and abstract screening of 751 records, including the calibration sample | Section 2.3, Fig. 2 |
| `workbooks/Workbook_2_Full_text_assessment.xlsx` | Decisions and exclusion codes for the 126 reports assessed at full text and the 14 not retrieved | Section 2.3, Fig. 2 |
| `workbooks/Full_text_earlier_comparison_2026-11-09.csv` | Earlier comparison of the 47 full-text exclusions and 15 Tier-1 decisions, with the first author's adjudication of the two disputed exclusions | Section 2.3 |
| `workbooks/Workbook_3_Extraction_and_resource_audit.xlsx` | Extraction of the 66 included studies, including the 55-study resource audit, with source pages | Section 8, Tables 11 and 12 |
| `workbooks/Workbook_4_Source_audit.xlsx` | Additional source checks and readout validation | Sections 2.4, 8 and 9 |
| `analysis/resource_analysis_miso_wiretap.py` | Shot budgets and latency for the direct and rescaled output mappings | Section 9, Tables 13 and 14 |
| `analysis/readout_sensitivity.py` | Seed, exact-sampling, loss-tail and covariance checks | Section 9 |
| `analysis/validate_readout.py` | Direct-readout validation | Section 9 |
| `analysis/gev_timing.py` | Solve time of the closed-form generalized-eigenvector beamformer at $N_t=64$ (classical reference) | Section 9.3 |
| `analysis/verify_workbook_totals.py` | Recomputes the study accounting, the citation-search counts and the reporting totals | Sections 2 and 8 |
| `analysis/second_screening_agreement.py` | Computes Reviewer A versus Reviewer B agreement and Cohen's κ for the 601 records outside the calibration sample, using the original independent decisions | Section 2.3 |
| `workbooks/Second_screening_Reviewer_B_601_records_completed_2026-12-08.xlsx` | Reviewer B's independent decisions for the 601 records; selected notes copyedited, decisions unchanged | Section 2.3 |
| `workbooks/Second_screening_reconciliation_2026-12-08.xlsx` | Calculated agreement, all 601 comparisons, 34 differences and the recorded resolution of the ten open disagreements | Section 2.3 |
| `workbooks/full_text_2026-12-08/` | The two reviewers' completed full-text forms for the seven forwarded records and their joint resolution workbook, as returned on 8 December 2026 | Section 2.3 |
| `analysis/results/` | Outputs of the reference run, including the printed shot and latency tables | |

## Corpus

The corpus comprises 66 studies described in 74 reports:

- Tier 1 (direct physical-layer security): 12 learning-based studies and three analytical proposals.
- Tier 2 (transferable physical-layer design): 40 studies.
- Tier 3 (quantum-inspired classical methods): a contextual sample of 11 studies, counted separately.

The resource audit covers the 55 Tier-1 and Tier-2 studies. Of these, 39 report a qubit count, 38 a layer count and 14 a measurement-shot budget. Four report parameter matching for at least one classical comparison. A missing value means that the study does not report the quantity; it is not evidence that the design is infeasible.

Of the 126 reports assessed at full text, 52 were excluded. Workbook 2 marks 60 rows as Exclude because eight of them are companion reports of included studies (code X8). Fourteen reports could not be retrieved.

## Reproducing the results

Requirements: Python 3 with NumPy, SciPy and openpyxl; the versions used are in `analysis/requirements.txt`. Run from `analysis/`:

```bash
pip install -r requirements.txt
python verify_workbook_totals.py --output results/workbook_totals.json
OPENBLAS_NUM_THREADS=1 python resource_analysis_miso_wiretap.py --selftest
OPENBLAS_NUM_THREADS=1 python resource_analysis_miso_wiretap.py
OPENBLAS_NUM_THREADS=1 python readout_sensitivity.py --output results/readout_sensitivity.json
OPENBLAS_NUM_THREADS=1 python validate_readout.py --output results/readout_validation.json
```

`verify_workbook_totals.py` uses only the Python standard library. It stops with an error if any total differs from the article.

The reference run uses 2,000 Rayleigh channel draws at 10 dB, seed 1234 and ten additional seeds, with Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0.

- At 64 antennas, the 5% mean-loss thresholds are about 3,234 shots for direct targets and 233 for rescaled targets.
- The rounded budgets of 3,200 and 230 shots take 320 ms and 23 ms at an assumed 100 µs per shot.
- With exact Pauli-Z variances, the thresholds are about 3,210 and 208 shots.
- Exact binomial sampling at the rounded budgets gives mean losses of 5.1% and 4.8%.

The analysis uses the known optimal beamformer as the target and an idealized product-state readout to isolate the effect of output representation on measurement cost. Training and hardware feasibility are outside its scope.

## Searches

All six searches were run on 28 September 2026. The arXiv exports and their query strings are in `search/`, together with `arxiv_search.py`, a helper for the arXiv API. The Scopus and IEEE Xplore exports are available from the authors on request.

`search/survey_comparison.md` gives the source pages behind three of the Table 2 comparisons.

A targeted citation search from the 14 Tier-1 studies of the database and seed-corpus routes followed on 7 November 2026 (change log of `protocol.md`). `search/citation_search_2026-11-07/` holds its seeds, every retrieved reference and citing paper, the merged records and the screening decisions. It added one study, reference [101] of the article.

## Review process

Two reviewers screened every database and candidate-log record. Reviewer A is the first author; Reviewer B is the second reviewer.

Both reviewers independently screened the 150-record calibration sample and agreed on 148/150 binary decisions (Cohen's κ = 0.94). Reviewer A then screened the remaining 598 database records and the three candidate-log records. Reviewer B independently screened the same 601 titles and abstracts, completing the work on 8 December 2026 without seeing Reviewer A's decisions or the included-study list. The two reviewers agreed on 577/601 decisions (96.0%; κ = 0.8560507774, rounded 0.86), with T1, T2, T3 and Unsure counted as retain. There were 24 retain/exclude disagreements and ten further differences in tier or Unsure assignments.

Of the 24 disagreements, 14 concerned records that already had a full-text or retrieval outcome. Reviewer A had excluded the other ten and Reviewer B had marked them Unsure. On 8 December 2026 the two reviewers discussed these ten. They kept the exclusions of LOG-3 (X1), R0459 (X6) and R0562 (X6) after checking the available sources, and forwarded R0108, R0135, R0255, R0302, R0319, R0528 and R0553 to full text. Each reviewer then assessed the six full texts that could be obtained on a separate form, and the two forms record the same decisions: R0255 is a Tier-3 study, R0108 and R0553 are excluded under X6, R0302 and R0528 under X10, and R0319 under X1. R0135, a book, could not be obtained and is counted as not retrieved. The completed forms are in `workbooks/full_text_2026-12-08/`. The decisions are recorded in the yellow author fields of the reconciliation workbook and in the CSV logs. The columns labelled Existing show the position before this resolution.

The original screening workbook is kept in `workbooks/archive/`. The working copy contains the same decisions and reason codes, with clearer wording in selected notes. `analysis/results/screening_note_edits_2026-12-08.csv` records every note edit. The edits do not change the agreement calculation.

Two reviewers also repeated the full-text assessment, extraction and source checks for the reports retrieved before the second screening; the decisions and values were unchanged. The earlier 62-report and 598-record comparisons are kept as historical records. The first author screened the citation-search records, and two reviewers independently repeated that screening and confirmed the decisions.

## Reproducing the two-reviewer screening comparison

From the repository root, with Python 3 and openpyxl installed:

```bash
python analysis/second_screening_agreement.py workbooks/Second_screening_Reviewer_B_601_records_completed_2026-12-08.xlsx --workbook workbooks/Workbook_1_Screening.xlsx --reconciliation analysis/results/second_screening_reconciliation.csv --json analysis/results/second_screening_agreement.json --disagreements analysis/results/second_screening_disagreements.csv --tex second_screening_values.tex
```

The CSV reconciliation log is the machine-readable record used by the helper. Keep any author decisions entered in the reconciliation workbook and CSV log consistent before recomputing status; writing a decision in one copy does not update the other automatically.

Copy the generated `second_screening_values.tex` into the Overleaf project before compiling. Do not recompute agreement using later adjudicated decisions. A category-only difference is not a binary disagreement, and an Unsure decision is not an excluded record. Input-file hashes are recorded in the JSON result.

## File names in the change log

The dated entries in `protocol.md` name the working files used at each step. Their records were consolidated into the workbooks as follows.

| Working file named in `protocol.md` | Where its records are now |
| --- | --- |
| `calibration_result.xlsx` | Workbook 1, sheet Calibration |
| `screening_reviewer_A_verified.xlsx` | Workbook 1, sheet Remaining |
| `manual_merges.csv` | Workbook 2, rows with code X8 |
| `S2_quantum_resource_audit_corrected.xlsx` | Workbook 3, rows marked S2 and sheet Excluded_first_round |
| `full_text_source_review.md` | Workbook 2, decisions and notes of the 16 records it covered |
| `search_log.csv` | Not included; available from the authors on request |
| Scopus and IEEE Xplore exports | Not redistributed under the database terms of use; available from the authors on request |
