import json
import sys
from pathlib import Path
import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

base = Path(__file__).resolve().parent
if len(sys.argv) != 2:
   raise SystemExit("Usage: python generate.py NOM")
name = sys.argv[1]
if name not in {"simple", "packages", "accounts", "dynamic"}:
    raise SystemExit("Exemple inconnu")
data = json.loads((base / (name + ".json")).read_text(encoding="utf-8"))
env = Environment(
    loader=FileSystemLoader(base / "templates"),
    undefined=StrictUndefined,
    trim_blocks=True, lstrip_blocks=True,
    keep_trailing_newline=True,
)
template = env.get_template(name + ".yml.j2")
rendered = template.render(**data)
parsed = yaml.safe_load(rendered)
if not isinstance(parsed, list) or not parsed:
    raise ValueError("Un playbook doit etre une liste non vide")
output = base / (name + ".yml")
output.write_text(rendered, encoding="utf-8")
print(output)

