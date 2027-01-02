"""parity.mjs. The first group needs Node only. The browser tests need Playwright: set PLAYWRIGHT_DIR to a folder that has it."""
import json
import os
import pathlib
import re
import shutil
import subprocess
import tempfile

SKILL = pathlib.Path(__file__).resolve().parents[1] / "skills" / "frontend-lead-agent"
SCRIPT = SKILL / "scripts" / "parity.mjs"
SAMPLE = SKILL / "scripts" / "sample"


def node(code):
    r = subprocess.run(["node", "--input-type=module", "-e", f"import * as p from {json.dumps(SCRIPT.as_uri())};\n{code}"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


def cli(*args, cwd=None):
    r = subprocess.run(["node", str(SCRIPT), *map(str, args)], capture_output=True, text=True, cwd=cwd, timeout=180)
    assert "at async" not in r.stderr, r.stderr
    return r.returncode, r.stdout + r.stderr


def test_bad_input_is_one_line_and_exit_2():
    a = SAMPLE / "approved.html"
    for args in ([], [a], [a, "nowhere.html"], [a, a, "--widths", "wide"], [a, a, "--limit"], [a, a, "--nope"], [a, a, "--limit", "x"]):
        code, out = cli(*args)
        assert code == 2 and out.startswith("error: ") and len(out.strip().splitlines()) == 1, (args, out)


def test_no_playwright_is_said_and_never_a_pass():
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(SCRIPT, tmp)
        r = subprocess.run(["node", "parity.mjs", str(SAMPLE / "approved.html"), str(SAMPLE / "built.html")], capture_output=True, text=True, cwd=tmp)
        assert r.returncode == 2 and "Nothing was compared" in r.stderr and os.listdir(tmp) == ["parity.mjs"]


def test_sections_are_matched_by_words_not_by_place():
    s = [{"text": "One price nine euros", "heading": "One price", "id": ""}, {"text": "", "heading": "", "id": ""}, {"text": "Back to the top", "heading": "", "id": "foot"}]
    b = [{"text": "", "heading": "", "id": ""}, {"text": "News from us", "heading": "News", "id": ""}, {"text": "One price, ten euros", "heading": "One price", "id": ""}]
    got = node(f"console.log(JSON.stringify(p.matchSections({json.dumps(s)}, {json.dumps(b)})))")
    assert got == [[0, 2], [1, 0], [2, None], [None, 1]]


def test_facts_count_repeats_quotes_and_numbers():
    g = {"images": 1, "drawings": 0, "canvases": 0, "videos": 0, "backgrounds": 0}
    s = {"texts": ['He said "yes", twice', "1,234.50 euros", "New", "New"], "actions": ["Buy"], "graphics": g, "height": 100}
    b = {"texts": ["He said “yes”, twice", "1,234.05 euros", "New"], "actions": [], "graphics": {**g, "images": 0}, "height": 150}
    got = node(f"console.log(JSON.stringify(p.compareFacts({json.dumps(s)}, {json.dumps(b)})))")
    assert got[0] == 'words missing in the build: "1,234.50 euros", "New"', got
    assert "Buy" in got[2] and "images: 1 approved, 0 built" in got and "(+50%)" in got[-1]


# Found in the script sweep of 2 January 2027. This failed before v0.5.3.
def test_another_currency_or_percent_sign_is_a_difference():
    g = {"images": 0}
    def facts(a, b):
        s, d = ({"texts": [x], "actions": [x], "graphics": g, "height": 100} for x in (a, b))
        return node(f"console.log(JSON.stringify(p.compareFacts({json.dumps(s)}, {json.dumps(d)})))")
    for a, b in (("$49", "\u20ac49"), ("Save 20%", "Save 20"), ("500+ shops", "500 shops")):
        assert facts(a, b)[:2] == [f'words missing in the build: "{a}"', f'words only in the build: "{b}"'], (a, b)
    assert facts("$ 49 a month", "$49 a month.") == []


def browser_dir():
    d = os.environ.get("PLAYWRIGHT_DIR") or str(SKILL.parents[1])
    ok = subprocess.run(["node", "-e", "require.resolve('playwright')"], cwd=d, capture_output=True).returncode == 0
    if not ok:
        print("SKIPPED a browser test: no Playwright. Set PLAYWRIGHT_DIR to a folder that has it.")
    return d if ok else None


def test_browser_finds_what_the_build_lost():
    d = browser_dir()
    if not d:
        return
    with tempfile.TemporaryDirectory() as tmp:
        code, out = cli(SAMPLE / "approved.html", SAMPLE / "built.html", "--out", tmp + "/r", cwd=d)
        assert code == 1 and "scrolls sideways by" in out and "drawings: 1 approved, 0 built" in out
        assert "8 sections compared, " in out and "words missing in the build: \"Cancel by reply to any email\"" in out, out
        page = pathlib.Path(tmp, "r", "index.html").read_text()
        for f in re.findall(r'src="([^"]+)"', page):
            assert pathlib.Path(tmp, "r", f).stat().st_size > 100, f
        assert cli(SAMPLE / "approved.html", SAMPLE / "built.html", "--out", tmp + "/r", cwd=d)[0] == 2  # never writes over a report


def test_browser_same_page_passes_and_empty_page_does_not():
    d = browser_dir()
    if not d:
        return
    with tempfile.TemporaryDirectory() as tmp:
        code, out = cli(SAMPLE / "approved.html", SAMPLE / "approved.html", "--widths", "390", "--out", tmp + "/a", cwd=d)
        assert code == 0 and "4 sections compared, 0 to look at" in out, out
        empty = pathlib.Path(tmp, "empty.html")
        empty.write_text("<!doctype html><title>x</title><body></body>")
        code, out = cli(SAMPLE / "approved.html", empty, "--widths", "390", "--out", tmp + "/b", cwd=d)
        assert code == 2 and "NOT COMPARED: the built page shows nothing" in out, out
        code, out = cli(SAMPLE / "approved.html", "http://127.0.0.1:9/", "--widths", "390", "--out", tmp + "/c", cwd=d)
        assert code == 2 and "NOT COMPARED" in out, out
