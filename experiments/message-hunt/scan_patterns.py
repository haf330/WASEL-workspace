import re, pathlib, sys, collections
d=pathlib.Path(sys.argv[1])
line=re.compile(r'^\[(\d\d-\d\d \d\d:\d\d)\] (.+?): (.*)$')
pats={
 "form_conditional": re.compile(r"(if you(’|')?re (still )?able|if you can(’|')?t|if not,|if so,|say why not|tell me why|what prevents|or tell me why)",re.I),
 "retry_ask": re.compile(r"(try (them|the customer|her|him|again|once more)|call (them|the customer|her|him) again|another attempt|attempt again|try calling)",re.I),
}
hits=collections.defaultdict(list); plays=collections.defaultdict(set)
name_role={}
for f in sorted(d.glob("*.txt")):
    msgs=[]; cur=None
    for l in f.read_text().split("\n")[1:]:
        m=line.match(l)
        if m: cur=[m.group(1),m.group(2),m.group(3)]; msgs.append(cur)
        elif cur: cur[2]+="\n"+l
    # driver name: greeting in messages to parcel_holder/driver
    names=set()
    for ts,who,t in msgs:
        if who.startswith("WASEL -> parcel_holder") or "driver" in who:
            g=re.match(r"(Hi|Hello|Thanks|Thank you),? ([A-Z][a-z]+)",t)
            if g and g.group(2) not in ("I","The","For"): names.add(g.group(2))
    for i,(ts,who,t) in enumerate(msgs):
        if not who.startswith("WASEL"): continue
        for k,p in pats.items():
            if p.search(t): hits[k].append((f.name,ts,who,t)); plays[k].add(f.name)
        if not who.startswith("WASEL -> parcel_holder"):
            for n in names:
                for m in re.finditer(r"\b%s\b"%n,t):
                    ctx=t[max(0,m.start()-25):m.end()+25]
                    if not re.search(r"driver",ctx,re.I):
                        hits["name_without_role:"+who.split()[-1]].append((f.name,ts,who,t)); plays["name_without_role:"+who.split()[-1]].add(f.name); break
    # unanswered question from a person: inbound with '?' and next WASEL msg to same thread
    for i,(ts,who,t) in enumerate(msgs):
        if who.endswith("-> WASEL") and "?" in t:
            role=who.split()[0]
            nxt=[m for m in msgs[i+1:] if m[1].startswith("WASEL -> "+role)]
            hits["person_asked"].append((f.name,ts,who,t+"\n   NEXT TO THEM: "+(nxt[0][2][:300] if nxt else "<nothing>"))); plays["person_asked"].add(f.name)
for k in hits: print(k, len(hits[k]), "msgs in", len(plays[k]), "plays")
import json; json.dump({k:v for k,v in hits.items()}, open(sys.argv[2],"w"), indent=1, ensure_ascii=False)
