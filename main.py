from pathlib import Path

line = "Deployed Friday after 200 green tests; prod found the 201st: a customer named O'Brien, who now legally owns my weekend."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
