#!/usr/bin/env python3
"""Mechanical SEO/AEO/GEO checks for a site or for individual pages.

Usage:
  visibility_audit.py site <origin>        robots.txt, AI bots, sitemap, llms.txt,
                                           Markdown negotiation, soft 404
  visibility_audit.py page <url> [<url>...] status, title, description, canonical,
                                           robots, hreflang, headings, JSON-LD,
                                           answer-first paragraph, internal links

Standard library only. It reads the raw HTML a crawler receives (no JavaScript),
which is the point: what it cannot see, a crawler may not see either.
"""

import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from html import unescape

UA = "Mozilla/5.0 (compatible; visibility-audit/1.0)"
TIMEOUT = 25

AI_BOTS = {
    "training": ["GPTBot", "ClaudeBot", "Google-Extended", "Applebot-Extended",
                 "CCBot", "Meta-ExternalAgent", "Bytespider", "cohere-ai"],
    "search": ["OAI-SearchBot", "Claude-SearchBot", "PerplexityBot", "Bingbot",
               "Googlebot", "DuckAssistBot", "Amazonbot"],
    "user fetch": ["ChatGPT-User", "Claude-User", "Perplexity-User",
                   "MistralAI-User", "Meta-ExternalFetcher"],
}


def fetch(url, accept=None):
    headers = {"User-Agent": UA}
    if accept:
        headers["Accept"] = accept
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            body = r.read()
            return r.status, r.geturl(), dict(r.headers), body.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, url, dict(e.headers), e.read().decode("utf-8", "replace")
    except Exception as e:  # network errors are reported, not raised
        return None, url, {}, str(e)


def text(html):
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", html))).strip()


def meta(html, name, attr="name"):
    for tag in re.findall(r"<meta\b[^>]*>", html, re.I):
        if re.search(r'%s\s*=\s*["\']%s["\']' % (attr, re.escape(name)), tag, re.I):
            m = re.search(r'content\s*=\s*(["\'])(.*?)\1', tag, re.I | re.S)
            return unescape(m.group(2)) if m else ""
    return None


def links_rel(html, rel):
    out = []
    for tag in re.findall(r"<link\b[^>]*>", html, re.I):
        if re.search(r'rel\s*=\s*["\'][^"\']*\b%s\b' % rel, tag, re.I):
            href = re.search(r'href\s*=\s*(["\'])(.+?)\1', tag, re.I)
            lang = re.search(r'hreflang\s*=\s*(["\'])(.+?)\1', tag, re.I)
            typ = re.search(r'type\s*=\s*(["\'])(.+?)\1', tag, re.I)
            out.append((href.group(2) if href else "", lang.group(2) if lang else "",
                        typ.group(2) if typ else ""))
    return out


def jsonld(html):
    types, errors, keys = [], [], set()
    for block in re.findall(r"<script[^>]+application/ld\+json[^>]*>(.*?)</script>", html, re.S | re.I):
        try:
            data = json.loads(block)
        except json.JSONDecodeError as e:
            errors.append(str(e))
            continue
        stack = [data]
        while stack:
            node = stack.pop()
            if isinstance(node, dict):
                t = node.get("@type")
                if t:
                    types.extend(t if isinstance(t, list) else [t])
                keys.update(node.keys())
                stack.extend(node.values())
            elif isinstance(node, list):
                stack.extend(node)
    return types, errors, keys


def flag(ok, label, detail=""):
    print(f"  [{'ok' if ok else '!!'}] {label}" + (f": {detail}" if detail else ""))


