"""Instantiate named AGV families at seven states using zero-based labels."""
from first_letter import certificate

n=7
cycle=tuple(range(1,n))+(0,)
identity=tuple(range(n))

def change(f, updates):
    return tuple(updates.get(i,x) for i,x in enumerate(f))

families={
    "C":(change(identity,{0:1}),cycle),
    "D'":(change(cycle,{n-2:0,n-1:1}),cycle),
    "W":(change(cycle,{n-1:1}),cycle),
    "F":(change(identity,{n-1:1}),cycle),
    # Figure 6, as used by the proof; the preceding displayed formula differs.
    "E (Fig. 6)":(change(identity,{0:1,1:2}),change(cycle,{0:2})),
    "E (printed formula)":(change(identity,{0:1,1:2}),cycle),
    "D''":(change(cycle,{n-1:1}),change(cycle,{n-2:0})),
    "B":(change(identity,{n-2:0,n-1:1}),cycle),
    "G":(change(cycle,{n-3:0,n-1:2}),cycle),
    "H":(change(identity,{0:n-1,n-1:0}),change(cycle,{n-2:0,n-1:2})),
}
for name,(a,b) in families.items():
    ranks=(len(set(a)),len(set(b)))
    w,aw,bw=certificate(a,b)
    forced=min(len(s) for r,s in zip(ranks,(aw,bw)) if r==min(ranks))
    print(name,a,b,ranks,len(w),forced-len(w))
