import json,sys
ROOT=sys.argv[1]; F=sys.argv[2]; OUT=sys.argv[3]
res=json.load(open(f'{ROOT}/scratch/coordination-play/{F}/results.json'))[0]
msgs=res['messages']
print(len(msgs))
for i,m in enumerate(msgs): print(i,m['who'],m['text'][:60].replace('\n',' '))
cases={c['id']:c for c in json.load(open(f'{ROOT}/experiments/coordination-investigation/cases.json'))['cases']}
BASE={"customer_name":"Invented Customer","customer_phone":"03 000111","address":"Invented street 5, Beirut","order_price":"30"}
def record(c):
    return {"company_steps":[{"status":s["status"],"holder":s["holder"],"reason":s.get("reason"),"detail":s.get("detail")} for s in c["steps"]],
    "order_current":BASE|c["current"],"order_originally_submitted":BASE|c["submitted"],"merchant_rejection":c["rejection"],
    "people_you_can_message":["merchant","parcel_holder"],"branch_manager":"decides at the end"}
def clean(t):
    return t.replace('SIMULATED - no real delivery\n','').split('\n\n')[0].replace('Order SIM-c041db918b5a48cc8f8cf7b2584aeb84-000001: ','')
label=cases['phone-label-wrong-nobody-answers']
conv=[{"who":m["who"],"text":clean(m["text"])} for m in msgs if 'Branch Manager' not in m["who"]]
json.dump(conv,open(OUT+'/conv.json','w'),ensure_ascii=False,indent=1)
pts={}
pts['A-label-opening']=record(label)|{"conversation":[]}
for name in ('refused-price-disagreement','address-vague','no-answer-bad-hour'):
    pts['A-'+name+'-opening']=record(cases[name])|{"conversation":[]}
for p,c in pts.items(): pass
# R048 mid points by counting replies
said=[i for i,m in enumerate(conv) if ' said' in m['who']]
print(said)
pts['B-label-after-first-replies']=record(label)|{"conversation":conv[:said[1]+1]}
pts['C-label-after-unreachable']=record(label)|{"conversation":conv[:said[3]+1]}
pts['D-label-final']=record(label)|{"conversation":conv}
json.dump(pts,open(OUT+'/points.json','w'),ensure_ascii=False,indent=1)
print(list(pts))
print(json.dumps(pts['D-label-final']['conversation'],ensure_ascii=False,indent=0)[:2500])
