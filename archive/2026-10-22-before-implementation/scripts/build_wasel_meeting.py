"""Bundle the authored meeting presentation as one offline HTML file."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "output/html/wasel-meeting"
template = (SOURCE / "presentation.template.html").read_text()
css = (SOURCE / "presentation.css").read_text()
js = (SOURCE / "presentation.js").read_text()
assert template.count("<!-- STYLE -->") == template.count("<!-- SCRIPT -->") == 1
assert "</script" not in js.lower()
html = template.replace("<!-- STYLE -->", "<style>\n" + css + "\n</style>")
html = html.replace("<!-- SCRIPT -->", "<script>\n" + js + "\n</script>")
destination = SOURCE / "index.html"
destination.write_text(html)
print(destination)
