"""Compare synthetic NTFS-style observations. No system or network access required."""
import csv
from pathlib import Path

for scenario in ('replication','document-writes'):
    with Path(__file__).with_name(scenario+'.csv').open() as f:
        rows=list(csv.DictReader(f))
    mentions=[r for r in rows if r['name']=='note.txt']
    print(scenario, len(mentions), 'note mentions')
    ids={(r['volume'],r['ref']) for r in mentions}
    for v,ref in sorted(ids):
        history=[r for r in rows if (r['volume'],r['ref'])==(v,ref)]
        print(v,ref,' -> '.join(r['parent']+'/'+r['name']+' ('+r['reason']+')' for r in history))
    print('Document writes:',sum(r['reason']=='DATA_OVERWRITE' for r in rows))
    print('Replication flags:',sum(r['source']=='REPLICATION' for r in rows))
