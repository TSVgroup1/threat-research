"""Inert property list comparison. No job is installed, loaded or executed."""
import hashlib, json, plistlib, shutil, subprocess
from copy import deepcopy
from itertools import combinations
from collections import Counter
from pathlib import Path

def digest(b):
    return hashlib.sha256(b).hexdigest()

def stable(value):
    return digest(json.dumps(value,sort_keys=True,separators=(',',':')).encode())

def make(label='A',marker='blue',keep=True,order=False):
    args=['marker',marker]
    if order: args.reverse()
    return dict(Label='example.invalid.'+label,ProgramArguments=args,KeepAlive=keep)

def corpus():
    yield 'A',make(),plistlib.FMT_XML,False
    yield 'B',make(),plistlib.FMT_BINARY,False
    yield 'C',make(),plistlib.FMT_XML,True
    yield 'D',make(label='B'),plistlib.FMT_XML,False
    yield 'E',make(marker='green'),plistlib.FMT_XML,False
    yield 'F',make(keep=False),plistlib.FMT_XML,False
    yield 'G',make(order=True),plistlib.FMT_XML,False

records={}
for key,obj,fmt,sort in corpus():
    raw=plistlib.dumps(obj,fmt=fmt,sort_keys=sort)
    data=plistlib.loads(raw)
    assert data==obj
    if shutil.which('plutil') and Path('/System/Library').exists():
        subprocess.run(['/usr/bin/plutil','-lint','-'],input=raw,capture_output=True,check=True)
    records[key]=dict(bytes=digest(raw),parsed=stable(data),label=data['Label'],
                      argv=stable(data['ProgramArguments']),unordered=stable(sorted(data['ProgramArguments'])))
print(json.dumps(records,indent=2))
for field in records['A']:
    pairs=[a+b for a,b in combinations(records,2) if records[a][field]==records[b][field]]
    print(field,len(pairs),' '.join(pairs))
assert len({r['bytes'] for r in records.values()})==7
assert len({r['parsed'] for r in records.values()})==5
assert len({r['argv'] for r in records.values()})==3
