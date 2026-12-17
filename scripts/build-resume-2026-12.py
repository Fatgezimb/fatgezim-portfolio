"""Build Zim Bela's downloadable résumé (DOCX) to match the live portfolio.

Content comes from the portfolio's own sources: app/content/engineering-resume.json
(roles, McVay, education, credentials) and the Billed and Swath case-study pages in
home/work/. Convert to PDF with LibreOffice:
  soffice --headless --convert-to pdf --outdir OUT OUT/Fatgezim_Zim_Bela_Resume.docx
"""
from pathlib import Path
import argparse
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

ap = argparse.ArgumentParser()
ap.add_argument("--output-dir", required=True)
OUT = Path(ap.parse_args().output_dir).resolve()
OUT.mkdir(parents=True, exist_ok=True)

SITE = "https://fatgezimb.github.io/fatgezim-portfolio/"
WINE = RGBColor(0x7A, 0x1F, 0x3D)
INK = RGBColor(0x17, 0x15, 0x1A)
SOFT = RGBColor(0x55, 0x50, 0x5A)

doc = Document()
s = doc.sections[0]
s.page_width, s.page_height = Inches(8.5), Inches(11)
s.top_margin = s.bottom_margin = Inches(0.55)
s.left_margin = s.right_margin = Inches(0.7)
normal = doc.styles["Normal"]
normal.font.name = "Arial"
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
normal.font.size = Pt(10.5)
normal.font.color.rgb = INK
normal.paragraph_format.space_after = Pt(2)
normal.paragraph_format.line_spacing = 1.12
RIGHT = Inches(7.1)

doc.core_properties.title = "Fatgezim Zim Bela Résumé"
doc.core_properties.author = "Fatgezim Bela"
doc.core_properties.last_modified_by = "Fatgezim Bela"
doc.core_properties.keywords = "Software engineer, data engineer, BCBA, NeuroPath"


def p(text="", size=None, bold=False, color=None, after=None, before=None):
    para = doc.add_paragraph()
    if text:
        r = para.add_run(text)
        r.bold = bold
        if size:
            r.font.size = Pt(size)
        if color is not None:
            r.font.color.rgb = color
    if after is not None:
        para.paragraph_format.space_after = Pt(after)
    if before is not None:
        para.paragraph_format.space_before = Pt(before)
    return para


def link(para, label, url, size=9.5):
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), para.part.relate_to(url, RT.HYPERLINK, is_external=True))
    r = OxmlElement("w:r")
    pr = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), "17151A"); pr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); pr.append(u)
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(size * 2))); pr.append(sz)
    r.append(pr)
    t = OxmlElement("w:t"); t.text = label; r.append(t)
    h.append(r)
    para._p.append(h)


def rule(para):
    pPr = para._p.get_or_add_pPr()
    b = OxmlElement("w:pBdr")
    bot = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "2"), ("w:color", "7A1F3D")):
        bot.set(qn(k), v)
    b.append(bot)
    pPr.append(b)


def section(title):
    para = p(title.upper(), size=10, bold=True, color=WINE, before=10, after=4)
    para.paragraph_format.keep_with_next = True
    rule(para)


def item(title, org, dates):
    para = p(before=5, after=0)
    para.paragraph_format.keep_with_next = True
    para.paragraph_format.tab_stops.add_tab_stop(RIGHT, WD_TAB_ALIGNMENT.RIGHT)
    r = para.add_run(title); r.bold = True; r.font.size = Pt(11)
    r = para.add_run("\t" + dates); r.font.size = Pt(9.5); r.font.color.rgb = SOFT
    if org:
        q = p(org, size=10, color=SOFT, after=2)
        q.paragraph_format.keep_with_next = True


def bullet(text):
    para = doc.add_paragraph(style="List Bullet")
    para.paragraph_format.left_indent = Inches(0.18)
    para.paragraph_format.first_line_indent = Inches(-0.14)
    para.paragraph_format.space_after = Pt(2)
    r = para.add_run(text); r.font.size = Pt(10.5)


# Header: name, role, credential, contact
p("Fatgezim “Zim” Bela", size=24, bold=True, after=2)
p("Software and Data Engineer  ·  Founder and CTO, NeuroPath LLC", size=12, bold=True, after=2)
p("Board Certified Behavior Analyst (BCBA)  ·  Licensed in Virginia, New York and North Carolina",
  size=11, bold=True, color=WINE, after=4)
c = p(after=0)
for i, (label, url) in enumerate([
    ("fatgezimbela1@gmail.com", "mailto:fatgezimbela1@gmail.com"),
    ("Portfolio: fatgezimb.github.io/fatgezim-portfolio", SITE),
    ("GitHub", "https://github.com/Fatgezimb"),
    ("LinkedIn", "https://www.linkedin.com/in/fatgezimzimbela/"),
]):
    if i:
        r = c.add_run("   |   "); r.font.size = Pt(9.5); r.font.color.rgb = SOFT
    link(c, label, url)