def audit_page(url):
    # Length thresholds are a wide floor; the references give the targets
    # (title 50-60 chars, description 110-160, answer-first 40-60 words).
    status, final, headers, html = fetch(url)
    print(f"\n== {url}")
    if status is None:
        flag(False, "fetch failed", html)
        return
    flag(status == 200 and final.rstrip("/") == url.rstrip("/"), "status", f"{status}" + (f" -> {final}" if final != url else ""))
    host = urllib.parse.urlparse(final).netloc

    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    title = text(m.group(1)) if m else ""
    flag(15 <= len(title) <= 70, "title", f"{len(title)} chars: {title}")
    desc = meta(html, "description") or ""
    flag(70 <= len(desc) <= 170, "description", f"{len(desc)} chars: {desc[:160]}")

    canon = [h for h, _, _ in links_rel(html, "canonical")]
    ok = len(canon) == 1 and canon[0].startswith("http") and canon[0].rstrip("/") == final.rstrip("/")
    flag(ok, "canonical", ", ".join(canon) or "missing")

    robots = meta(html, "robots") or ""
    xrobots = headers.get("X-Robots-Tag", "")
    flag("noindex" not in (robots + xrobots).lower(), "indexable", f"meta robots='{robots}' x-robots='{xrobots}'")

    alts = links_rel(html, "alternate")
    langs = [f"{l}" for _, l, _ in alts if l]
    md = [h for h, _, t in alts if "markdown" in t]
    if langs:
        flag("x-default" in langs, "hreflang", ", ".join(langs))
    flag(bool(md), "markdown alternate link", ", ".join(md) or "none")

    body = re.sub(r"<(script|style|noscript)\b.*?</\1>", " ", html, flags=re.S | re.I)
    heads = [(int(h[1]), text(t)) for h, t in re.findall(r"<(h[1-6])\b[^>]*>(.*?)</\1>", body, re.S | re.I)]
    h1s = [t for lvl, t in heads if lvl == 1]
    flag(len(h1s) == 1, "single H1", " | ".join(h1s) or "none")
    skips = [f"h{a}->h{b}" for (a, _), (b, _) in zip(heads, heads[1:]) if b > a + 1]
    flag(not skips, "heading levels", ", ".join(skips[:5]) or f"{len(heads)} headings, no skips")

    types, errors, keys = jsonld(html)
    flag(bool(types) and not errors, "JSON-LD", (", ".join(sorted(set(types))) or "none") + (f"; PARSE ERRORS: {errors}" if errors else ""))
    for k in ["author", "datePublished", "dateModified"]:
        if k not in keys:
            flag(False, f"JSON-LD {k}", "missing")

    m = re.search(r"<main\b.*?</main>", body, re.S | re.I)
    main = m.group(0) if m else body
    words = len(text(main).split())
    paras = [text(p) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", main, re.S | re.I)]
    paras = [p for p in paras if len(p.split()) >= 12]
    first = paras[0] if paras else ""
    n = len(first.split())
    flag(25 <= n <= 90, "answer-first paragraph", f"{n} words: {first[:220]}")
    hrefs = re.findall(r'<a\b[^>]*href\s*=\s*["\']([^"\'#]+)', main, re.I)
    internal = {urllib.parse.urljoin(final, h) for h in hrefs
                if urllib.parse.urlparse(urllib.parse.urljoin(final, h)).netloc == host}
    flag(len(internal) >= 5, "internal links out of main", f"{len(internal)} unique; {words} words in main")
    if not m:
        flag(False, "<main> element", "missing")


def audit_site(origin):
    origin = origin.rstrip("/")
    print(f"== {origin}")
    status, _, _, robots_txt = fetch(origin + "/robots.txt")
    flag(status == 200, "robots.txt", str(status))
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(robots_txt.splitlines() if status == 200 else [])
    for job, bots in AI_BOTS.items():
        blocked = [b for b in bots if not rp.can_fetch(b, origin + "/")]
        flag(not blocked, f"{job} bots allowed on /", "blocked: " + ", ".join(blocked) if blocked else "all")
    signal = sorted(set(re.findall(r"(?im)^content-signal:\s*(.+)$", robots_txt)))
    flag(bool(signal), "Content-Signal", "; ".join(signal) or "none")
    sitemaps = re.findall(r"(?im)^sitemap:\s*(\S+)", robots_txt) or [origin + "/sitemap.xml"]
    flag(bool(re.search(r"(?im)^sitemap:", robots_txt)), "Sitemap line in robots.txt", ", ".join(sitemaps))

    for sm in sitemaps[:3]:
        s_status, _, _, xml = fetch(sm)
        locs = re.findall(r"<loc>\s*(.*?)\s*</loc>", xml)
        kind = "index" if "<sitemapindex" in xml else "urlset"
        flag(s_status == 200 and bool(locs), f"sitemap {sm}", f"{s_status}, {kind}, {len(locs)} locs"
             + (", lastmod" if "<lastmod" in xml else ", no lastmod") + (", hreflang" if "hreflang" in xml else ""))
        if kind == "urlset" and locs:
            sections = {}
            for u in locs:
                seg = urllib.parse.urlparse(u).path.strip("/").split("/")[0] or "(root)"
                sections[seg] = sections.get(seg, 0) + 1
            top = sorted(sections.items(), key=lambda x: -x[1])[:12]
            print("       sections: " + ", ".join(f"{k}={v}" for k, v in top))

    for path in ["/llms.txt", "/llms-full.txt"]:
        l_status, _, _, body = fetch(origin + path)
        ok = l_status == 200 and body.lstrip().startswith("#")
        detail = f"{l_status}"
        if ok:
            h2 = re.findall(r"(?m)^## (.+)$", body)
            n_links = len(re.findall(r"\]\(http", body))
            detail += f", {len(body)} bytes, {n_links} links, sections: {', '.join(h2[:12])}"
        flag(ok, path, detail)

    h_status, _, headers, _ = fetch(origin + "/", accept="text/markdown")
    ctype = headers.get("Content-Type", "")
    flag("markdown" in ctype, "Accept: text/markdown on /", f"{h_status} {ctype}")
    i_status, _, _, _ = fetch(origin + "/index.md")
    flag(i_status == 200, "/index.md", str(i_status))
    link = headers.get("Link", "")
    flag(bool(link), "Link header", link[:200] or "none")

    n_status, _, _, _ = fetch(origin + "/this-page-should-not-exist-7f3a9c")
    flag(n_status == 404, "unknown route returns 404", str(n_status))
    for path in ["/feed.xml", "/rss.xml", "/.well-known/mcp/server-card.json"]:
        f_status, _, _, _ = fetch(origin + path)
        if f_status == 200:
            flag(True, path, "present")


def main(argv):
    if len(argv) < 3 or argv[1] not in ("site", "page"):
        print(__doc__)
        return 2
    if argv[1] == "site":
        audit_site(argv[2])
    else:
        for url in argv[2:]:
            audit_page(url)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
