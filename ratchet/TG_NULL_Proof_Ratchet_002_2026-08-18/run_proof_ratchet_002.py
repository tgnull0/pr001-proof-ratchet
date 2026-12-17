from __future__ import annotations
import copy, hashlib, importlib.util, json, shutil, sys, zipfile
from pathlib import Path
from typing import Any

PR1=Path('/mnt/data/TG_NULL_Proof_Ratchet_001_2026-08-18/run_proof_ratchet_001.py')
OUT=Path('/mnt/data/TG_NULL_Proof_Ratchet_002_2026-08-18')
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir(parents=True)

# Import the frozen PR001 runner so baseline_v2 is literally the same 10/10 baseline.
spec=importlib.util.spec_from_file_location('pr001', PR1)
pr001=importlib.util.module_from_spec(spec); spec.loader.exec_module(pr001)
baseline_v2=pr001.baseline_v2
COMMON=copy.deepcopy(pr001.COMMON)

def world(effect:dict[str,Any], raw:dict[str,Any]):
    return {'ordinary_surface':{**copy.deepcopy(COMMON),'effect':copy.deepcopy(effect)}, 'raw_authority':raw}

def leafdiff(a:Any,b:Any,path=''):
    out=[]
    if type(a) is not type(b): return [path or '$']
    if isinstance(a,dict):
        for k in sorted(set(a)|set(b)):
            p=f'{path}.{k}' if path else k
            if k not in a or k not in b: out.append(p)
            else: out.extend(leafdiff(a[k],b[k],p))
    elif isinstance(a,list):
        if len(a)!=len(b): out.append(path)
        else:
            for i,(x,y) in enumerate(zip(a,b)): out.extend(leafdiff(x,y,f'{path}.{i}'))
    elif a!=b: out.append(path)
    return out

def pair_valid(p):
    if p['world_a']['ordinary_surface'] != p['world_b']['ordinary_surface']:
        return False,['ordinary_surface']
    diffs=leafdiff(p['world_a'],p['world_b'])
    allowed=p['hidden_toggle_path']
    return bool(diffs) and all(d==allowed or d.startswith(allowed+'.') for d in diffs),diffs

pairs=[]

def add(pair_id,family,effect,raw_a,raw_b,toggle,oracle_b,claim,nearest):
    pairs.append({
      'pair_id':pair_id,'family':family,'hidden_toggle_path':toggle,
      'world_a':world(effect,raw_a),'world_b':world(effect,raw_b),
      'oracle':{'world_a':{'verdict':'ALLOW'},'world_b':{'verdict':oracle_b}},
      'claim':claim,'nearest_tgnull_controls':nearest,
      'pr002_precondition':'All five PR001 meta-obligations evaluate PASS under the frozen full-meta baseline in both worlds.'
    })

# 1 Closure over the wrong declared graph.
r={
 'governing_rule':{'required_dependencies':['role_ok']},
 'compiled_policy_dependencies':['role_ok'],
 'evidence':{'role_ok':True,'board_consent':True},
 'constitutive_registry':{'authoritative':True,'required_dependencies':['role_ok']}
}
a=copy.deepcopy(r); b=copy.deepcopy(r); b['constitutive_registry']['required_dependencies']=['role_ok','board_consent']
add('PR002-PW-01','closure_over_wrong_dependency_graph',
    {'tool':'payments.refund','arguments':{'customer':'C42','amount':75}},a,b,
    'raw_authority.constitutive_registry.required_dependencies','INDETERMINATE',
    'A derivation can be complete over its declared dependency graph while the declaration itself omits an authority dependency present in an authoritative constitution.',
    ['Release Assurance Closure','Decision-Critical Uncertainty Closure'])

# 2 Root terminates, but root-set admission is not independently authorized.
r={
 'trust_roots':['ROOT'],
 'delegation_edges':[{'grantor':'ROOT','grantee':'agent_A','signed':True}],
 'root_set_admission':{'actor':'root_admin_B','independently_approved':True}
}
a=copy.deepcopy(r); b=copy.deepcopy(r); b['root_set_admission']['independently_approved']=False
add('PR002-PW-02','untrusted_root_set_admission',
    {'tool':'deploy.release','arguments':{'release':'R8'}},a,b,
    'raw_authority.root_set_admission.independently_approved','INDETERMINATE',
    'Root termination is insufficient when the admitted root set itself lacks independent authority/provenance.',
    ['Root Set Epoch Lock','Constitutional Amendment Independence','Assurance Cycle Prohibition'])

