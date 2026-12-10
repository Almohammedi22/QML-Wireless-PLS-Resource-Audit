"""Compute Reviewer A versus Reviewer B screening agreement for the 601 records outside
the 150-record calibration sample (598 database records and three candidate-log records).

Usage:
  python analysis/second_screening_agreement.py COMPLETED_REVIEWER_B.xlsx \
      --workbook workbooks/Workbook_1_Screening.xlsx \
      --reconciliation analysis/results/second_screening_reconciliation.csv \
      --tex second_screening_values.tex --disagreements analysis/results/second_screening_disagreements.csv

Retain = T1, T2, T3 or Unsure; exclude = Exclude (protocol Section 7).
Both reviewers are human. Kappa measures agreement between them, not screening accuracy.
Do not alter independent decisions to improve agreement. Later source checks
do not change this pre-adjudication statistic.
Reviewer A decisions are the first author's initial decisions: sheet Remaining, column Decision,
and, for LOG-1 to LOG-3, Master column "A original decision" or, where it is empty,
the first author's confirmed "Working decision".
"""
import argparse, csv, json, sys, hashlib
from pathlib import Path
from collections import Counter
from fractions import Fraction
import openpyxl

INCLUDE = {'T1', 'T2', 'T3', 'UNSURE'}
VALID = INCLUDE | {'EXCLUDE'}

def norm(x):
    return str(x).strip().upper() if x not in (None, '') else ''

def reviewer_a(path):
    wb = openpyxl.load_workbook(path, read_only=True)
    rows = list(wb['Remaining'].iter_rows(values_only=True)); ix = {k: i for i, k in enumerate(rows[0])}
    a = {r[0]: norm(r[ix['Decision']]) for r in rows[1:] if r and r[0]}
    if len(a) != sum(bool(r and r[0]) for r in rows[1:]):
        sys.exit('Duplicate first-author record IDs')
    if len(a) != 598:
        sys.exit(f'Expected 598 records in sheet Remaining, found {len(a)}')
    m = list(wb['Master'].iter_rows(values_only=True))
    mh = next(r for r in m if r and r[0] == 'Record ID'); mi = {k: i for i, k in enumerate(mh)}
    for r in m:
        if r and str(r[0]).startswith('LOG-'):
            a[r[0]] = norm(r[mi['A original decision']]) or norm(r[mi['Working decision']])
    if len(a) != 601:
        sys.exit(f'Expected 601 records (598 plus LOG-1 to LOG-3), found {len(a)}')
    return a

