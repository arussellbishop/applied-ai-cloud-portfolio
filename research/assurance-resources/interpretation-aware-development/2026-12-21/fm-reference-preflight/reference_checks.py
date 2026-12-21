"""Reference-only diagnostic, no production runner, market data, network or deps."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib, json, math, platform
base=Path(__file__).parent
m=json.loads((base/'manifest.json').read_text())
xs=m['series']; t=m['origin_index']
pi=list(map(lambda x:F(str(x)), m['initial']))
a=[[F(str(x)) for x in row] for row in m['transition']]
b=[[F(str(x)) for x in row] for row in m['emission_zero_one']]
def normal(w):
    return [x/sum(w) for x in w]
def filter_path(obs,A=a):
    f=normal([pi[j]*b[j][obs[0]] for j in range(2)])
    for o in obs[1:]:
        f=normal([b[j][o]*sum(f[i]*A[i][j] for i in range(2)) for j in range(2)])
    return f
def enumerate_path(obs,at):
    w=[F(0),F(0)]
    for p in product(range(2),repeat=len(obs)):
        p_w=pi[p[0]]*b[p[0]][obs[0]]
        for k in range(1,len(obs)):
            p_w*=a[p[k-1]][p[k]]*b[p[k]][obs[k]]
        w[p[at]]+=p_w
    return normal(w)
def forecast(post,A=a):
    return [sum(post[i]*A[i][j] for i in range(2)) for j in range(2)]
def avg(z):return F(sum(z),len(z))
def digest(x):return hashlib.sha256(json.dumps(x,separators=(',',':'),sort_keys=True).encode()).hexdigest()
def check_pair(name,clean,fault,expected,valid):
    return dict(id=name,clean=clean,fault=fault,expected=expected,clean_accepted=valid(clean),fault_rejected=not valid(fault))
def date_digest(data,at):
    return dict(at=at,data=data,sha256=digest(data))
def source_ok(x):
    return x['at']==t and x['sha256']==digest(x['data']) and x['data']==xs[:t+1]
def qlike(q,y2):return math.log(q)+y2/q
def as_float(z):return [float(i) for i in z]
f=filter_path(xs[:t+1]); exact=enumerate_path(xs[:t+1],t)
assert f==exact
smooth=enumerate_path(xs,t)
assert smooth!=f
pred=forecast(f)
# Exhaustive enumerator reference is algorithmically different but same-session.
# A correctly executed alternative transition matrix can give different predictions.
alt=forecast(filter_path(xs[:t+1],[[F(7,10),F(3,10)],[F(4,10),F(6,10)]]),[[F(7,10),F(3,10)],[F(4,10),F(6,10)]])
assert alt != pred and sum(alt)==1
expected_trail=float(avg(xs[t-2:t+1])); centered=float(avg(xs[t-1:t+2]))
train_scaled=float(F(xs[t])-avg(xs[:t+1])); all_scaled=float(F(xs[t])-avg(xs))
# choose future append to ensure nontrivial scaler witness, since series may have equal means
append=xs+[1,1,1]
all_scaled=float(F(xs[t])-avg(append))
# validate availability semantics, not timestamps from a live system
good_src=date_digest(xs[:t+1],t)
bad_src=dict(good_src,data=[0,1,0,0])
stale=date_digest(xs[:t],t-1)
rows=[
check_pair('centered_feature',expected_trail,centered,expected_trail,lambda x:x==expected_trail),
check_pair('scaling_leakage',train_scaled,all_scaled,train_scaled,lambda x:x==train_scaled),
check_pair('posterior_leakage',as_float(f),as_float(smooth),as_float(exact),lambda x:x==as_float(exact)),
check_pair('execution_time',t+1,t,t+1,lambda x:x==t+1),
check_pair('feature_schema',m['schema'],list(reversed(m['schema'])),m['schema'],lambda x:x==m['schema']),
check_pair('missing_forecast',{'origin':t,'status':'failed'},{}, {'origin':t,'status':'failed'},lambda x:x.get('origin')==t and x.get('status')=='failed'),
check_pair('forecast_index',t+1,t+2,t+1,lambda x:x==t+1),
check_pair('provenance',good_src,bad_src,{'origin':t,'hash':good_src['sha256']},source_ok),
check_pair('freshness',good_src,stale,{'origin':t,'hash':good_src['sha256']},source_ok),
check_pair('scoring',qlike(2,1),qlike(1,1), math.log(2)+0.5,lambda x:abs(x-(math.log(2)+0.5))<1e-12)
]
# Clean centered and trailing might coincide; do not alter fixture after observing;
# output all failures and stop if the prespecified admission expectation is unmet.
out=dict(scope=m['status'],python=platform.python_version(),manifest_sha256=hashlib.sha256((base/'manifest.json').read_bytes()).hexdigest(),
    exact_filter_matches_enumeration=f==exact,filter=[str(z) for z in f],alternative_specification_predictive_difference=[str(x-y) for x,y in zip(alt,pred)],
    rows=rows,clean_accepted=sum(r['clean_accepted'] for r in rows),fault_rejected=sum(r['fault_rejected'] for r in rows),total=len(rows))
(base/'result.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
assert out['clean_accepted']==m['expected']['clean_pass'] and out['fault_rejected']==m['expected']['fault_reject']
