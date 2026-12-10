# Screening comparison and resolution of disagreements

Updated 8 December 2026.

## Screening results

Two reviewers screened these 601 titles and abstracts independently. Reviewer A (the first author) made the initial decisions. Reviewer B, the second reviewer, applied the same eligibility rules without seeing Reviewer A's decisions or the included-study list, and finished on 8 December 2026. Reviewer B's original workbook is kept in `workbooks/archive/`. In the working copy, 156 notes were edited for clarity, and the note-edit log keeps both versions.

| Measure | Result |
| --- | ---: |
| Records | 601 |
| Include-or-exclude agreements | 577 (96.0%) |
| Include-or-exclude disagreements | 24 |
| Cohen's kappa | 0.8560507774 (0.86 rounded) |
| Further differences in tier or Unsure assignments | 10 |
| Exact agreement across all five decisions | 567 |

T1, T2, T3 and Unsure count as retain for the binary calculation. Retain means further assessment, not final inclusion. Expected agreement is 72.2587%.

| Reviewer A (initial) | Reviewer B: retain | Reviewer B: exclude | Total |
| --- | ---: | ---: | ---: |
| Retain | 88 | 13 | 101 |
| Exclude | 11 | 489 | 500 |
| Total | 99 | 502 | 601 |

The 150-record calibration, screened by the same two reviewers, is reported separately: 148/150 agreements, kappa 0.9397590361 (0.94 rounded).

The calculation uses the original independent decisions. The resolution below does not change it.

## How the disagreements were resolved

Fourteen of the 24 binary disagreements concern records that already had a full-text or retrieval outcome in Workbook 2. One of them, R0626, is recorded as unavailable.

In the other ten, Reviewer A had excluded the record and Reviewer B had marked it Unsure. On 8 December 2026 the two reviewers discussed each one. Where the title, abstract and available sources settled eligibility, they kept the exclusion. Otherwise they forwarded the record to full text, as the protocol requires.

| ID | Screening outcome | Full-text outcome | Basis |
| --- | --- | --- | --- |
| LOG-3 | Exclude X1 confirmed | n/a | Author-posted abstract: rendering-task offloading, blockchain consensus and computation allocation |
| R0459 | Exclude X6 confirmed | n/a | Public preprint, Secs. 4.5 and 5.1–5.2: drug delivery and UAV search or coverage (published version not obtained) |
| R0562 | Exclude X6 confirmed | n/a | Full text, Secs. 2.1 and 2.3: UAV telemetry anomaly detection |
| R0108 | Forwarded | Exclude X6 | Vehicle navigation, drone path planning and language-model benchmarks; no radio PHY task (PDF p. 3, Sec. III.B–E; pp. 3–5, Sec. IV) |
| R0135 | Forwarded | Not retrieved | Book and relevant chapters not obtained; no exclusion code |
| R0255 | Forwarded | T3 | Quantum-inspired resource-block assignment and transmit power on classical hardware, rate and energy objective, under boundary C (pp. 3475–3479, Secs. III.G–VI.B, Eqs. (15)–(25), (34), (37), (41); p. 3481, Sec. VII.D) |
| R0302 | Forwarded | Exclude X10 | HHL matrix inversion and QFT beamforming are fixed routines, not a trained model (pp. 1290–1291, Secs. III–IV) |
| R0319 | Forwarded | Exclude X1 | Edge-computing task allocation and prioritization (PDF pp. 2–5, Secs. III–IV) |
| R0528 | Forwarded | Exclude X10 | Per-instance optimization of combiner and RIS settings; association variables do not allocate time (pp. 5968–5971, Sec. III.A–B, Algorithms 1–2) |
| R0553 | Forwarded | Exclude X6 | State control in an edge cyber-physical system, including a smart grid (PDF pp. 3–5, Secs. V–VIII) |

Each reviewer assessed the six obtainable full texts on a separate form, and the two forms record the same decisions. The completed forms and the joint resolution workbook are in `workbooks/full_text_2026-12-08/`.

## Effect on the corpus

R0255 joins Tier 3, and the other referrals add five full-text exclusions and one unretrieved report.

| Count | Before | After |
| --- | ---: | ---: |
| Records forwarded to full text | 126 | 133 |
| Records excluded at title and abstract | 625 | 618 |
| Reports sought | 133 | 140 |
| Reports assessed | 120 | 126 |
| Reports not retrieved | 13 | 14 |
| Reports excluded at full text | 47 | 52 |
| Included studies (T1 / T2 / T3) | 65 (15 / 40 / 10) | 66 (15 / 40 / 11) |
| Reports of included studies | 73 | 74 |

The 55-study resource audit is unchanged, because Tier-3 studies are outside its denominators.

## Where the decisions are recorded

- Workbook 1, sheet Master: working decisions, source-check notes and review dates. Sheet Remaining still holds Reviewer A's initial decisions.
- Workbook 2, rows 142 to 148, and the Retrieval log for R0135.
- Workbook 3: R0255 in Audit, Corpus, Evidence, Reference numbers and Correction_log.
- Reconciliation workbook and `analysis/results/second_screening_reconciliation.csv`, `second_screening_differences_34.csv` and `second_screening_author_actions.csv`: the author fields. The Existing columns keep the position before the resolution.

## Extraction of R0255

R0255 was extracted from its full text with page locations for every value (Workbook 3, sheets Audit and Evidence). Three reporting issues are recorded in sheet Flags: Qiskit and PennyLane are named as tools although no quantum circuit is described; the abstract's 32% and 28% gains name no baseline; and convergence is given as 118, about 130 and about 180 episodes in different places. R0135 can be reassessed if the book becomes available.

## Audit records

The repository contains Reviewer B's original workbook, the copyedited working workbook, all 601 comparisons, the 34-row reconciliation log, the author decisions and a log of every note edit. Exact rational arithmetic, a separate scikit-learn calculation and the spreadsheet formulas give the same kappa. Public source checks took place after both reviewers had finished screening.