section("Summary")
p("Software and data engineer, programming since 2013, starting with Python automation and analysis. "
  "As Founder and CTO of NeuroPath, I build data products on public health and weather records, and "
  "I practice as a Board Certified Behavior Analyst. Training in neuroscience research and medicine "
  "(MD candidate, expected 2028) shapes how I frame problems and check results.")

section("Experience")
item("Founder and Chief Technology Officer", "NeuroPath LLC, with co-founder Meili Bela", "2026 to present")
bullet("Lead product architecture and engineering for behavioral-health, learning and data products.")
bullet("Built Billed and Swath, two 3D data apps on public government records (below), with AI pair programming.")
bullet("Translate clinical and learning requirements into structured records, review workflows and operational software.")
item("Board Certified Behavior Analyst", "Clinical practice. Licensed in Virginia, New York and North Carolina", "2025 to present")
bullet("Functional behavior assessment, behavior intervention planning and skill-acquisition programming.")
bullet("Caregiver collaboration and RBT supervision.")
item("Founder and Chief Technology Officer", "Create 13 Group", "2018 to present")
bullet("Co-founded a technology and business development company; lead requirements, architecture, technology selection and hands-on implementation.")
bullet("Developed a consumer-brand commerce platform in 2026 with responsive storefronts, persistent carts and server-priced Stripe checkout using TypeScript, React and Next.js.")
item("Data Engineer", "The McVay Company, Inc.", "October 2022 to January 2023")
bullet("Independently designed and implemented a custom adaptation of Dijkstra’s shortest-path algorithm for large-scale health-related data analysis on a Department of Defense project.")
bullet("Built synthetic development and test datasets and validated the method without access to the restricted operational data.")
bullet("Colleagues reported that it processed millions of data points in seconds and narrowed results to about 12 records for manual review.")

section("Selected work")
item("Billed: hospital prices on a 3D map", "JavaScript, CesiumJS, Python  ·  2024 Medicare data from CMS", "Working app")
bullet("Maps 144,317 average hospital bills and payments across 2,906 hospitals and 329 types of care.")
bullet("Checks a patient’s own bill against nearby hospitals on their device and drafts a letter asking for an itemized bill, financial assistance and a lower amount.")
bullet("21 of 21 sampled types of care matched the original government file exactly.")
item("Swath: who was in a storm’s path", "JavaScript, CesiumJS, Python  ·  National Weather Service and 2020 census data", "Working app")
bullet("Replays any US storm day since 2008 on a 3D globe with the real radar, warnings and ground reports.")
bullet("Counts the people inside every warning by checking 84,781 census neighborhoods in the browser, then exports the affected areas, worst first.")
bullet("11 of 11 sampled warnings gave the same population when counted a second way.")
q = p(size=9.5, after=0)
r = q.add_run("Both apps: "); r.font.size = Pt(9.5); r.font.color.rgb = SOFT
link(q, "fatgezimb.github.io/fatgezim-portfolio", SITE)

section("Research")
item("Computational neuroscience, George Mason University", "Centers for Neural Informatics, Structures & Plasticity", "Poster co-author")
bullet("With Sumit Nanda and Giorgio A. Ascoli: stitched overlapping fluorescent images and traced a Class 4 neuron from a fruit fly larva into a digital reconstruction, using Fiji/ImageJ, Vaa3D and NeuTube.")

section("Skills")
for label, text in [
    ("Data science and algorithms", "Python, SQL, scikit-learn, graph algorithms, forecasting, data validation"),
    ("Application engineering", "JavaScript, TypeScript, React, Next.js, CesiumJS, APIs, access control"),
    ("Systems and delivery", "Architecture, integration, Git, testing, AI pair programming"),
]:
    para = p(after=2)
    r = para.add_run(label + ": "); r.bold = True
    para.add_run(text)

section("Education and credentials")
for cred, inst, date in [
    ("Doctor of Medicine candidate", "Ross University School of Medicine", "Expected 2028"),
    ("M.Ed. in Special Education", "George Mason University", "2020"),
    ("Graduate Certificate in Applied Behavior Analysis", "George Mason University", "2020"),
    ("B.S. in Neuroscience", "George Mason University", "2017"),
    ("Board Certified Behavior Analyst (BCBA)", "licensed in Virginia, New York and North Carolina", "Since 2025"),
]:
    para = p(after=2)
    para.paragraph_format.tab_stops.add_tab_stop(RIGHT, WD_TAB_ALIGNMENT.RIGHT)
    r = para.add_run(cred); r.bold = True
    para.add_run(", " + inst)
    r = para.add_run("\t" + date); r.font.size = Pt(9.5); r.font.color.rgb = SOFT

path = OUT / "Fatgezim_Zim_Bela_Resume.docx"
doc.save(path)
print(path)
