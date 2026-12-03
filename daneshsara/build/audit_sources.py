# -*- coding: utf-8 -*-
"""Daneshsara Source Vetting & Audit Gate.
Validates data/source_audit_queue.json against the 6-gate protocol and exports ONLY approved
sources to data/approved_pulse_sources.json so pending/rejected items never enter production.
Usage: python3 build/audit_sources.py"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, '..'))
QUEUE_PATH = os.path.join(R, 'data', 'source_audit_queue.json')
OUT_PATH = os.path.join(R, 'data', 'approved_pulse_sources.json')
VALID_STATUSES = {'approved', 'pending', 'rejected', 'observation_only'}
REQUIRED_GATES = (
    'independent_from_ir',
    'policy_aligned',
    'non_violent',
    'evidence_based',
    'cross_verifiable',
    'no_public_doxxing',
)

def main():
    if not os.path.exists(QUEUE_PATH):
        print('FAIL: missing', QUEUE_PATH)
        return 1
    data = json.load(open(QUEUE_PATH, encoding='utf-8'))
    sources = data.get('sources', [])
    errors = []
    counts = {k: 0 for k in VALID_STATUSES}
    approved = []
    seen = set()

    for idx, src in enumerate(sources):
        sid = src.get('id', f'row-{idx}')
        if sid in seen:
            errors.append(f'duplicate id: {sid}')
        seen.add(sid)
        st = src.get('status')
        if st not in VALID_STATUSES:
            errors.append(f'{sid}: invalid status {st!r}')
            continue
        counts[st] += 1
        gates = src.get('gates') or {}
        for g in REQUIRED_GATES:
            if g not in gates:
                errors.append(f'{sid}: missing gate {g}')
        if st == 'approved':
            failed_gates = [g for g in REQUIRED_GATES if gates.get(g) is not True]
            if failed_gates:
                errors.append(f'{sid}: marked approved but failed/unset gates: {failed_gates}')
            else:
                approved.append({
                    'id': sid,
                    'name': src['name'],
                    'category': src.get('category', ''),
                    'kind': src.get('kind', ''),
                    'handles': src.get('handles', {}),
                    'funding_ownership': src.get('funding_ownership', ''),
                    'evidence_tier': src.get('evidence_tier', 'C'),
                    'notes_fa': src.get('notes_fa', ''),
                })

    if errors:
        print('SOURCE AUDIT FAILED:')
        for e in errors:
            print(' -', e)
        return 1

    out = {
        'generated_from': 'data/source_audit_queue.json',
        'governance_phase': data.get('governance', {}).get('current_phase', 1),
        'updated_at': data.get('updated_at', ''),
        'approved_count': len(approved),
        'sources': approved,
    }
    json.dump(out, open(OUT_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(
        f"SOURCE AUDIT PASS: {counts['approved']} approved, "
        f"{counts['pending']} pending, {counts['rejected']} rejected, "
        f"{counts['observation_only']} observation_only -> exported {len(approved)} approved sources."
    )
    return 0

if __name__ == '__main__':
    sys.exit(main())
