from pathlib import Path
import re,json,hashlib
ROOT=Path(__file__).resolve().parent
PARENT=ROOT.parent
source=PARENT/'revisions/2026-10-22-before-animations.html'
original=source.read_bytes()
css=(ROOT/'animation.css').read_bytes();js=(ROOT/'animation.js').read_bytes();markup=(ROOT/'animation.html').read_bytes()
assets=lambda data:{k.decode():v for k,v in re.findall(rb'<(?:script|style)\b[^>]*data-export-asset="([^"]+)"[^>]*>(.*?)</(?:script|style)>',data,re.S)}
before=assets(original);result=original
for kind,key,addition in [(b'style',b'style',css),(b'script',b'app',js)]:
 pattern=rb'(<'+kind+rb'\b[^>]*data-export-asset="'+key+rb'"[^>]*>)(.*?)(</'+kind+rb'>)'
 result,count=re.subn(pattern,lambda m:m[1]+m[2]+addition+m[3],result,count=1,flags=re.S);assert count==1
result,count=re.subn(rb'(<nav class="view-tabs"[^>]*>.*?)(</nav>)',lambda m:m[1]+b'<button class="view-tab" id="anim-tab" type="button" role="tab" aria-selected="false" aria-controls="animation-view" tabindex="-1">Live Job Animations</button>'+m[2],result,count=1,flags=re.S);assert count==1
result=result.replace(b'</main>',markup+b'\n</main>',1)
contract=b'\n<!-- LIVE JOB ANIMATIONS. THESIS: Each job has a distinct minimal graph showing its reasoning and handoffs. OWN-WORLD: Inherited Arial, white/red Talabetak and teal/mint WASEL; amber identifies waiting. STORY: Select a job, play or step through, choose an outcome, return to its scope. FIRST VIEWPORT: Three main tabs, phase-grouped job pills, one 520px graph and presenter controls. FORM: User-specified extension with per-job SVG coordinates; no new-world seed or comp. FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, and DESIGN.md -->\n'
result=re.sub(rb'(<body\b[^>]*>)',lambda m:m[0]+contract,result,count=1)
after=assets(result)
for key in ['model','data','editor','editorStyle']:assert after[key]==before[key],key
for key in ['app','style']:assert after[key].startswith(before[key]),key
assert re.findall(rb'<img\b[^>]*src="(data:[^"]+)"',original)==re.findall(rb'<img\b[^>]*src="(data:[^"]+)"',result)
output=PARENT/'talabetak-wasel-workflow.html';output.write_bytes(result)
(ROOT/'preservation.json').write_text(json.dumps({'sourceSHA256':hashlib.sha256(original).hexdigest(),'unchanged':['model','data','editor','editorStyle','base64 logo'],'additive':['app','style'],'notesPreserved':13},indent=2))
print(output)
