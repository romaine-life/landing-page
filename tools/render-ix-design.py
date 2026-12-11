"""Render ix.md (ix/ix, c-ixexe branch) as romaine.life/ix/design/.

Nelson's words become <q class="his">, corrected per kb quoting-nelson-verbatim
(2026-12-10): grammar, capitals and punctuation fixed, emphasis in italics.
Usage: python -I tools/render-ix-design.py <ix.md> <out.html> <commit> <date> <pylib>
"""
import html
import re
import sys

src, out, commit, date, pylib = sys.argv[1:6]
sys.path.insert(0, pylib)
import markdown  # noqa: E402

text = open(src, encoding="utf-8").read()

# Exact typed wording -> corrected wording. Each must occur in ix.md.
HIS = {
    "there is NO concept of not having one of the apps i build; those aren't optional apps. they are baked in, the way starting programs are baked into an OS.":
        "There is <em>no</em> concept of not having one of the apps I build; those aren't optional apps. They are baked in, the way starting programs are baked into an OS.",
    "focusing on fundamentals and not the flavor of the week":
        "focusing on fundamentals and not the flavor of the week",
    "if i have to work hard to decide, but eventually i get the tool that matched, and it matched because i chose it and not because i got lucky, that's what's important.":
        "If I have to work hard to decide, but eventually I get the tool that matched, and it matched because I chose it and not because I got lucky, that's what's important.",
    "i WANT the undefined behavior. i want the chaos.":
        "I <em>want</em> the undefined behavior. I want the chaos.",
    "what if the whole ecosystem made a promise that it could recover from a crash at ease? and what if the cost of forcing that isolation was a land of strangers":
        "What if the whole ecosystem made a promise that it could recover from a crash at ease? And what if the cost of forcing that isolation was a land of strangers?",
    "the parts we reinvent, we DO reinvent with a clear agenda to do things our way and get value":
        "The parts we reinvent, we <em>do</em> reinvent with a clear agenda to do things our way and get value.",
    "does my wood need to declare that it's going to be put into the roof?":
        "Does my wood need to declare that it's going to be put into the roof?",
    "i want version 1.5.3":
        "I want version 1.5.3",
    "we don't PIN the commit, it's just metadata":
        "We don't <em>pin</em> the commit; it's just metadata",
    "managing version numbers doesn't hold up in a busy system":
        "Managing version numbers doesn't hold up in a busy system",
    "the current issue should just be fixed":
        "The current issue should just be fixed",
    "i would just fork vim if i wanted it":
        "I would just fork vim if I wanted it",
    "I don't want guests to pay rent. I just want new residents":
        "I don't want guests to pay rent. I just want new residents.",
    "i like the thought that a change to any part of the world is felt":
        "I like the thought that a change to any part of the world is felt.",
    "ram is the proper storage level.":
        "RAM is the proper storage level.",
    "it's like apps that design for DR and end up with HA":
        "It's like apps that design for DR and end up with HA.",
    "what if the idea that you just 'build using a compiler' is itself a very surface-level idea?":
        "What if the idea that you just ‘build using a compiler’ is itself a very surface-level idea?",
    "i welcome all these errors... that's why i came to C.":
        "I welcome all these errors… That's why I came to C.",
    "if something waits forever, it should be fixed in a way that solves the problem everywhere":
        "If something waits forever, it should be fixed in a way that solves the problem everywhere.",
    "don't protect it like prod, that's part of the ethos of 'one consumer'":
        "Don't protect it like prod; that's part of the ethos of ‘one consumer’.",
    "once i get in and swim around and see the pain points, it's a lot easier to decide what matters to me":
        "Once I get in and swim around and see the pain points, it's a lot easier to decide what matters to me.",
}

tokens = {}
for i, (typed, fixed) in enumerate(HIS.items()):
    needle = '"' + typed + '"'
    assert needle in text, typed
    tok = f"HISQUOTE{i:02d}X"
    text = text.replace(needle, tok)
    tokens[tok] = f'<q class="his">{fixed}</q>'

# Any other double-quoted span left is someone else's wording (a term, an agent's phrase): typographic quotes.
leftover = re.findall(r'"([^"\n]+)"', text)

# python-markdown wants four spaces per list level; ix.md indents by two.
text = re.sub(r"^((?:  )+)(?=[-*] |\d+\. )", lambda m: "    " * (len(m.group(1)) // 2), text, flags=re.M)

# A list straight after a paragraph line needs a blank line before it in python-markdown.
text = re.sub(r"^(?![ \t]*(?:[-*] |\d+\. |#))([ \t]*\S[^\n]*)\n(?=[ \t]*(?:[-*] |\d+\. ))", "\\1\n\n", text, flags=re.M)

title_line, body = text.split("\n", 1)
title = title_line.lstrip("# ").strip()

md = markdown.Markdown(extensions=["toc", "sane_lists"], extension_configs={"toc": {"toc_depth": "2"}})
body_html = md.convert(body)
toc_items = [(t["id"], t["name"]) for t in md.toc_tokens]

for tok, q in tokens.items():
    assert tok in body_html or tok in title, tok
    body_html = body_html.replace(tok, q)
body_html = re.sub(r'"([^"<>\n]+)"(?![^<]*>)', "“\\1”", body_html)

# A corrected quote that ends a sentence keeps its own stop: no second one after it.
body_html = re.sub(r"([.?!…])(</q>)[.,]", r"\1\2", body_html)

toc = "\n".join(f'<li><a href="#{i}">{n}</a></li>' for i, n in toc_items)
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ix design document</title>
  <meta name="description" content="ix.md, the design document of Nelson's world: one process, its build in C, its queue and its move.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+Condensed:wght@500;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap">
  <link rel="stylesheet" href="style.css">
</head>
<body>
<div class="wrap">
  <header class="doc">
    <span class="eyebrow"><a href="/">romaine.life</a> · <a href="/ix/">ix</a> · the design document</span>
    <h1>{html.escape(title)}</h1>
    <span class="meta">ix.md in <a href="https://forgejo.romaine.life/ix/ix/src/branch/c-ixexe/ix.md">ix/ix</a> (the C world's branch until birth), as of {date}, commit {commit} · Nelson's words are in <span class="his-c">this colour</span>, with spelling, capitals and punctuation corrected and his emphasis in italics</span>
  </header>
  <nav class="toc" aria-label="Sections">
    <h2>Sections</h2>
    <ol>
{toc}
    </ol>
  </nav>
  <main>
{body_html}
  </main>
</div>
</body>
</html>
"""
open(out, "w", encoding="utf-8", newline="\n").write(page)
print("quotes:", len(tokens), "sections:", len(toc_items), "other quoted spans:", leftover)
