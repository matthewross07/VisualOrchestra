"""Put the real stream records into the page.

    python3 build.py [out.html]        default: ../index.html

Reads mud_river_wy2015.json, checks each series against its two checksums
(the sum of its codes, and the sum of code x day number), and writes the page
with the data in place of /*DATA*/{}. Standard library only.
"""
import json, pathlib, sys

here = pathlib.Path(__file__).parent
d = json.loads((here / "mud_river_wy2015.json").read_text())
keep = ("P", "RBq", "RBc", "LBq", "LBc")
for k in keep:
    codes = [int(d[k][i:i + 2], 36) for i in range(0, len(d[k]), 2)]
    got = [sum(codes), sum(v * (i + 1) for i, v in enumerate(codes))]
    if got != d["check"][k]:
        sys.exit(f"{k}: checksum {got} does not match {d['check'][k]}; the data file is damaged")
data = json.dumps({k: d[k] for k in keep}, separators=(",", ":"))
template = (here / "template.html").read_text()
if "/*DATA*/{}" not in template:
    sys.exit("template.html has no /*DATA*/{} to fill")
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / "index.html"
out.write_text(template.replace("/*DATA*/{}", data))
print(out, len(template.replace("/*DATA*/{}", data)) // 1024, "KB")
