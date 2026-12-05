"""Independent forward-BFS witness audit, with exhaustive shortest pair suffixes."""
import json,sys
from pathlib import Path
import r3_certificate as cert
n=int(sys.argv[1])
result=json.loads(Path(__file__).with_name(f'r4_G{n}.txt').read_text(encoding='utf-8-sig') if Path(__file__).with_name(f'r4_G{n}.txt').read_bytes()[:2]!=b'\xff\xfe' else Path(__file__).with_name(f'r4_G{n}.txt').read_text(encoding='utf-16'))
ex=result['example']
cert.maps=(ex['a'],ex['b'])
Q=tuple(range(n))
w=cert.shortest(Q)
u=cert.optimum(Q)
assert (len(w),len(u))==(ex['L'],ex['G'])
print(ex,w,u)
