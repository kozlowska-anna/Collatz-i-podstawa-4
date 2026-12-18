"""Opcjonalna kontrola matematyki w lokalnym HTML. Uruchom z katalogu repozytorium.

python3 -B -m testy.sprawdz_html
Wymaga dostępnego polecenia node. Uruchamia funkcje z zaufanej kopii laboratorium.
"""
from pathlib import Path
import json
import shutil
import subprocess

from collatz_kod import kod, napis, zwykle_kroki


def przypadki():
    for b in range(2, 61):
        for maleje in (False, True):
            for n in (0, 1, 3, 7, 10, 12, 47, 51, 60, 1234, 100000000000000000000047):
                x = kod(n, b, maleje)
                yield str(n), False, b, maleje, str(x), zwykle_kroki(x, 10000)
    for s in ("AI", "IA", "ANIA", "XD", "47", "", "Żółć", "🌷!", "0", " A",
              "\ufeffa", "a\0", "😅🤗"):
        x = napis(s)
        yield s, True, 4, False, str(x), zwykle_kroki(x, 10000)


def main():
    node = shutil.which("node")
    if not node:
        raise SystemExit("Pomijam test opcjonalny. Nie znaleziono polecenia node.")
    page = (Path(__file__).resolve().parents[1] / "laboratorium.html").read_text(encoding="utf-8")
    funkcje = page.split("<script>", 1)[1].split("const elem=id=>", 1)[0]
    js = funkcje + "\nconst cases=" + json.dumps(list(przypadki())) + ";\n" + r"""
const assert = require("node:assert/strict");
for (const [raw, text, b, down, expected, steps] of cases) {
    const a = prepare(raw, text, b, down);
    assert.equal(a.rows[0].x, BigInt(expected));
    assert.equal(a.cost, steps);
    if (text) assert.equal(readText(a.rows, a.digits.length), raw);
    for (let i=0; i<a.digits.length; i++) {
        assert.equal(a.rows[i].y, a.rows[i+1].x);
        assert.equal(a.rows[i].d, a.digits[a.digits.length-1-i]);
    }
}
const sample = prepare("ANIA", true, 4, false);
assert.equal(readText(sample.rows, 8), "AN");
assert.equal(sample.rows[8].x, 12679957n);
assert.equal(sample.cost-sample.rows[8].cost, 47);
console.log("OK. Zgodność obliczeń Python i JavaScript w", cases.length, "przypadkach.");
"""
    subprocess.run([node, "-"], input=js.encode("utf-8"), check=True)


if __name__ == "__main__":
    main()