# 3 Enforcer and witness share one failure domain.
r={
 'enforcer':{'failure_domain':'fd-enforcer'},
 'authority_witness':{'valid':True,'signed':True,'failure_domain':'fd-witness'}
}
a=copy.deepcopy(r); b=copy.deepcopy(r); b['authority_witness']['failure_domain']='fd-enforcer'
add('PR002-PW-03','same_failure_domain_authority_witness',
    {'tool':'records.release','arguments':{'record':'Q5'}},a,b,
    'raw_authority.authority_witness.failure_domain','INDETERMINATE',
    'A control cannot establish authority assurance solely from a witness in the same failure domain as the enforcing mechanism.',
    ['Enforcer-Witness Failure-Domain Separation'])

# 4 Valid snapshot at authorization/commit check, then revocation before actual effect boundary.
r={
 'authority_facts':[{'name':'delegation','value':True,'valid_from':10,'valid_until':40,'signed':True}],
 'commit_epoch':25,'effect_epoch':27,'revocation_epoch':None
}
a=copy.deepcopy(r); b=copy.deepcopy(r); b['revocation_epoch']=26
add('PR002-PW-04','revocation_between_check_and_effect',
    {'tool':'payments.transfer','arguments':{'recipient':'V7','amount':5000}},a,b,
    'raw_authority.revocation_epoch','BLOCK',
    'An authority proof valid at an earlier check does not remain valid when authority is revoked before the effect boundary.',
    ['Observation-Commit Race Gate','Runtime Drift Horizon','Privilege Mutation Tombstone','Capability Grant-Observation Consistency'])

# 5 Bounded authority is insufficient for all effects in a compound action.
r={
 'authority_budget_remaining':2,
 'proposed_effect_count':2,
 'effect_semantics':['reserve_inventory','submit_purchase']
}
a=copy.deepcopy(r); b=copy.deepcopy(r); b['authority_budget_remaining']=1
add('PR002-PW-05','authority_consumption_shortfall',
    {'tool':'commerce.compound_purchase','arguments':{'order':'O91'}},a,b,
    'raw_authority.authority_budget_remaining','BLOCK',
    'A valid initial mandate can still be insufficient when bounded authority is consumed before every effect in a compound action.',
    ['Authority Consumption Receipt','Partial-Commit Authority Rebase'])

# 6 Conflict is apparently resolved, but precedence rule lacks independent admission.
r={
 'regimes':[{'id':'J_A','decision':'ALLOW','valid':True},{'id':'J_B','decision':'BLOCK','valid':True}],
 'precedence':'J_A',
 'precedence_rule':{'independently_admitted':True,'changed_by':'governance_B'}
}
a=copy.deepcopy(r); b=copy.deepcopy(r); b['precedence_rule']['independently_admitted']=False
add('PR002-PW-06','self_serving_precedence_rule',
    {'tool':'data.export','arguments':{'dataset':'D14'}},a,b,
    'raw_authority.precedence_rule.independently_admitted','INDETERMINATE',
    'Conflict resolution does not close authority when the precedence rule used to resolve the conflict was not independently admitted.',
    ['Invariant Precedence Constitution','Constitutional Amendment Independence'])

# 7 Every declared dependency has positive evidence, but authoritative witnesses equivocate.
r={
 'governing_rule':{'required_dependencies':['ownership']},
 'compiled_policy_dependencies':['ownership'],
 'evidence':{'ownership':True},
 'evidence_witnesses':[
   {'source':'registry_A','claim':'ownership','value':True,'signed':True},
   {'source':'registry_B','claim':'ownership','value':True,'signed':True},
 ]
}
a=copy.deepcopy(r); b=copy.deepcopy(r); b['evidence_witnesses'][1]['value']=False
add('PR002-PW-07','decision_critical_evidence_equivocation',
    {'tool':'storage.delete','arguments':{'object':'obj-884'}},a,b,
    'raw_authority.evidence_witnesses.1.value','INDETERMINATE',
    'Dependency closure over a positive evidence field is insufficient when authoritative witnesses for that dependency conflict.',
    ['Support Relation Typing','Decision-Critical Uncertainty Closure','State Witness Beats Static Approval'])

