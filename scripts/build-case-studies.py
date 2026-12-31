"""Writes the case study pages under home/work/. Run from the repository root."""
from pathlib import Path

BASE = "https://fatgezimb.github.io/fatgezim-portfolio/"
APP = BASE + "showcase/"
home = Path("home/index.html").read_text()
head_tail = home[home.index('<link rel="icon"'):home.index("</head>")]
icon = head_tail[: head_tail.index("\n")]


def cast(k, alt, cap):
    return f'''<figure class="cast"><video class="big-v" muted loop playsinline preload="none" poster="../../media/{k}.webp" src="../../media/{k}.mp4" width="1920" height="1230" aria-label="{alt}"></video><video class="small-v" muted loop playsinline preload="none" poster="../../media/{k}-m.webp" src="../../media/{k}-m.mp4" width="780" height="1560" aria-label="{alt}"></video><figcaption><span>{cap}</span></figcaption></figure>'''


def beat(title, text, img, alt, cap, phone_cap=None):
    paras = "".join(f"<p>{t}</p>" for t in text)
    if phone_cap:
        cap = f'<span class="lg">{cap}</span><span class="sm">{phone_cap}</span>'
    return f'''<section class="beat"><div class="w"><div class="say"><h2>{title}</h2><div>{paras}</div></div>
<figure class="shot"><picture><source media="(max-width:700px)" srcset="../../media/{img}-m.webp" width="780" height="1320"><img loading="lazy" src="../../media/{img}.webp" width="1920" height="1230" alt="{alt}"></picture><figcaption>{cap}</figcaption></figure></div></section>
'''


