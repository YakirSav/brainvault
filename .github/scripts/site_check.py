#!/usr/bin/env python3
"""Live check: every sitemap URL returns 200 with a self canonical; every _redirects rule returns a 301 to its target."""
import re, sys, urllib.request, urllib.error, http.client, os
BASE = "https://brainvaultbooks.com"
UA = {"User-Agent": "BrainVault-SiteCheck/1.0 (+https://brainvaultbooks.com/)"}
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None
opener = urllib.request.build_opener(NoRedirect)
def get(url):
    try:
        r = opener.open(urllib.request.Request(url, headers=UA), timeout=30)
        return r.status, r.headers.get("Location"), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location"), ""
    except Exception as e:
        return 0, None, str(e)
problems, ok = [], 0
urls = re.findall(r"<loc>([^<]+)</loc>", open("sitemap.xml", encoding="utf-8").read())
for u in urls:
    code, loc, body = get(u)
    if code != 200:
        problems.append(f"{u} -> {code} {loc or ''}".strip()); continue
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', body) or re.search(r'<link[^>]+href=["\']([^"\']+)["\'][^>]*rel=["\']canonical', body)
    if not m or m.group(1) != u:
        problems.append(f"{u} canonical={m.group(1) if m else 'missing'}"); continue
    if len(re.findall(r"<h1[\s>]", body, re.I)) != 1:
        problems.append(f"{u} h1 count != 1"); continue
    ok += 1
redirect_rules = 0
if os.path.exists("_redirects"):
    for line in open("_redirects", encoding="utf-8"):
        p = line.split()
        if len(p) < 2 or line.startswith("#"): continue
        redirect_rules += 1
        want = p[2] if len(p) > 2 else "302"
        code, loc, _ = get(BASE + p[0])
        loc_path = (loc or "").replace(BASE, "")
        if str(code) != want or loc_path != p[1]:
            problems.append(f"redirect {p[0]} -> {code} {loc or ''} (want {want} {p[1]})")
summary = [f"## Site check", f"- Sitemap URLs OK: {ok}/{len(urls)}", f"- Redirect rules checked: {redirect_rules}", f"- Problems: {len(problems)}"] + [f"  - {x}" for x in problems]
print("\n".join(summary))
if os.environ.get("GITHUB_STEP_SUMMARY"):
    open(os.environ["GITHUB_STEP_SUMMARY"], "a").write("\n".join(summary) + "\n")
print(f"SITECHECK_RESULT ok={ok} total={len(urls)} problems={len(problems)}")
sys.exit(1 if problems else 0)
