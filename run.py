"""Check literal provenance against a source index, not against generated prose."""
import json, sys
from pathlib import Path

def audit(d):
    seen, index, flags, records = set(), {}, [], []
    required = ["id","text","role","group","evidence"]
    for r in d['rows']:
        k = r.get('id')
        if k in seen:
            flags.append([k, 'duplicate'])
        seen.add(k)
        prior=len(flags)
        for f in required:
            if r.get(f) in (None, '', [], {}):
                flags.append([k, 'missing', f])
        links = []
        for e in r.get('evidence', []):
            s, p, q = e['source_id'], e['paragraph_id'], e['quote']
            raw = d['sources'].get(s, {}).get(p, '')
            start = raw.find(q)
            if not q.strip() or start < 0:
                flags.append([k, 'quote mismatch', s, p])
                continue
            if raw.find(q, start+1) >= 0:
                flags.append([k, 'ambiguous occurrence', s, p])
            links.append(dict(e, start=start, end=start+len(q)))
        if len(flags)>prior or not links:
            records.append(dict(r, evidence=links, proposed_evidence=r.get('evidence'), check='review'))
            continue
        for s in sorted({e['source_id'] for e in links}):
            index.setdefault('source:'+s, []).append(k)
        if r.get('role') == 'gap' and not r.get('limitations'):
            flags.append([k, 'missing comparison limits'])
        if r.get('role') == 'contribution' and not any(
                e['source_id'] in d.get('own_sources',[]) and
                r.get('own_anchor') == e['source_id']+':'+e['paragraph_id'] for e in links):
            flags.append([k, 'no internal anchor'])
        for key in ['role','group']:
            index.setdefault(key+':'+str(r.get(key)), []).append(k)
        records.append(dict(r, evidence=links))
    required_roles = ['role:'+t for t in ('background','related','gap','contribution')] if d.get('full_intro') else []
    for key in d.get('expected', [])+required_roles:
        if key not in index:
            flags.append(['uncovered', key])
    if not records:
        flags.append(['empty'])
    return dict(records=records, flags=flags, index=index)

if __name__ == '__main__':
    print(json.dumps(audit(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))), ensure_ascii=False, indent=2))