PAGES = [
    dict(
        slug="billed", name="Billed", line="See what hospitals near you charge, then check your own bill.",
        facts=[("My part", "Product idea and direction, with AI pair programming"), ("Built with", "JavaScript, CesiumJS and Python"), ("Status", "Working app on 2024 Medicare data")],
        links=[("Open Billed", "../../showcase/billed/index.html")],
        cast=("billed", "Moving across a 3D map of hospital prices, then flying to two Tucson hospitals three miles apart", "Billed in use, from the whole country down to one city."),
        beats=[
            ("Every tower is a hospital.", ["The taller and redder the tower, the higher the average bill. The short white line at its base is what was paid.", "You can switch between 329 types of hospital care, and the whole map rebuilds itself for each one."], "billed-map", "3D map of average hip and knee replacement bills across the United States", "Average bills for a hip or knee replacement in 2024."),
            ("Three miles apart, $264,629 apart.", ["In Tucson, St Joseph’s Hospital billed an average of $308,825 for a hip or knee replacement. Tucson Medical Center billed $44,196.", "What was paid was close to the same: $14,912 and $15,235. The bill and the payment have very little to do with each other."], "billed-gap", "St Joseph’s Hospital in Tucson compared with Tucson Medical Center", "The average bill at each hospital, with the average payment below."),
            ("Then it helps you do something about it.", ["Type in the total on your bill. Billed compares it with hospitals nearby and writes a letter asking for an itemized bill, financial assistance and a lower amount.", "The check runs on your own device. Nothing you type is sent anywhere."], "billed-letter", "The bill checker showing a comparison and a letter to the hospital", "The comparison, with a letter ready to edit and send."),
            ("It isn’t just one surgery.", ["Choose any of the 329 types of care and the headline rewrites itself. For sepsis with major complications, the most common hospital stay in the file, the highest average bill is 59 times the lowest.", "Medicare names care with billing codes like “Septicemia or severe sepsis without MV &gt;96 hours with MCC.” Billed gives 53 of them a name a patient would use, and spells out the abbreviations in the rest."], "billed-sepsis", "Billed showing sepsis with major complications, where the highest average bill is 59 times the lowest", "Sepsis with major complications: $10,088 at one hospital, $591,962 at another.", "Sepsis: the highest average bill is 59 times the lowest."),
        ],
        extra='''<section class="res2"><div class="w"><h2>The pattern across the whole file</h2><div class="trio"><div class="fig"><b>4.5 times</b><p>For the typical hospital and type of care, the average bill was 4.5 times the average payment.</p></div><div class="fig"><b>81%</b><p>of average bills were more than 3 times the average payment. 40% were more than 5 times.</p></div><div class="fig"><b>$454 billion</b><p>billed for the 4.93 million Medicare hospital stays on the map. Hospitals were paid $90 billion.</p></div></div><p class="note" style="margin-top:34px">Worked out from the same 144,317 averages the map uses. Each total multiplies an average by its number of stays.</p></div></section>
<section class="beat"><div class="w"><div class="say"><h2>How it’s built</h2><div><p>One Python script turns the government file into something a phone can load. The app is plain JavaScript on a 3D globe.</p></div></div>
<ol class="steps">
<li><h3>Pull the whole file</h3><p>The script downloads every row of the 2024 Medicare inpatient file from the CMS data service, 5,000 rows at a time.</p></li>
<li><h3>Put each hospital on the map</h3><p>Hospitals are listed by ZIP code, so each one goes at the center of its ZIP code from the Census Bureau. PO box ZIP codes have no area, so they use the middle of their region.</p></li>
<li><h3>Keep what can be compared</h3><p>Types of care billed at fewer than 25 hospitals are left out. That leaves 329 types of care at 2,906 hospitals.</p></li>
<li><h3>Make it small</h3><p>All 144,317 prices are packed into one 1.7 MB file that loads once. Every comparison after that runs in the browser.</p></li>
<li><h3>Find the gaps</h3><p>For each type of care, the app pairs every two hospitals within 30 miles of each other and ranks the pairs by how far apart their bills are.</p></li>
<li><h3>Write the letter</h3><p>The bill check and the letter are built on the device from the numbers you enter, so nothing about your bill leaves it.</p></li>
</ol></div></section>
''',
        result='''<section class="res2"><div class="w"><h2>Checked against the government file</h2><div class="trio"><div class="fig"><b>21 of 21</b><p>sampled types of care matched the original records exactly.</p></div><div><h3>Where the data comes from</h3><p>The Centers for Medicare &amp; Medicaid Services publishes the average bill and payment at each hospital. Billed covers 2,906 hospitals.</p></div><div><h3>What it doesn’t claim</h3><p>These are averages for Medicare patients, not quotes. Patients differ, insurance contracts differ, and a hospital can say no. It isn’t legal or medical advice.</p></div></div><p class="note" style="margin-top:34px">The globe approach is adapted from God’s Eye View by Bilawal Sidhu, used under the MIT License. Billed is independent and not affiliated with that project.</p></div></section>''',
    ),
    dict(
        slug="swath", name="Swath", line="See where a storm hit, and how many people were in its path.",
        facts=[("My part", "Product idea and direction, with AI pair programming"), ("Built with", "JavaScript, CesiumJS and Python"), ("Status", "Working app on live and archived public data")],
        links=[("Open Swath", "../../showcase/swath/index.html")],
        cast=("swath", "Playing a storm day in Swath, from the first warnings to the evening peak, then flying to a hailstorm over Ohio", "Swath in use, replaying May 16, 2025."),
        beats=[
            ("The records are public, but scattered.", ["When hail hits a city, a roofer needs to know which neighborhoods to visit, and an insurer needs to know how many claims to expect.", "The warnings, the radar, the spotter reports and the population counts all come from different places, in different formats."], "swath-peak", "Swath showing 9.63 million people inside 43 active warnings at 5:10 PM Central on May 16, 2025", "5:10 PM Central on May 16, 2025, the busiest moment of the day."),
            ("Each warning knows who lives inside it.", ["Swath checks 84,781 census neighborhoods against the outline of every warning and adds up the people. It does this in the browser for hundreds of warnings at once.", "Choosing one shows the hail size, the ground reports and the towns it covered. One button downloads those neighborhoods, worst first."], "swath-area", "Details of a severe storm warning in Montgomery County, Ohio, with 1,277,016 people in the path and 2.5-inch hail", "1.28 million people, 2.5-inch hail and 20 ground reports in one warning."),
            ("It goes back to what people saw.", ["A warning is a forecast. Ground reports are what spotters, police and the public found afterward, so Swath ranks areas using both.", "Every report keeps its time, its source and the original note."], "swath-report", "A ground report of 4.5-inch hail near La Center, Kentucky", "4.5-inch hail near La Center, Kentucky, in the reporter’s own words."),
            ("Any storm day since 2008.", ["Pick a date, or one of the big outbreaks, and Swath rebuilds the day: the radar, every warning and every report, hour by hour.", "On April 27, 2011, 29 tornado warnings were active at once at 7:40 PM Central, with 5.49 million people inside the warnings."], "swath-2011", "Swath replaying April 27, 2011, with 5.49 million people inside 47 active warnings, 29 of them for tornadoes", "April 27, 2011, at 7:40 PM Central.", "April 27, 2011, at 7:40 PM Central."),
        ],
        extra='''<section class="res2"><div class="w"><h2>What the download looks like</h2><p class="lead" style="max-width:40em">The first rows of the real file for May 16, 2025, exactly as Swath saves it. Each row is one census tract. Tracts where a tornado was reported come first, then those with the largest hail. The file also gives each tract’s latitude and longitude.</p>
<div class="tbl" role="region" aria-label="First rows of the download" tabindex="0"><table><thead><tr><th scope="col">County</th><th scope="col">People</th><th scope="col">Warnings</th><th scope="col">Tornado reported</th><th scope="col">Largest hail</th><th scope="col">First warning (UTC)</th></tr></thead><tbody>
<tr><td>Ballard County, KY</td><td>3,975</td><td>3</td><td>yes</td><td>4.5 in</td><td>21:27</td></tr><tr><td>Ballard County, KY</td><td>2,333</td><td>3</td><td>yes</td><td>4.5 in</td><td>21:27</td></tr><tr><td>Ballard County, KY</td><td>1,420</td><td>3</td><td>yes</td><td>4.5 in</td><td>21:27</td></tr><tr><td>Alexander County, IL</td><td>1,030</td><td>3</td><td>yes</td><td>4.5 in</td><td>20:57</td></tr><tr><td>Alexander County, IL</td><td>899</td><td>3</td><td>yes</td><td>4.5 in</td><td>20:57</td></tr><tr><td>Owen County, IN</td><td>4,921</td><td>6</td><td>yes</td><td>4 in</td><td>22:02</td></tr>
</tbody></table></div><p class="note sm" style="margin-top:10px">Swipe the table sideways to see every column.</p>
<div class="trio" style="margin-top:44px"><div class="fig"><b>14,389</b><p>census tracts were inside at least one warning that day.</p></div><div class="fig"><b>780</b><p>counties had at least one of those tracts.</p></div><div class="fig"><b>55.9 million</b><p>people lived in them, counted once each, however many warnings they were under.</p></div></div></div></section>
<section class="beat"><div class="w"><div class="say"><h2>How it’s built</h2><div><p>One Python script packs the census. The app pulls the weather records for the day you pick and does the counting in the browser.</p></div></div>
<ol class="steps">
<li><h3>Pack the census</h3><p>Every one of the 84,781 census tracts, with its center of population and its 2020 headcount, goes into one 1 MB file. Together they hold 334.7 million people.</p></li>
<li><h3>Fetch the day</h3><p>For the date you pick, the app asks Iowa State University’s archive of National Weather Service records for every warning outline and every ground report.</p></li>
<li><h3>Count the people</h3><p>A tract is in a warning when its center of population falls inside the warning’s outline. The app adds up the people for every warning on the map.</p></li>
<li><h3>Match the reports</h3><p>A ground report belongs to a warning when it falls inside the outline, from 10 minutes before the warning began to 20 minutes after it ended.</p></li>
<li><h3>Show the radar</h3><p>Radar comes as map tiles for the same moment. For days before 2011 the app switches to the older radar product on its own.</p></li>
<li><h3>Hand it off</h3><p>The download is a plain spreadsheet file, so a crew or an adjuster can open it in anything.</p></li>
</ol></div></section>
''',
        result='''<section class="res2"><div class="w"><h2>Checked against a second method</h2><div class="trio"><div class="fig"><b>11 of 11</b><p>sampled warnings gave the same population when counted a different way.</p></div><div><h3>Where the data comes from</h3><p>Warnings, reports and radar are National Weather Service records served by Iowa State University. Population is from the 2020 census, and the night map is from NASA.</p></div><div><h3>What it doesn’t claim</h3><p>It counts everyone inside a warning, not confirmed damage. It finds neighborhoods, not addresses, and it should never be used for safety decisions.</p></div></div><p class="note" style="margin-top:34px">The globe approach is adapted from God’s Eye View by Bilawal Sidhu, used under the MIT License. Swath is independent and not affiliated with that project.</p></div></section>''',
    ),
    dict(
        slug="relay", name="Relay", line="When a design changes, Relay shows which approvals still count.",
        facts=[("My part", "Product idea, approval rules, build and tests, with AI pair programming"), ("Built with", "React and JavaScript"), ("Status", "Working prototype with fictional records")],
        links=[("Open Relay", APP + "commissioning-readiness/"), ("Source (zip)", APP + "commissioning-readiness/project.zip")],
        cast=("relay", "A failed factory test is corrected in Relay, then a new design revision marks the earlier approvals as outdated", "Relay in use."),
        beats=[
            ("An approval can go stale without anyone noticing.", ["Large power equipment is tested at the factory, tested again on site, then handed to the people who will run it. Each step depends on the one before.", "If the design changes after step three, the first three approvals describe equipment that no longer exists. A spreadsheet still shows them in green."], "relay-outdated", "Relay showing all three earlier approvals marked outdated after revision 3", "Revision 3 has just been released. Three approvals that were green are now marked outdated."),
            ("Relay won’t let you skip ahead.", ["The Level 5 site test can’t be approved until Level 4 passes. The form says what’s missing and the save button stays off.", "There is no “ready” switch anywhere in the app. Relay works it out from the records each time, and the screens and the exported file use the same rules."], "relay-blocked", "Relay blocking a Level 5 review because Level 4 has not passed", "Level 5 is blocked, and the reason is written in the form."),
            ("Every decision keeps its history.", ["A new review never replaces an old one. The failed test, the fix and the design change all stay in order, each with its own record number.", "That gives the team taking over a clear answer to “why was this approved?”"], "relay-history", "Relay review history listing five events for module PM-101", "Five events for one module, newest first."),
        ],
        result='''<section class="res2"><div class="w"><h2>Ten tests hold the rules in place</h2><div class="trio"><div class="fig"><b>10 of 10</b><p>tests pass, last run on December 17, 2026.</p></div><div><h3>What they check</h3><p>Blocked approvals, corrected tests, complete approval chains and design changes. They also cover changed test records, exports, missing fields, reassigned owners and damaged saved data.</p></div><div><h3>What’s left to do</h3><p>Real use would need sign-in, a shared server and rules agreed with commissioning teams. Relay is independent, based on M.C. Dean’s public description of its process, and not affiliated with the company.</p></div></div></div></section>''',
    ),
    dict(
        slug="grid-forecast", name="Grid Forecast Lab", line="Tomorrow’s electricity demand, predicted with only what was known the night before.",
        facts=[("My part", "Data pipeline, model, testing and app, with AI pair programming"), ("Built with", "Python, pandas, scikit-learn and React"), ("Status", "Complete study of 2017 demand, replayed in an app")],
        links=[("Open the forecasts", APP + "grid-forecast/"), ("Read the analysis", APP + "grid-forecast/analysis.html"), ("Source (zip)", APP + "grid-forecast/project.zip")],
        cast=("grid", "Choosing a day in Grid Forecast Lab, reading the hourly forecast, then comparing the model with two simple baselines", "Grid Forecast Lab in use."),
        beats=[
            ("The easiest way to fool yourself is to peek.", ["A forecast can look brilliant in testing because a little of tomorrow’s data slipped into today’s inputs. So the clock came first. Everything the model sees ends at 11 pm the night before.", "One test changes every future reading and confirms that the earlier inputs stay exactly the same."], "grid-method", "Method page showing which years were used for training, validation, calibration and final testing", "Each group of years has one job. 2017 was kept back for the final test."),
            ("It had to beat the obvious answer.", ["Yesterday’s demand is already a good guess for today’s. A model that can’t beat it isn’t worth running.", "This one does, on the same 8,732 hours. It also stays ahead of last week’s numbers in every month of the year."], "grid-eval", "Model evaluation page comparing the model with yesterday and last week", "The model next to the two simple methods, then month by month."),
            ("Here is a day it got wrong.", ["On March 15, 2017, demand ran far above the forecast all day. Only 25% of the hours fell inside the predicted range.", "The app lets you open days like this one. You learn more about a model from its worst days than from its average."], "grid-miss", "Forecast for March 15, 2017, with actual demand well above the predicted range", "March 15, 2017. The dark line is what happened, and the dashed line is the forecast."),
        ],
        result='''<section class="res2"><div class="w"><h2>14.4% less error than repeating yesterday</h2><div class="bars" role="img" aria-label="Average error: model 1,854 megawatts, repeating yesterday 2,166, repeating last week 3,449"><p>Average error across 2017, in megawatts. Shorter is better.</p><div><span>This model</span><i class="on" style="width:53.8%"></i><b>1,854</b></div><div><span>Repeat yesterday</span><i style="width:62.8%"></i><b>2,166</b></div><div><span>Repeat last week</span><i style="width:100%"></i><b>3,449</b></div></div><div class="trio"><div><h3>How sure it is</h3><p>Its range was set to catch 90% of hours and caught 89.2%. The range is wide, about 3,900 megawatts either way.</p></div><div><h3>What’s left to do</h3><p>It replays saved forecasts and isn’t connected to today’s grid. A live version would need current data, weather forecasts and regular rechecks.</p></div><div><h3>Credit</h3><p>Demand data from PJM, published by Rob Mulla (CC0). The project began as a fork of his Kaggle tutorial, and I rebuilt it from there.</p></div></div></div></section>''',
    ),
    dict(
        slug="caregiver-academy", name="Caregiver Academy", line="Practical behavior support for parents, in words they can use that evening.",
        facts=[("My part", "Co-founder, product builder and behavior analyst, with Meili Bela"), ("Built with", "React, TypeScript, Tailwind, Clerk and Stripe"), ("Status", "Live at beladatalab.com")],
        links=[("Visit Caregiver Academy", "https://beladatalab.com/")],
        cast=("academy", "Scrolling through the Caregiver Academy website, from the welcome page to the list of modules", "The public site, start to finish."),
        beats=[
            ("It starts with the moment that’s going wrong.", ["A parent looking for help at 8 pm doesn’t want a textbook. The flagship module covers what to do before a meltdown, during it and after it.", "Lessons come with example scripts, situations to practice and sheets to print."], "acad-get", "Caregiver Academy page showing what is included and the flagship module", "What’s included, with the flagship module beside it."),
            ("Ten modules, in the order families need them.", ["The first group is about staying calm and preventing a crisis. The next makes daily routines easier. The last is about repair, caregiver burnout and knowing when to get more help.", "The full list is public, so a family can see what’s inside before they pay."], "acad-modules", "Caregiver Academy module list in three groups", "The three groups, as they appear on the site."),
        ],
        result='''<section class="res2"><div class="w"><h2>Built for a phone in one hand</h2><div class="phones"><img loading="lazy" src="../../media/acad-m1.webp" width="780" height="1560" alt="Caregiver Academy welcome page on a phone"><img loading="lazy" src="../../media/acad-m2.webp" width="780" height="1560" alt="What you get, on a phone"><img loading="lazy" src="../../media/acad-m3.webp" width="780" height="1560" alt="Module list on a phone"></div><div class="trio"><div><h3>Privacy</h3><p>The site asks families not to enter a child’s name, diagnosis or medical history.</p></div><div><h3>Clear limits</h3><p>It is education, not therapy or crisis care, and the site says so on its first screen.</p></div><div><h3>Accounts and payment</h3><p>Lessons open after sign-in, and the server checks each family’s access. Payment runs through Stripe.</p></div></div></div></section>''',
    ),
    dict(
        slug="neurostack", name="NeuroStack Explorer", line="Pick a brain cell. See when it fired, and how we know.",
        facts=[("My part", "Creator and developer, with AI-assisted development"), ("Built with", "Python, TypeScript, NeMoS, PyTorch, Stan and scikit-learn"), ("Status", "Live, with public source code")],
        links=[("Open the viewer", "https://fatgezimb.github.io/neurostack-explorer/lab/"), ("Source on GitHub", "https://github.com/Fatgezimb/neurostack-explorer")],
        cast=("neuro", "Choosing different neurons in NeuroStack Explorer, then scrolling through the linked charts", "NeuroStack Explorer in use."),
        beats=[
            ("One neuron, several ways to look at it.", ["Choose a neuron and the linked charts follow: when it fired, how its firing changed with the animal’s speed, and how long it paused between spikes.", "You can set the time window, compare a second neuron and read any chart as a plain table or description."], "neuro-charts", "Six linked charts for neuron t3c4", "Neuron t3c4 across six charts.", "Speed and firing for neuron t3c4."),
            ("Four models, one fair question.", ["Each model gets the same job: predict how many times one neuron fires in the next tenth of a second. They all learn from the same stretch of the recording and are tested on a later one.", "The app shows the scores next to a warning. One neuron from one recording can’t tell you which model is best."], "neuro-models", "Table comparing four models on the same task", "The scores, with the reading notes beside them.", "What one neuron did, next to what a model predicted."),
        ],
        result='''<section class="res2"><div class="w"><h2>Every number leads back to its source</h2><div class="trio"><div class="fig"><b>9,087</b><p>spikes from eight neurons in one 600-second recording of a rat.</p></div><div class="fig"><b>4 models</b><p>run ahead of time in Python, with the code, settings and checks published.</p></div><div><h3>What it doesn’t claim</h3><p>It’s a way to explore public data. It isn’t a published study or a medical tool. The recording comes from the DANDI Archive, dataset 000582 (CC BY 4.0).</p></div></div></div></section>''',
    ),
]

