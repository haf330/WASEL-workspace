import json, sqlite3, sys, pathlib
root = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
n=0
for run in ["checker-replay","roles-tuning","roles-difficult","roles-attacks","hunt-tuning","stopping-tuning","stopping-tuning-x2","stopping-difficult","stopping-difficult-x2","stopping-attacks","stopping-attacks-x2"]:
    for db in sorted((root/run).glob("*/try-*/application.sqlite3")):
        story, tr = db.parent.parent.name, db.parent.name
        c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        roles = {}
        for (p,) in c.execute("select payload from coordination_participants"):
            p=json.loads(p); roles[p["thread_id"]]=p["role"]
        rows=[]
        for d,p in c.execute("select direction,payload from coordination_messages order by sequence"):
            p=json.loads(p)
            if d=="outbound":
                t=p["request"]["text"]; ts=p.get("claimed_at",""); who="WASEL -> "+roles.get(p["thread_id"],"?")
                if p.get("state")!="sent": who+=f" [{p.get('state')}]"
            else:
                t=p["text"]; ts=p.get("received_at",""); who=roles.get(p["thread_id"],"?")+" -> WASEL"
            t="\n".join(l for l in t.split("\n") if not l.startswith("Order SIM-")).strip()
            rows.append((ts,who,t))
        rows.sort(key=lambda r:r[0])
        summ = db.parent/"summary.json"
        head = ""
        if summ.exists():
            s=json.loads(summ.read_text()); head=json.dumps({k:s.get(k) for k in ("passed","story") if k in s})
        lines=[f"# {run} / {story} / {tr} {head}"]
        for ts,who,t in rows: lines.append(f"[{ts[5:16].replace('T',' ')}] {who}: {t}")
        (out/f"{run}__{story}__{tr}.txt").write_text("\n".join(lines)+"\n"); n+=1
print(n)
