"""Reusable URL + preregistration verifier for the editorial screen.

Usage:
    python check_links.py <url> [<url> ...]
        [--osf <registration-guid>]        # fetch registration date from the OSF API
        [--timeout 30]

Example:
    python check_links.py https://zenodo.org/records/23503684 ^
        https://osf.io/b58mc/ ^
        https://jodeleeuw.github.io/219-2026-replication/experiment/ ^
        https://doi.org/10.31234/osf.io/erp9w_v1 --osf b58mc

Notes:
  * Only the URLs in the manuscript's text that the metacheck `all_urls` module
    reports are the ones you normally need to check by hand.
  * A 403 usually means the publisher is blocking bots, NOT a dead link.
    A 404/000 may mean the link is genuinely broken or that the URL was mangled
    by GROBID text extraction (re-check by copying from the PDF directly).
"""
import sys, argparse, requests, json


def check(url, timeout):
    try:
        r = requests.head(url, timeout=timeout, allow_redirects=True)
        return r.status_code, str(r.url)
    except requests.RequestException as e:
        return None, f"unreachable ({type(e).__name__})"


def osf_date(guid):
    u = f"https://api.osf.io/v2/registrations/{guid}/"
    try:
        j = requests.get(u, timeout=30).json()
        a = j.get("data", {}).get("attributes", {})
        return {
            "title": a.get("title"),
            "date_registered": a.get("date_registered"),
            "public": a.get("public"),
        }
    except Exception as e:
        return {"error": str(e)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--osf", default=None)
    ap.add_argument("--timeout", type=int, default=30)
    args = ap.parse_args()

    print("=== URL check ===")
    for u in args.urls:
        code, final = check(u, args.timeout)
        verdict = "OK" if code in (200, 301, 302) else "CHECK"
        print(f"  {u}\n    -> {code} {final}   [{verdict}]")

    if args.osf:
        print("\n=== OSF preregistration ===")
        info = osf_date(args.osf)
        print(json.dumps(info, indent=2, ensure_ascii=False))
        if info.get("date_registered"):
            print("  Registration precedes data collection? Verify against the manuscript's "
                  "stated data-collection window (and the authors' footnote).")


if __name__ == "__main__":
    main()
