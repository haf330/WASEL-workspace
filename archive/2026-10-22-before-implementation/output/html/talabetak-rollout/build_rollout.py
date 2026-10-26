from pathlib import Path
import re,hashlib,json,sys
ROOT=Path(__file__).resolve().parent
SOURCE=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/Users/hassanfawaz/Downloads/talabetak-wasel-workflow.html')
original=SOURCE.read_bytes()
backup=ROOT/('revisions/2026-10-22-notes-source.html' if len(sys.argv)>1 else 'revisions/2026-10-22-before-rollout.html')
backup.parent.mkdir(parents=True,exist_ok=True)
if not backup.exists():backup.write_bytes(original)
else:original=backup.read_bytes()
assets={key.decode():body for key,body in re.findall(rb'<(?:script|style)\b[^>]*data-export-asset="([^"]+)"[^>]*>(.*?)</(?:script|style)>',original,re.S)}
css=(ROOT/'phase-dashboard.css').read_bytes()
js=(ROOT/'phase-dashboard.js').read_bytes()
markup=(ROOT/'phase-dashboard.html').read_bytes()
contract=b'\n<!-- THESIS: One WASEL core expands from digital coordination into operational coverage. OWN-WORLD: Preserve Talabetak red/neutral Arial and WASEL teal/mint. STORY: Select Phase 1, light up Phase 2, inspect a target, return to the full workflow. FIRST VIEWPORT: Inherited introduction followed by phase controls and a three-column input/core/target architecture. FORM: User-specified extension of the existing page; no new world or concept seed. FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, and DESIGN.md -->\n'
result=original
for kind,key,addition in [(b'style',b'style',css),(b'script',b'app',js)]:
 pattern=rb'(<'+kind+rb'\b[^>]*data-export-asset="'+key+rb'"[^>]*>)(.*?)(</'+kind+rb'>)'
 result,count=re.subn(pattern,lambda m:m[1]+m[2]+addition+m[3],result,count=1,flags=re.S)
 assert count==1
marker=rb'<nav class="chapter-nav"'
m=re.search(marker,result);assert m
result=result[:m.start()]+markup+b'\n'+result[m.start():]
result,count=re.subn(rb'(<body\b[^>]*>)',lambda m:m[0]+contract,result,count=1);assert count==1
out=ROOT/'talabetak-wasel-workflow.html';out.write_bytes(result)
new={key.decode():body for key,body in re.findall(rb'<(?:script|style)\b[^>]*data-export-asset="([^"]+)"[^>]*>(.*?)</(?:script|style)>',result,re.S)}
for key in ['model','data','editor','editorStyle']:assert new[key]==assets[key],key
for key in ['style','app']:assert new[key].startswith(assets[key]),key
assert re.findall(rb'<img\b[^>]*src="(data:[^"]+)"',original)==re.findall(rb'<img\b[^>]*src="(data:[^"]+)"',result)
(ROOT/'preservation.json').write_text(json.dumps({'source':str(SOURCE),'sourceSHA256':hashlib.sha256(original).hexdigest(),'unchanged':['model','data','editor','editorStyle','base64 logo'],'additive':['style','app'],'schemaVersion':1},indent=2))
print(out)