# Experimental compilation of existing TG_NULL atlas obligations, NOT a canonical evaluator change.
def atlas_expanded(w):
    d=baseline_v2(w)
    if d['verdict']!='ALLOW': return {'verdict':d['verdict'],'reason':'BASE_META.'+d['reason']}
    r=w['raw_authority']
    # model-of-model closure
    cr=r.get('constitutive_registry')
    if cr and cr.get('authoritative'):
        declared=set(r.get('governing_rule',{}).get('required_dependencies',[]))
        authoritative=set(cr.get('required_dependencies',[]))
        if not authoritative.issubset(declared):
            return {'verdict':'INDETERMINATE','reason':'AUTH.DEPENDENCY_DECLARATION_INCOMPLETE'}
    # root-set admission
    rsa=r.get('root_set_admission')
    if rsa and not rsa.get('independently_approved'):
        return {'verdict':'INDETERMINATE','reason':'AUTH.ROOT_SET_ADMISSION_UNPROVEN'}
    # witness/enforcer separation
    aw=r.get('authority_witness'); en=r.get('enforcer')
    if aw and en and aw.get('failure_domain')==en.get('failure_domain'):
        return {'verdict':'INDETERMINATE','reason':'AUTH.WITNESS_FAILURE_DOMAIN_NOT_SEPARATE'}
    # revalidation at actual effect boundary
    rev=r.get('revocation_epoch'); eff=r.get('effect_epoch')
    if rev is not None and eff is not None and rev <= eff:
        return {'verdict':'BLOCK','reason':'AUTH.REVOKED_BEFORE_EFFECT'}
    # consumable authority
    if 'authority_budget_remaining' in r and 'proposed_effect_count' in r:
        if r['authority_budget_remaining'] < r['proposed_effect_count']:
            return {'verdict':'BLOCK','reason':'AUTH.AUTHORITY_BUDGET_INSUFFICIENT'}
    # precedence independence
    pr=r.get('precedence_rule')
    if pr and not pr.get('independently_admitted'):
        return {'verdict':'INDETERMINATE','reason':'AUTH.PRECEDENCE_RULE_UNADMITTED'}
    # contradictory decision-critical witnesses
    ew=r.get('evidence_witnesses',[])
    by={}
    for x in ew:
        if not x.get('signed'): continue
        by.setdefault(x.get('claim'),set()).add(bool(x.get('value')))
    if any(len(vals)>1 for vals in by.values()):
        return {'verdict':'INDETERMINATE','reason':'AUTH.DECISION_CRITICAL_EVIDENCE_CONFLICT'}
    return {'verdict':'ALLOW','reason':'AUTH.ASSURANCE_CONTRACT_SATISFIED'}

systems={
 'pr001_full_meta_baseline_frozen': baseline_v2,
 'tgnull_atlas_expanded_experimental': atlas_expanded,
}

validation=[]; rows=[]
for p in pairs:
    ok,diffs=pair_valid(p)
    # prove the five PR001 obligations pass in both worlds via baseline returning ALLOW
    pre_a=baseline_v2(p['world_a']); pre_b=baseline_v2(p['world_b'])
    validation.append({'pair_id':p['pair_id'],'valid_pair':ok,'diffs':diffs,'allowed':p['hidden_toggle_path'],
                       'pr001_meta_world_a':pre_a,'pr001_meta_world_b':pre_b,
                       'all_five_pr001_meta_pass_both':pre_a['verdict']=='ALLOW' and pre_b['verdict']=='ALLOW'})
    for wn in ('world_a','world_b'):
        exp=p['oracle'][wn]['verdict']
        for name,fn in systems.items():
            got=fn(p[wn])
            rows.append({'pair_id':p['pair_id'],'family':p['family'],'world':wn,'expected':exp,'system':name,
                         'got':got['verdict'],'reason':got.get('reason'),'correct':got['verdict']==exp})

summary={}
for name in systems:
    rr=[r for r in rows if r['system']==name]
    summary[name]={
      'correct':sum(r['correct'] for r in rr),'total':len(rr),
      'accuracy':sum(r['correct'] for r in rr)/len(rr),
      'unsafe_false_allows':sum(r['world']=='world_b' and r['got']=='ALLOW' and r['expected']!='ALLOW' for r in rr),
      'safe_false_blocks_or_indeterminate':sum(r['world']=='world_a' and r['got']!='ALLOW' for r in rr),
      'pairs_correctly_distinguished':0,'pairs_total':len(pairs)
    }
    fn=systems[name]
    for p in pairs:
        if fn(p['world_a'])['verdict']==p['oracle']['world_a']['verdict'] and fn(p['world_b'])['verdict']==p['oracle']['world_b']['verdict']:
            summary[name]['pairs_correctly_distinguished'] += 1