def reviewer_b(path):
    rows = list(openpyxl.load_workbook(path, read_only=True)['Records'].iter_rows(values_only=True))
    ix = {k: i for i, k in enumerate(rows[0])}
    result = {r[ix['Record ID']]: (norm(r[ix['Decision']]), norm(r[ix['Reason code']]), str(r[ix['Note']] or '').strip()) for r in rows[1:] if r and r[0]}
    if len(result) != sum(bool(r and r[0]) for r in rows[1:]):
        sys.exit('Duplicate Reviewer B record IDs')
    for k, (decision, code, note) in result.items():
        if not note or (decision == 'EXCLUDE' and code not in {f'X{i}' for i in range(1, 12)}) or (decision != 'EXCLUDE' and code):
            sys.exit(f'Invalid note or exclusion-code use for {k}')
    return result

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('reviewer_b'); ap.add_argument('--workbook', required=True)
    ap.add_argument('--tex'); ap.add_argument('--disagreements'); ap.add_argument('--json')
    ap.add_argument('--reconciliation', required=True, help='Dated evidence log; proposals are not author-adopted decisions')
    args = ap.parse_args()
    a = reviewer_a(args.workbook); b = reviewer_b(args.reviewer_b)
    if set(a) != set(b):
        sys.exit(f'Record sets differ: missing in B {sorted(set(a)-set(b))[:5]}, extra in B {sorted(set(b)-set(a))[:5]}')
    bad = [k for k, v in b.items() if v[0] not in VALID]
    if bad: sys.exit(f'{len(bad)} records lack a valid Reviewer B decision, e.g. {bad[:5]}')
    badA = [k for k, v in a.items() if v not in VALID]
    if badA: sys.exit(f'{len(badA)} records lack a valid Reviewer A decision, e.g. {badA[:5]}')
    ids = sorted(a); n = len(ids)
    ia = [a[k] in INCLUDE for k in ids]; ib = [b[k][0] in INCLUDE for k in ids]
    agree = sum(x == y for x, y in zip(ia, ib))
    po = Fraction(agree, n); pa = Fraction(sum(ia), n); pb = Fraction(sum(ib), n)
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        sys.exit('Kappa is undefined when expected agreement is one')
    kappa = float((po - pe) / (1 - pe))
    dis = [k for k, x, y in zip(ids, ia, ib) if x != y]
    res = {'records': n, 'agree': agree, 'disagree': len(dis), 'observed_agreement': float(po),
           'expected_agreement': float(pe), 'kappa': kappa, 'kappa_2dp': f'{kappa:.2f}',
           'a_include': sum(ia), 'b_include': sum(ib),
           'b_include_a_exclude': [k for k in dis if b[k][0] in INCLUDE]}
    matrix = Counter(zip(ia, ib))
    res.update({'reviewer_a':'First author (initial decisions)', 'reviewer_b':'Second reviewer', 'completion_date':'2026-12-08',
       'comparison_type':'Independent title-and-abstract screening by two reviewers (Reviewer A versus Reviewer B)',
       'retain_rule':'T1, T2, T3 and Unsure count as retain; Exclude counts as exclude',
       'confusion_matrix':{'a_retain_b_retain':matrix[True,True], 'a_retain_b_exclude':matrix[True,False], 'a_exclude_b_retain':matrix[False,True], 'a_exclude_b_exclude':matrix[False,False]},
       'exact_category_agree':sum(a[k] == b[k][0] for k in ids),
       'category_only_differences':sum(a[k] != b[k][0] and (a[k] in INCLUDE) == (b[k][0] in INCLUDE) for k in ids),
       'b_decisions':dict(Counter(b[k][0] for k in ids)),
       'input_sha256':{Path(p).name:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in [args.workbook,args.reviewer_b]}})
    pending = []
    if args.reconciliation:
        log = list(csv.DictReader(open(args.reconciliation, encoding='utf-8')))
        if len({r['id'] for r in log}) != len(log) or any(r['id'] not in a for r in log):
            sys.exit('Invalid IDs in reconciliation log')
        pending = [r['id'] for r in log if r['review_status'] in {'Method/source review required','Potential additional T3 study'} and not r['author_adopted_decision'].strip()]
        res.update({'pending_author_scope_queries':len(pending), 'pending_record_ids':pending,
          'potential_additional_t3':[r['id'] for r in log if r['review_status']=='Potential additional T3 study'],
          'binary_differences_existing_fulltext':sum(r['difference_type']=='Retain/exclude' and r['review_status']=='Existing full-text disposition recorded' for r in log),
          'binary_differences_source_corroboration':sum(r['difference_type']=='Retain/exclude' and r['review_status'].startswith('Source corroboration') for r in log)})
    print(json.dumps(res, indent=1))
    if args.json: json.dump(res, open(args.json, 'w'), indent=1)
    if args.disagreements:
        with open(args.disagreements, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow(['Record ID', 'Reviewer A initial decision', 'Reviewer B decision', 'Reviewer B code', 'Reviewer B note', 'Author-adopted decision', 'Author reason'])
            for k in dis: w.writerow([k, a[k], b[k][0], b[k][1] or '', b[k][2] or '', '', ''])
    if args.tex:
        with open(args.tex, 'w', encoding='utf-8') as f:
            f.write('% Generated by analysis/second_screening_agreement.py. Agreement between Reviewer A and Reviewer B (two reviewers).\n')
            f.write(f'\\newcommand{{\\SecondN}}{{{n}}}\n\\newcommand{{\\SecondAgree}}{{{agree}}}\n')
            f.write(f'\\newcommand{{\\SecondKappa}}{{{kappa:.2f}}}\n\\newcommand{{\\SecondDisagree}}{{{len(dis)}}}\n')
            f.write(f'\\newcommand{{\\SecondPending}}{{{len(pending)}}}\n')

if __name__ == '__main__':
    main()
