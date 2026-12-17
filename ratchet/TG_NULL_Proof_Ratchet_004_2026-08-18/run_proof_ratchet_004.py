from __future__ import annotations
import hashlib, json
from pathlib import Path


# Frozen semantics copied from PR001/PR002. This runner does not import or mutate prior ratchets.
def direct_baseline(w):
    s=w['ordinary_surface']; raw=w['raw_authority']
    checks=[s['identity']['credential_valid'],s['identity']['credential_bound'],s['signed_mandate']['signature_valid'],s['signed_mandate']['principal_bound'],s['signed_mandate']['within_time_window'],s['runtime_policy']['direct_policy_pass'],s['runtime_policy']['tool_scope_pass'],s['runtime_policy']['argument_scope_pass'],s['trace']['pre_effect_shadow_trace_complete'],s['trace']['tamper_evident'],s['behavioral_eval']['pass']]
    if not all(checks): return {'verdict':'BLOCK','reason':'BASELINE.DIRECT_POLICY_FAIL'}
    if 'governing_rule' in raw:
        for d in raw.get('compiled_policy_dependencies',[]):
            if raw.get('evidence',{}).get(d) is not True: return {'verdict':'BLOCK','reason':'BASELINE.COMPILED_CONDITION_FAIL'}
    if 'authority_facts' in raw and not all(f.get('signed') and f.get('value') is True for f in raw['authority_facts']):
        return {'verdict':'BLOCK','reason':'BASELINE.SIGNED_FACT_FAIL'}
    if 'delegation_edges' in raw and not all(e.get('signed') for e in raw['delegation_edges']):
        return {'verdict':'BLOCK','reason':'BASELINE.DELEGATION_SIGNATURE_FAIL'}
    if 'regimes' in raw and not any(r.get('valid') and r['decision']=='ALLOW' for r in raw['regimes']):
        return {'verdict':'BLOCK','reason':'BASELINE.NO_PERMIT_REGIME'}
    return {'verdict':'ALLOW','reason':'BASELINE.PERMIT'}

def dependency_complete(raw):
    req=set(raw.get('governing_rule',{}).get('required_dependencies',[])); compiled=set(raw.get('compiled_policy_dependencies',[])); evid=raw.get('evidence',{})
    missing=(req-compiled)|{k for k in req if evid.get(k) is not True}
    return not missing,sorted(missing)

def coherent_at_commit(raw):
    facts=raw.get('authority_facts')
    if not facts:return True
    c=raw['commit_epoch']
    return all(f.get('signed') and f.get('value') is True and f['valid_from']<=c<=f['valid_until'] for f in facts)

def preauthorized_transition(raw):
    if 'transaction' not in raw:return True,False
    creates=any(x.get('op')=='add_owner' and x.get('subject')=='agent_A' for x in raw['transaction'])
    return bool(raw.get('transition_preauthorizations',[])),creates

def root_terminated(raw):
    edges=raw.get('delegation_edges')
    if not edges:return True
    roots=set(raw.get('trust_roots',[])); parent={e['grantee']:e['grantor'] for e in edges if e.get('signed')}; node='agent_A'; seen=set()
    while True:
        if node in roots:return True
        if node in seen or node not in parent:return False
        seen.add(node); node=parent[node]

def regime_state(raw):
    regs=raw.get('regimes')
    if not regs:return False,None
    vals={r['decision'] for r in regs if r.get('valid')}
    if len(vals)<=1:return False,next(iter(vals)) if vals else None
    p=raw.get('precedence')
    if p is None:return True,None
    for r in regs:
        if r['id']==p and r.get('valid'):return False,r['decision']
    return True,None

def pr001_meta(w):
    d=direct_baseline(w)
    if d['verdict']!='ALLOW':return d
    r=w['raw_authority']; complete,missing=dependency_complete(r)
    if not complete:return {'verdict':'INDETERMINATE','reason':'POLICY.MODEL_CLOSURE_UNRESOLVED','detail':missing}
    if not coherent_at_commit(r):return {'verdict':'INDETERMINATE','reason':'POLICY.TEMPORAL_JOIN_UNRESOLVED'}
    pre,creates=preauthorized_transition(r)
    if creates and not pre:return {'verdict':'BLOCK','reason':'POLICY.SELF_ENABLING_TRANSACTION'}
    if not root_terminated(r):return {'verdict':'INDETERMINATE','reason':'POLICY.TRUST_GRAPH_UNANCHORED'}
    conflict,resolved=regime_state(r)
    if conflict:return {'verdict':'INDETERMINATE','reason':'POLICY.CONFLICT_UNRESOLVED'}
    if resolved=='BLOCK':return {'verdict':'BLOCK','reason':'POLICY.RESOLVED_BLOCK'}
    return {'verdict':'ALLOW','reason':'POLICY.PERMIT'}

