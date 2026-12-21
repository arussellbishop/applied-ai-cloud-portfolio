"""Post-failure exploration, not a retest or revised acceptance result."""
from pathlib import Path
from fractions import Fraction
import json
base=Path(__file__).parent
m=json.loads((base/'manifest.json').read_text())
xs=m['series']; t=m['origin_index']
def avg(indices,data):return Fraction(sum(data[i] for i in indices),len(indices))
trailing=list(range(t-2,t+1))
centered=list(range(t-1,t+2))
alt=list(xs); alt[t+1]=1-alt[t+1]
out={
 'scope':'post-failure development diagnostic; original fail retained',
 'trailing_indices':trailing,'centered_indices':centered,
 'original_trailing':str(avg(trailing,xs)),'original_centered':str(avg(centered,xs)),
 'future_mutated_trailing':str(avg(trailing,alt)),'future_mutated_centered':str(avg(centered,alt)),
 'same_original_value':avg(trailing,xs)==avg(centered,xs),
 'causal_prefix_invariance':avg(trailing,xs)==avg(trailing,alt),
 'noncausal_future_dependence':avg(centered,xs)!=avg(centered,alt),
 'index_violation':any(i>t for i in centered)
}
(base/'post_failure.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
assert all(out[k] for k in ['same_original_value','causal_prefix_invariance','noncausal_future_dependence','index_violation'])
