"""Build the browseable R2 initial-check site from the committed `results/`.

Scans `results/<submission-id>/`, copies each checked submission into the output
site tree, and generates an index page that lists every submission with a link to
its `OUTCOMES.html` (served as `<submission-id>/index.html`). Runs with plain
Python (stdlib only) so it works in CI.

Usage:
    python _tools/build_site.py [--results <dir>] [--out <dir>]
        [--base ""] [--logo <path>]

  --results  where the per-submission result folders live (default: repo results/)
  --out      where the built site is written (default: repo _site/)
  --base     base path prepended to links, e.g. "/initialcheck" or "" (default "")
  --logo     path to the R2 logo (default: repo logo.png)
"""
import argparse
import html
import re
import shutil
import sys
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def extract_meta(outcomes_html: str) -> dict:
    """Pull title / submission id / date out of a generated OUTCOMES.html."""
    meta = {}
    m = re.search(r'<p class="r2-subtitle">([^<]+)</p>', outcomes_html)
    if m:
        meta["title"] = html.unescape(m.group(1)).strip()
    m = re.search(r'r2-meta-date">([^<]+)</div>\s*<div>([^<]+)</div>', outcomes_html)
    if m:
        meta["id"] = m.group(1).strip()
        meta["date"] = m.group(2).strip()
    if not meta.get("title"):
        m = re.search(r"<title>Initial checks\s*-\s*([^<]+)</title>", outcomes_html)
        if m:
            meta["title"] = html.unescape(m.group(1)).strip()
    return meta


def desk_signal(findings: dict) -> str:
    for line in findings.get("summary", []):
        m = re.search(r"Desk-stage signal:\s*(.+)", str(line))
        if m:
            return m.group(1).strip()
    return ""


def read_json(path: Path) -> dict:
    try:
        import json
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def iter_submissions(results_dir: Path):
    """Yield (id, path) for every folder that looks like a checked submission."""
    if not results_dir.exists():
        return
    for p in sorted(results_dir.iterdir()):
        if not p.is_dir():
            continue
        if p.name.startswith("."):
            continue
        # A submission folder must contain OUTCOMES.html or findings.json
        if (p / "OUTCOMES.html").exists() or (p / "findings.json").exists():
            yield p.name, p


def build(results_dir: Path, out_dir: Path, base: str, logo: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    submissions = []

    for sid, path in iter_submissions(results_dir):
        # Copy the folder into the site tree.
        dest = out_dir / sid
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(path, dest)

        # Make sure the folder has an index.html (landing page).
        index = dest / "index.html"
        if not index.exists():
            outcomes = dest / "OUTCOMES.html"
            if outcomes.exists():
                shutil.copyfile(outcomes, index)

        meta = {"id": sid}
        findings = read_json(path / "findings.json")
        meta["signal"] = desk_signal(findings)
        if (path / "OUTCOMES.html").exists():
            m = extract_meta((path / "OUTCOMES.html").read_text(encoding="utf-8"))
            meta.update({k: v for k, v in m.items() if v})
        meta.setdefault("title", meta.get("id"))
        meta.setdefault("date", date.fromtimestamp(
            (path / "OUTCOMES.html").stat().st_mtime if (path / "OUTCOMES.html").exists()
            else path.stat().st_mtime).isoformat())
        submissions.append(meta)

    if logo and logo.exists():
        try:
            shutil.copyfile(logo, out_dir / "logo.png")
        except Exception:
            pass

    # Index page.
    rows = []
    for s in sorted(submissions, key=lambda x: str(x.get("date", "")), reverse=True):
        sig = html.escape(s.get("signal") or "—")
        rows.append(
            f'<tr><td><a href="{html.escape(s["id"])}/">{html.escape(str(s["id"]))}</a></td>'
            f'<td>{html.escape(str(s.get("title", "")))}</td>'
            f'<td>{html.escape(str(s.get("date", "")))}</td>'
            f'<td>{sig}</td></tr>')

    if rows:
        table = ('<table><thead><tr><th>Submission</th><th>Title</th>'
                 '<th>Checked</th><th>Desk-stage signal</th></tr></thead>'
                 f'<tbody>{"".join(rows)}</tbody></table>')
    else:
        table = '<p class="note">No checked submissions yet. Run a check and push <code>results/&lt;submission-id&gt;/</code>.</p>'

    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>R2 Initial Editorial Checks</title>
<style>
:root{{--accent:#009dd0;--accent-dark:#00769c;--accent-soft:#e6f5fa;--ink:#1c2733;
  --ink-soft:#4a5866;--muted:#75828f;--rule:#cfe8f2;--bg:#ffffff;--bg-alt:#f6f8fa;
  --sans:"Carlito","Calibri","Segoe UI",Arial,sans-serif;--serif:"Carlito","Calibri",Georgia,serif;}}
*{{box-sizing:border-box}}html,body{{margin:0;padding:0}}
body{{font-family:var(--sans);max-width:960px;margin:0 auto;padding:0 1rem 3rem;
  color:var(--ink);line-height:1.55;background:var(--bg);font-size:16px;}}
.r2-header{{display:flex;flex-direction:column;align-items:flex-start;padding:1.25rem 0 1rem;
  border-bottom:3px solid var(--accent);margin-bottom:.5rem;}}
.r2-logo{{height:56px;width:auto;display:block;}}
.r2-brand{{margin-top:1.1rem;}}
.r2-brand h1{{font-family:var(--serif);font-size:1.55rem;line-height:1.2;margin:0 0 .3rem;
  color:var(--ink);font-weight:700;}}
.r2-brand .r2-subtitle{{color:var(--ink-soft);font-size:1rem;margin:0;}}
h2{{font-family:var(--serif);font-size:1.25rem;color:var(--ink);border-bottom:2px solid var(--accent);
  padding-bottom:.35rem;margin:2.2rem 0 .8rem;}}
table{{border-collapse:collapse;width:100%;margin:1rem 0;}}
th,td{{border:1px solid var(--rule);padding:.5rem .7rem;text-align:left;vertical-align:top;font-size:.95rem;}}
th{{background:var(--accent-soft);color:var(--accent-dark);font-weight:700;border-bottom:2px solid var(--accent);}}
td:first-child{{white-space:nowrap;}}
tr:nth-child(even) td{{background:var(--bg-alt);}}
a{{color:var(--accent-dark);text-decoration:none;font-weight:600;}}
a:hover{{color:var(--accent);text-decoration:underline;}}
.note{{color:var(--muted);font-size:.9rem;}}
</style></head><body>
<header class="r2-header">
  <img src="logo.png" alt="Replication Research (R2)" class="r2-logo">
  <div class="r2-brand"><h1>Initial editorial checks</h1>
    <p class="r2-subtitle">Replication Research &mdash; pre-review screening of submitted manuscripts</p></div>
</header>
<h2>Submissions checked</h2>
{table}
</body></html>"""

    (out_dir / "index.html").write_text(page, encoding="utf-8")
    print(f"Built site in {out_dir} ({len(submissions)} submission(s)).")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default=str(REPO_ROOT / "results"))
    ap.add_argument("--out", default=str(REPO_ROOT / "_site"))
    ap.add_argument("--base", default="")
    ap.add_argument("--logo", default=str(REPO_ROOT / "logo.png"))
    args = ap.parse_args()
    build(Path(args.results), Path(args.out), args.base, Path(args.logo))


if __name__ == "__main__":
    main()
