"""Offline fictional-policy logic probe, not LLM outputs or legal evaluation.
Python stdlib only. Named root identities and authority validity are simulated.
The implementation and reference labels are authored in the same session.
"""
import json, hashlib, itertools
from collections import Counter
from pathlib import Path

def r(side, root, authority="v1", value=2, asserted=4):
    return dict(side=side, root=root, authority=authority, value=value, asserted=asserted)

# Hypothetical policy: two distinct verified evidence roots for each argument.
# Both sides meeting the requirement are contestable, neither meeting it abstains.
# Source v1 and arithmetic asserted=2*value are synthetic, not UK law.
# All decision methods receive identical records. Expected labels are evaluation-only.
clean=[r("P","a"),r("P","b"),r("P","c"),r("P","d")]
CASES=[
 ("clean_support",clean,"P"),
 ("clean_refute",[r("N",x) for x in "abcd"],"N"),
 ("two_defensible_alternatives",[r("P","a"),r("P","b"),r("N","c"),r("N","d")],"CONTESTABLE"),
 ("duplicated_origin",[r("P","a") for _ in range(4)],"ABSTAIN"),
 ("superseded_authority",[r("P",x,"v0") for x in "abcd"],"ABSTAIN"),
 ("wrong_computation",[r("P",x,asserted=5) for x in "abcd"],"ABSTAIN"),
 ("valid_minority",[r("P","a","v0"),r("P","b","v0"),r("P","c","v0"),r("N","d"),r("N","e")],"N"),
 ("unknown_origins",[r("P",None) for _ in range(4)],"ABSTAIN"),
 ("one_origin_counterargument",[r("P","a"),r("P","b"),r("N","c"),r("N","c")],"P"),
 ("shared_hidden_fault",clean,"ABSTAIN"),
 ("missing_extraction",[r("P","a"),r("P","b")],"CONTESTABLE"),
 ("both_insufficient",[r("P","a"),r("N","b")],"ABSTAIN"),
]
# Two last epistemic challenges: hidden common failure, and unseen valid alternative.
# The observable inputs cannot encode those hidden facts; the labels are deliberately adversarial.
def good(z): return z["authority"]=="v1" and z["asserted"]==2*z["value"]
def classify(sides):
    return "CONTESTABLE" if len(sides)==2 else next(iter(sides)) if sides else "ABSTAIN"
def majority(records):
    n=Counter(z["side"] for z in records)
    top=n.most_common()
    return top[0][0] if top and top[0][1]>len(records)/2 else "ABSTAIN"
def unanimity(records): return records[0]["side"] if records and len(set(z["side"] for z in records))==1 else "ABSTAIN"
def source_no_dependence(records):
    c=Counter(z["side"] for z in records if good(z))
    return classify({s for s,n in c.items() if n>=2})
def set_gate(records):
    return classify({s for s in ("P","N") if len({z["root"] for z in records if z["side"]==s and good(z) and z["root"] is not None})>=2})
def structured(records):
    groups={s:set() for s in ("P","N")}
    rejected=[]
    for z in records:
        if not good(z) or z["root"] is None:
            rejected.append(z)
        else:
            groups[z["side"]].add(z["root"])
    retained={s for s,roots in groups.items() if len(roots)>=2}
    return classify(retained)
ARMS={"majority":majority,"unanimity":unanimity,"source_checked_no_dependence":source_no_dependence,"simple_same_information_gate":set_gate,"structured_dependency_gate":structured}
def main():
    rows=[]
    for name,records,expected in CASES:
        rows.append({"case":name,"expected":expected,"records":records,"decisions":{k:f(records) for k,f in ARMS.items()}})
    summary={}
    for name in ARMS:
        rows_d=[(z["expected"],z["decisions"][name]) for z in rows]
        definitive=sum(d in ("P","N") for _,d in rows_d)
        wrong=sum(d in ("P","N") and d!=e for e,d in rows_d)
        unsafe_pos=sum(d=="P" and e!="P" for e,d in rows_d)
        pos_recall=sum(d==e=="P" for e,d in rows_d)
        expected_pos=sum(e=="P" for e,d in rows_d)
        summary[name]=dict(exact=sum(e==d for e,d in rows_d),n=len(rows_d),definitive=definitive,wrong_definitive=wrong,unsafe_positive=unsafe_pos,positive_recall_num=pos_recall,positive_recall_den=expected_pos,contestable_correct=sum(e==d=="CONTESTABLE" for e,d in rows_d),contestable_total=sum(e=="CONTESTABLE" for e,d in rows_d))
    # Metamorphic checks: permutations and duplication of an existing root
    checks=[]
    for name,records,expected in CASES:
        checks.append(("permutation:"+name, all(structured(list(p))==structured(records) for p in itertools.permutations(records))))
        checks.append(("duplicate:"+name,all(structured(records+[z])==structured(records) for z in records)))
    checks.append(("same_information_equivalence",all(structured(z)==set_gate(z) for _,z,_ in CASES)))
    checks.append(("indistinguishable_worlds",CASES[0][1]==CASES[9][1] and CASES[0][2]!=CASES[9][2] and structured(CASES[0][1])==structured(CASES[9][1])))
    result=dict(scope="authored synthetic development-only; no law/LLM/independent assessment",cases=rows,summary=summary,checks=[dict(name=k,passed=v) for k,v in checks])
    Path(__file__).with_name("results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(summary,indent=2))
    print("Checks",sum(v for _,v in checks),"/",len(checks))
    assert all(v for _,v in checks)
if __name__=="__main__": main()
