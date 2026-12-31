"""Writes the research and résumé pages under home/. Run from the repository root.

Résumé wording comes from app/content/engineering-resume.json, the same file the PDF is built from.
"""
import json
from html import escape
from pathlib import Path

BASE = "https://fatgezimb.github.io/fatgezim-portfolio/"
home = Path("home/index.html").read_text()
icon = home[home.index('<link rel="icon"'):].split("\n")[0]
POSTER = "../media/fatgezim-bela-computational-neuroscience-poster.pdf"


def page(slug, title, desc, share, cls, body, foot):
    url = f"{BASE}{slug}/"
    out = Path(f"home/{slug}/index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}media/{share}"><meta name="twitter:card" content="summary_large_image">
{icon}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="../site.css">
<script>try{{var t=localStorage.getItem('zim-theme');if(t==='dark'||t==='light')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body class="{cls}">
<a class="skip" href="#top">Skip to the page</a>
<header><div class="w bar">
<a class="name" href="../index.html">Zim Bela</a>
<nav id="nav" aria-label="Main"><a href="../index.html#work">Work</a><a href="../index.html#research">Research</a><a href="../index.html#about">About</a><a href="../index.html#contact">Contact</a></nav>
<button class="ic" id="theme" type="button">Dark</button>
<button class="ic" id="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
</div></header>
<main id="top">
{body}
</main>
<footer><div class="w"><span>© 2026 Fatgezim Bela</span>{foot}</div></footer>
<script src="../site.js"></script>
</body>
</html>
''')
    print(out)


STEPS = [
    ("Start with overlapping images", "Microscope", "Two or more fluorescent images cover different parts of the same neuron."),
    ("Split the color channels", "Fiji/ImageJ", "Each image holds two signals. Separating them lets each one be worked on alone."),
    ("Build an artificial membrane", "Fiji/ImageJ", "Adding the two signals together gives the cell one outline to follow."),
    ("Stitch the parts together", "Vaa3D", "The images are saved as Vaa3D raw files and joined, so the branches run on past the old edges."),
    ("Trace the branches", "NeuTube", "The software suggests a path and a person guides it, branch by branch."),
    ("Save the neuron as a tree", "NeuTube", "The finished tracing is a digital tree that can be compared with other neurons."),
]
steps = "".join(f"<li><h3>{a}</h3><span>{b}</span><p>{c}</p></li>" for a, b, c in STEPS)
page("research", "Tracing neurons at George Mason · Zim Bela",
     "How overlapping microscope images of a fruit fly larva neuron became a digital reconstruction. Research poster by Fatgezim Bela, Sumit Nanda and Giorgio A. Ascoli.",
     "research-share.jpg", "case", f'''<div class="open"><div class="w"><h1>Tracing a neuron</h1><p class="line">Turning overlapping microscope images into a digital model of one nerve cell.</p><div class="bs"><a class="b solid" href="{POSTER}">Read the poster (PDF)</a></div>
<div class="two"><figure><img src="../media/neuron.webp" width="1398" height="1404" alt="Fluorescence microscope image of a Class 4 neuron, with a bright cell body and long thin branches"><figcaption>A Class 4 neuron under the microscope</figcaption></figure><figure><img src="../media/tracing.webp" width="1262" height="1192" alt="Digital reconstruction of a Class 4 neuron, with branches drawn in red and green"><figcaption>A finished reconstruction of a Class 4 neuron</figcaption></figure></div>
<dl><div><dt>My part</dt><dd>Co-author, working on image processing and tracing</dd></div><div><dt>With</dt><dd>Sumit Nanda and Giorgio A. Ascoli</dd></div><div><dt>Where</dt><dd>Centers for Neural Informatics, Structures &amp; Plasticity, George Mason University</dd></div></dl></div></div>
<section class="beat"><div class="w"><div class="say"><h2>One neuron didn’t fit in one picture.</h2><div><p>A Class 4 neuron in a fruit fly larva spreads its branches wide. At the zoom needed to see them, the branches run off the edge of the image.</p><p>So the same cell is photographed in overlapping parts. Before anyone can measure it, those parts have to become one picture, and that picture has to become data.</p></div></div></div></section>
<section class="beat"><div class="w"><h2>Six steps from image to model</h2><ol class="steps">{steps}</ol></div></section>
<section class="res2"><div class="w"><div class="say"><h2>The poster</h2><div><p>The poster sets out why neuron shape matters, the full method and a finished reconstruction. It also describes uploading reconstructions to NeuroMorpho.Org, where other researchers can study them.</p></div></div>
<figure class="shot"><a href="{POSTER}" aria-label="Open the full research poster as a PDF"><img loading="lazy" src="../media/poster.webp" width="2400" height="1800" alt="Research poster titled Computational Neuroscience: Tracing Neurons from the Fruit Fly Larva, by Fatgezim Bela, Sumit Nanda and Giorgio A. Ascoli"></a><figcaption>Select the poster to open the full-size PDF.</figcaption></figure>
<div class="trio"><div><h3>What it shows</h3><p>A working method, from raw images to a digital tree, with one finished Class 4 neuron.</p></div><div><h3>What it doesn’t show</h3><p>It doesn’t compare growth between neurons or test a treatment. Those were ideas for later.</p></div><div><h3>What I wanted to study next</h3><p>How fruit fly neurons grow, and whether sodium chlorate affects spinal cord axons in mice. The larger question was why damaged axons don’t grow back.</p></div></div></div></section>
<a class="next" href="../work/billed/index.html"><div class="w"><span>See the work</span><b>Billed</b><p>What hospitals near you charge, and a way to check your own bill.</p></div></a>''',
     '<a href="../index.html#research">Back to the portfolio</a>')

old = Path("home/research/george-mason-neuronal-reconstruction/index.html")
old.parent.mkdir(parents=True, exist_ok=True)
old.write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Tracing neurons at George Mason · Zim Bela</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><link rel="canonical" href="{BASE}research/"><meta http-equiv="refresh" content="0;url=../"></head><body><p><a href="../">See the research</a></p></body></html>\n')

R = json.loads(Path("app/content/engineering-resume.json").read_text())
CASE = {}
e = lambda s: escape(s, quote=False)
dates = lambda s: e(s).replace(" - ", " to ").replace("Present", "present")
li = lambda xs: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>"
jobs = "".join(f'<article class="row"><header><h3>{e(j["title"])}</h3><p>{e(j["organization"])}</p><p>{dates(j["dates"])}</p></header>{li(j["bullets"])}</article>' for j in R["experience"])
projects = "".join(
    f'<article class="row"><header><h3>{e(p["name"])}</h3><p>{e(p["meta"]).replace(" | ", ". ")}</p>'
    + (f'<a href="../work/{CASE[p["name"]]}/index.html">Read the case study</a>' if p["name"] in CASE else "")
    + f'</header>{li(p["bullets"])}</article>' for p in R["projects"])
skills = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in R["skills"])
edu = "".join(f'<li><b>{e(x["credential"])}, {e(x["institution"])}</b><span>{e(x["date"])}</span></li>' for x in R["education"])
creds = "".join(f"<li><b>{e(x.rstrip('.'))}</b></li>" for x in R["credentials"].split(". "))
r = R["research"]
page("resume", "Résumé · Zim Bela", "Résumé of Fatgezim “Zim” Bela, software and data engineer. Experience, engineering work, research and education.",
     "share.jpg", "case cvp", f'''<div class="open"><div class="w"><h1>{e(R["name"])}</h1><p class="line">{e(R["headline"]).replace(" | ", " · ")}</p>
<div class="bs"><a class="b solid" href="Fatgezim_Zim_Bela_Technology_Resume.pdf">Résumé (PDF)</a><a class="b" href="Fatgezim_Zim_Bela_Technology_Resume.docx">Résumé (Word)</a><button class="b" id="print" type="button">Print</button></div>
<p class="sum">{e(R["summary"])}</p>
<p class="reach"><a href="mailto:{R["email"]}">{R["email"]}</a><a href="https://www.linkedin.com/in/fatgezimzimbela/">LinkedIn</a><a href="https://github.com/Fatgezimb">GitHub</a></p></div></div>
<section><div class="w"><h2>Experience</h2>{jobs}</div></section>
<section><div class="w"><h2>Engineering work</h2>{projects}</div></section>
<section class="tint"><div class="w"><h2>Skills</h2><div class="trio">{skills}</div></div></section>
<section><div class="w"><h2>Research</h2><article class="row"><header><h3>{e(r["title"])}</h3><p>{e(r["institution"])}</p><a href="../research/index.html">See the research</a></header><div><p>{e(r["text"])}</p><p>Methods: {e(r["methods"])}.</p></div></article></div></section>
<section class="last"><div class="w cv"><div><h2>Education</h2><ul>{edu}</ul></div><div><h2>Credentials</h2><ul>{creds}</ul></div></div></section>''',
     '<a href="../index.html">Back to the portfolio</a>')