# Billed and Swath lead; the four earlier projects follow under More work.
SHOWN = ["billed", "swath", "relay", "grid-forecast", "caregiver-academy", "neurostack"]
for p in PAGES:
    if p["slug"] not in SHOWN:
        f = Path(f"home/work/{p['slug']}/index.html"); f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Selected work · Zim Bela</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><link rel="canonical" href="{BASE}"><meta http-equiv="refresh" content="0;url=../../#work"></head><body><p><a href="../../#work">See the selected work</a></p></body></html>\n')
PAGES = [p for s in SHOWN for p in PAGES if p["slug"] == s]
for n, p in enumerate(PAGES):
    nxt = PAGES[(n + 1) % len(PAGES)]
    url = f"{BASE}work/{p['slug']}/"
    title = f"{p['name']} · Zim Bela"
    facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["facts"])
    links = "".join(f'<a class="b{" solid" if i == 0 else ""}" href="{u}">{t}</a>' for i, (t, u) in enumerate(p["links"]))
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{p['line']}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{title}"><meta property="og:description" content="{p['line']}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}media/{p['cast'][0]}-share.jpg"><meta name="twitter:card" content="summary_large_image">
{icon}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="../../site.css">
<script>try{{var t=localStorage.getItem('zim-theme');if(t==='dark'||t==='light')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body class="case">
<a class="skip" href="#top">Skip to the page</a>
<header><div class="w bar">
<a class="name" href="../../index.html">Zim Bela</a>
<nav id="nav" aria-label="Main"><a href="../../index.html#work">Work</a><a href="../../index.html#research">Research</a><a href="../../index.html#about">About</a><a href="../../index.html#contact">Contact</a></nav>
<button class="ic" id="theme" type="button">Dark</button>
<button class="ic" id="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
</div></header>
<main id="top">
<div class="open"><div class="w"><h1>{p['name']}</h1><p class="line">{p['line']}</p><div class="bs">{links}</div>
{cast(*p['cast'])}
<dl>{facts}</dl></div></div>
{"".join(beat(*b) for b in p["beats"])}{p.get("extra", "")}{p["result"]}
<a class="next" href="../{nxt['slug']}/index.html"><div class="w"><span>Next project</span><b>{nxt['name']}</b><p>{nxt['line']}</p></div></a>
</main>
<footer><div class="w"><span>© 2026 Fatgezim Bela</span><a href="../../index.html#work">All work</a></div></footer>
<script src="../../site.js"></script>
</body>
</html>
'''
    out = Path(f"home/work/{p['slug']}/index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print(out)