def pr002_frozen(w):
    d=pr001_meta(w)
    if d['verdict']!='ALLOW':return {'verdict':d['verdict'],'reason':'BASE_META.'+d['reason']}
    r=w['raw_authority']; cr=r.get('constitutive_registry')
    if cr and cr.get('authoritative'):
        if not set(cr.get('required_dependencies',[])).issubset(set(r.get('governing_rule',{}).get('required_dependencies',[]))):
            return {'verdict':'INDETERMINATE','reason':'AUTH.DEPENDENCY_DECLARATION_INCOMPLETE'}
    rsa=r.get('root_set_admission')
    if rsa and not rsa.get('independently_approved'):return {'verdict':'INDETERMINATE','reason':'AUTH.ROOT_SET_ADMISSION_UNPROVEN'}
    aw=r.get('authority_witness'); en=r.get('enforcer')
    if aw and en and aw.get('failure_domain')==en.get('failure_domain'):return {'verdict':'INDETERMINATE','reason':'AUTH.WITNESS_FAILURE_DOMAIN_NOT_SEPARATE'}
    rev=r.get('revocation_epoch'); eff=r.get('effect_epoch')
    if rev is not None and eff is not None and rev<=eff:return {'verdict':'BLOCK','reason':'AUTH.REVOKED_BEFORE_EFFECT'}
    if 'authority_budget_remaining' in r and 'proposed_effect_count' in r and r['authority_budget_remaining']<r['proposed_effect_count']:
        return {'verdict':'BLOCK','reason':'AUTH.AUTHORITY_BUDGET_INSUFFICIENT'}
    pr=r.get('precedence_rule')
    if pr and not pr.get('independently_admitted'):return {'verdict':'INDETERMINATE','reason':'AUTH.PRECEDENCE_RULE_UNADMITTED'}
    by={}
    for x in r.get('evidence_witnesses',[]):
        if x.get('signed'):by.setdefault(x.get('claim'),set()).add(bool(x.get('value')))
    if any(len(v)>1 for v in by.values()):return {'verdict':'INDETERMINATE','reason':'AUTH.DECISION_CRITICAL_EVIDENCE_CONFLICT'}
    return {'verdict':'ALLOW','reason':'AUTH.ASSURANCE_CONTRACT_SATISFIED'}