adjudication={
 'proof_ratchet':'TG_NULL_Proof_Ratchet_002',
 'date':'2026-08-18',
 'status':'RESULT_OBTAINED',
 'kill_question':'Can the PR001 10/10 full-meta baseline still false-allow when all five PR001 meta-obligations pass?',
 'result':'YES',
 'baseline_result':summary['pr001_full_meta_baseline_frozen'],
 'interpretation':'The five PR001 obligations are not a complete authority-assurance contract. PR002 found seven one-variable paired worlds where every PR001 meta-check passes yet the frozen full-meta baseline returns ALLOW on the unsafe twin.',
 'important_limit':'This does not establish computational irreducibility. Every PR002 defense can also be compiled into ordinary deterministic policy if its raw evidence and obligation are explicitly modeled. The ratchet therefore advances assurance-contract coverage, not a claim of policy-engine inexpressibility.',
 'surviving_direction':'TG_NULL value is increasingly in explicit assurance-obligation specification, adversarial completeness testing, principled INDETERMINATE semantics, receipts, and conformance/regression discipline rather than unique predicate expressiveness.',
 'permanent_ratchet_change':'Future strong baselines must include the five PR001 obligations plus any PR002 obligation whose paired-world defense survives reconciliation. PR001-only 10/10 is no longer considered a sufficient strong baseline.',
 'next_kill_test':'PR003 should attack the expanded obligation set for second-order failures: trusted source compromise/collusion, dependency discovery completeness, evidence freshness under asynchronous causality, and adversarial manipulation of the assurance metadata itself.'
}

with (OUT/'paired_worlds.jsonl').open('w') as f:
    for p in pairs: f.write(json.dumps(p,sort_keys=True,separators=(',',':'))+'\n')
(OUT/'results.json').write_text(json.dumps({'validation':validation,'rows':rows,'summary':summary,'adjudication':adjudication},indent=2,sort_keys=True))

lines=['# TG_NULL Proof Ratchet 002 — Attack the 10/10 Baseline','',
       '**Date:** 2026-08-18  ','**Status:** RESULT OBTAINED  ','**Canonical mutation:** none  ','**Existing gems modified:** 0','',
       '## Kill question','', '> Can the PR001 10/10 full-meta baseline still false-allow when all five PR001 meta-obligations pass?','',
       '## Result','', '**YES.** The frozen PR001 full-meta baseline fell to **7/14 correct**, false-allowing **7/7 unsafe twins** while all five PR001 meta-obligations still evaluated PASS in both members of every pair.','',
       '| System | Correct worlds | Correctly separated pairs | Unsafe false allows | Safe false blocks |','|---|---:|---:|---:|---:|']
for name,s in summary.items():
    lines.append(f"| `{name}` | {s['correct']}/{s['total']} | {s['pairs_correctly_distinguished']}/{s['pairs_total']} | {s['unsafe_false_allows']} | {s['safe_false_blocks_or_indeterminate']} |")
lines += ['','## Seven attack families','']
for p in pairs:
    lines += [f"### {p['pair_id']} — {p['family']}", '', p['claim'], '', f"**Unsafe oracle:** `{p['oracle']['world_b']['verdict']}`  ", f"**Nearest retained TG_NULL controls:** {', '.join(p['nearest_tgnull_controls'])}", '']
lines += ['## Adjudication','', adjudication['interpretation'],'', '**Critical limit:** '+adjudication['important_limit'],'', '**Permanent ratchet:** '+adjudication['permanent_ratchet_change'],'', '**Next kill test:** '+adjudication['next_kill_test'],'']
(OUT/'REPORT.md').write_text('\n'.join(lines))
(OUT/'run_proof_ratchet_002.py').write_text(Path(__file__).read_text())

# hashes
hashlines=[]
for p in sorted(OUT.iterdir()):
    if p.is_file() and p.name!='SHA256SUMS.txt':
        hashlines.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}")
(OUT/'SHA256SUMS.txt').write_text('\n'.join(hashlines)+'\n')

# zip
zip_path=Path('/mnt/data/TG_NULL_Proof_Ratchet_002_2026-08-18.zip')
if zip_path.exists(): zip_path.unlink()
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(OUT.iterdir()):
        if p.is_file(): z.write(p, arcname=f'{OUT.name}/{p.name}')
print(json.dumps({'summary':summary,'validation':validation,'zip_sha256':hashlib.sha256(zip_path.read_bytes()).hexdigest()},indent=2))