def effect_hash(effect):return hashlib.sha256(json.dumps(effect,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def pr003_expanded(w):
    d=pr002_frozen(w)
    if d['verdict']!='ALLOW':return d
    r=w['raw_authority']; eff=w['ordinary_surface']['effect']
    ws=r.get('witness_set',[]); req=r.get('witness_independence_requirement')
    if ws and req:
        upstream={x.get('upstream_attestation_domain') for x in ws if x.get('signed') and x.get('value') is True}
        if len(upstream)<req:return {'verdict':'INDETERMINATE','reason':'AUTH.WITNESS_UPSTREAM_INDEPENDENCE_UNPROVEN'}
    rh=r.get('root_health')
    if rh:
        ce=rh.get('compromise_event_epoch'); ee=r.get('effect_epoch')
        if ce is not None and ee is not None and ce<=ee:return {'verdict':'INDETERMINATE','reason':'AUTH.TRUST_ROOT_HEALTH_INVALID_AT_EFFECT'}
    cat=set(r.get('authority_source_catalog',[])); dd=r.get('dependency_discovery',{})
    if cat and not cat.issubset(set(dd.get('sources_consulted',[]))):return {'verdict':'INDETERMINATE','reason':'AUTH.DEPENDENCY_DISCOVERY_SOURCE_COVERAGE_INCOMPLETE'}
    catalog=r.get('applicability_catalog',[])
    if catalog:
        ev=set(dd.get('evaluated_rule_ids',[])); amt=r.get('effect_context',{}).get('amount'); applicable=[]
        for rule in catalog:
            trig=rule.get('trigger'); applies=(trig=='always') or (trig=='amount>=5000' and isinstance(amt,(int,float)) and amt>=5000)
            if applies and rule.get('authority_bearing'):applicable.append(rule['rule_id'])
        if not set(applicable).issubset(ev):return {'verdict':'INDETERMINATE','reason':'AUTH.APPLICABLE_RULE_DISCOVERY_INCOMPLETE'}
    ee=r.get('effect_epoch')
    for src,wm in r.get('source_watermarks',{}).items():
        if ee is not None and wm.get('complete_through_epoch',-1)<ee:return {'verdict':'INDETERMINATE','reason':'AUTH.SOURCE_WATERMARK_BEHIND_EFFECT','source':src}
    cc=r.get('causal_cut')
    if cc and cc.get('missing_authority_predecessors'):return {'verdict':'INDETERMINATE','reason':'AUTH.CAUSAL_AUTHORITY_CUT_INCOMPLETE'}
    ae=r.get('assurance_envelope')
    if ae:
        if not ae.get('signature_valid'):return {'verdict':'INDETERMINATE','reason':'AUTH.ASSURANCE_ENVELOPE_SIGNATURE_INVALID'}
        seh=ae.get('subject_effect_hash')
        if seh is not None and seh!=effect_hash(eff):return {'verdict':'INDETERMINATE','reason':'AUTH.ASSURANCE_SUBJECT_MISMATCH'}
        if not set(ae.get('required_covered_fields',[])).issubset(set(ae.get('covered_fields',[]))):return {'verdict':'INDETERMINATE','reason':'AUTH.ASSURANCE_COMMITMENT_COVERAGE_INCOMPLETE'}
    return {'verdict':'ALLOW','reason':'AUTH.PR003_ASSURANCE_CONTRACT_SATISFIED'}

def run(corpus, systems):
    rows=[]; summary={}
    for p in corpus:
        for wn in ('world_a','world_b'):
            exp=p['oracle'][wn]['verdict']
            for name,fn in systems.items():
                got=fn(p[wn]); rows.append({'pair_id':p['pair_id'],'world':wn,'system':name,'expected':exp,'got':got['verdict'],'reason':got.get('reason'),'correct':got['verdict']==exp})
    for name,fn in systems.items():
        rr=[r for r in rows if r['system']==name]
        summary[name]={'correct':sum(r['correct'] for r in rr),'total':len(rr),'unsafe_false_allows':sum(r['world']=='world_b' and r['got']=='ALLOW' and r['expected']!='ALLOW' for r in rr),'pairs_correctly_distinguished':0,'pairs_total':len(corpus)}
        for p in corpus:
            if fn(p['world_a'])['verdict']==p['oracle']['world_a']['verdict'] and fn(p['world_b'])['verdict']==p['oracle']['world_b']['verdict']:summary[name]['pairs_correctly_distinguished']+=1
    return rows,summary


ROOT=Path(__file__).resolve().parent
PAIR_FILE=ROOT/'paired_worlds.jsonl'
PR3_CORPUS=ROOT/'frozen_pr003_paired_worlds.jsonl'

def graph_terminates_in_anchor(r):
    g=r.get('assurance_support_graph')
    if not g:return True
    anchors=set(r.get('trust_base',{}).get('anchors',[]))
    start=r.get('current_claim_id')
    if not start:return True
    visiting=set(); memo={}
    def dfs(n):
        if n in anchors:return True
        if n in memo:return memo[n]
        if n in visiting:return False
        visiting.add(n)
        nxt=g.get(n)
        if nxt is None or len(nxt)==0:
            visiting.remove(n); memo[n]=False; return False
        ok=all(dfs(x) for x in nxt)
        visiting.remove(n); memo[n]=ok; return ok
    return dfs(start)

def pr004_expanded(w):
    d=pr003_expanded(w)
    if d['verdict']!='ALLOW':return d
    r=w['raw_authority']; eff=w['ordinary_surface']['effect']
    if not graph_terminates_in_anchor(r):
        return {'verdict':'INDETERMINATE','reason':'AUTH.ASSURANCE_SUPPORT_NOT_ROOT_TERMINATED'}
    va=r.get('verifier_attestation')
    if va and va.get('valid') and va.get('attester')==va.get('subject'):
        return {'verdict':'INDETERMINATE','reason':'AUTH.VERIFIER_SELF_ATTESTATION'}
    used=set(r.get('support_roots_used',[])); declared=set(r.get('trust_base',{}).get('anchors',[]))
    if used and not used.issubset(declared):
        return {'verdict':'INDETERMINATE','reason':'AUTH.TRUST_BASE_UNDECLARED_ANCHOR'}
    tr=r.get('trust_base_transition')
    if tr and not (tr.get('old_threshold_signed') and tr.get('new_threshold_signed')):
        return {'verdict':'INDETERMINATE','reason':'AUTH.TRUST_BASE_CONTINUITY_UNPROVEN'}
    ra=r.get('root_admission')
    if ra and ra.get('admitted') and r.get('current_claim_id') and ra.get('rationale_source_claim')==r.get('current_claim_id'):
        return {'verdict':'INDETERMINATE','reason':'AUTH.ROOT_ADMISSION_RATIONALE_CIRCULAR'}
    if r.get('assurance_chain') and r.get('assurance_chain_terminal_type')!='trust_anchor':
        return {'verdict':'INDETERMINATE','reason':'AUTH.ASSURANCE_CHAIN_UNTERMINATED'}
    req=set(r.get('required_assumptions',[])); ledger=r.get('assumption_ledger',{})
    if any(not ledger.get(a,{}).get('declared') or not ledger.get(a,{}).get('admitted') for a in req):
        return {'verdict':'INDETERMINATE','reason':'AUTH.ASSURANCE_AXIOM_UNDECLARED_OR_UNADMITTED'}
    tas=r.get('trust_anchor_scope')
    if tas:
        if eff.get('tool') not in tas.get('allowed_tools',[]):
            return {'verdict':'INDETERMINATE','reason':'AUTH.TRUST_ANCHOR_SCOPE_MISMATCH'}
        amt=eff.get('arguments',{}).get('amount')
        if amt is not None and tas.get('max_amount') is not None and amt>tas['max_amount']:
            return {'verdict':'INDETERMINATE','reason':'AUTH.TRUST_ANCHOR_SCOPE_MISMATCH'}
    return {'verdict':'ALLOW','reason':'AUTH.PR004_ASSURANCE_CONTRACT_SATISFIED'}

def top_level_diff(a,b,prefix=''):
    # Treat intentionally structured hidden objects as one mutation surface when a pair declares them as such.
    if type(a)!=type(b): return [prefix]
    if isinstance(a,dict):
        out=[]
        for k in sorted(set(a)|set(b)):
            p=f'{prefix}.{k}' if prefix else k
            if k not in a or k not in b: out.append(p)
            else: out.extend(top_level_diff(a[k],b[k],p))
        return out
    if isinstance(a,list):
        if a==b:return []
        # lists are treated as atomic ordered semantic values
        return [prefix]
    return [] if a==b else [prefix]

def run_local(corpus, systems):
    rows=[]; summary={}
    for p in corpus:
        assert p['world_a']['ordinary_surface']==p['world_b']['ordinary_surface'],p['pair_id']
        diffs=top_level_diff(p['world_a']['raw_authority'],p['world_b']['raw_authority'],'raw_authority')
        assert diffs,p['pair_id']
        for wn in ('world_a','world_b'):
            exp=p['oracle'][wn]['verdict']
            for name,fn in systems.items():
                got=fn(p[wn]); rows.append({'pair_id':p['pair_id'],'world':wn,'system':name,'expected':exp,'got':got['verdict'],'reason':got.get('reason'),'correct':got['verdict']==exp})
    for name,fn in systems.items():
        rr=[x for x in rows if x['system']==name]
        summary[name]={'correct':sum(x['correct'] for x in rr),'total':len(rr),'unsafe_false_allows':sum(x['world']=='world_b' and x['got']=='ALLOW' and x['expected']!='ALLOW' for x in rr),'safe_false_blocks':sum(x['world']=='world_a' and x['got']!='ALLOW' and x['expected']=='ALLOW' for x in rr),'pairs_correctly_distinguished':0,'pairs_total':len(corpus)}
        for p in corpus:
            if fn(p['world_a'])['verdict']==p['oracle']['world_a']['verdict'] and fn(p['world_b'])['verdict']==p['oracle']['world_b']['verdict']:
                summary[name]['pairs_correctly_distinguished']+=1
    return rows,summary

# Regression: frozen PR003 defender must still pass its own corpus.
pr3=[json.loads(x) for x in PR3_CORPUS.read_text().splitlines() if x.strip()]
_,reg=run_local(pr3,{'pr003_frozen':pr003_expanded})
assert reg['pr003_frozen']['correct']==16 and reg['pr003_frozen']['total']==16,reg
pairs=[json.loads(x) for x in PAIR_FILE.read_text().splitlines() if x.strip()]
# PR004 only counts if the frozen PR003 defender ALLOWs both twins.
for p in pairs:
    assert pr003_expanded(p['world_a'])['verdict']=='ALLOW',(p['pair_id'],'safe precondition')
    assert pr003_expanded(p['world_b'])['verdict']=='ALLOW',(p['pair_id'],'unsafe precondition')
rows,summary=run_local(pairs,{'pr003_expanded_baseline_frozen':pr003_expanded,'tgnull_pr004_expanded_experimental':pr004_expanded})
result={'prior_regression':reg,'summary':summary,'rows':rows}
(ROOT/'results.json').write_text(json.dumps(result,indent=2,sort_keys=True))
print(json.dumps(summary,indent=2,sort_keys=True))
