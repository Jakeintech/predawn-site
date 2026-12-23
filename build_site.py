"""Builds the Predawn marketing site (same structure as sunblush-site / udana-site)."""
import html, json, os, re, sys

OUT = sys.argv[1]
BASE = "https://jakeintech.github.io/predawn-site/"
APP_ID = "6834539845"
STORE = f"https://apps.apple.com/app/id{APP_ID}"
EMAIL = "info@jakeawilliams.com"
UPDATED = "November 25, 2026"
TERMS_UPDATED = "December 22, 2026"

CSS = """:root{--bg:#0B0B12;--bg2:#15151F;--bg3:#1E1E2A;--label:#F5F5F7;--label2:#AEAEBA;--label3:#7C7C8A;--accent:#FFFFFF;--onaccent:#000000;--sep:rgba(255,255,255,.10);--golden:#FFB340;--blue:#7D7AFF;color-scheme:dark}
@media (prefers-color-scheme:light){:root{--bg:#F7F7F9;--bg2:#FFFFFF;--bg3:#EFEFF4;--label:#0B0B12;--label2:#4A4A55;--label3:#6E6E78;--accent:#000000;--onaccent:#FFFFFF;--sep:rgba(0,0,0,.10);color-scheme:light}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--label);font:17px/1.55 -apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue",Arial,sans-serif}
a{color:var(--accent)}a:focus-visible,button:focus-visible{outline:3px solid var(--accent);outline-offset:3px;border-radius:6px}
.skip{position:absolute;left:-999px;top:8px;background:var(--accent);color:var(--onaccent);padding:8px 14px;border-radius:999px;z-index:9}.skip:focus{left:16px}
.wrap{max-width:1080px;margin-left:auto;margin-right:auto;padding-left:20px;padding-right:20px}
.site-head{display:flex;align-items:center;justify-content:space-between;padding-top:18px;padding-bottom:18px}
.brand{display:flex;align-items:center;gap:10px;font:800 20px/1 -apple-system,BlinkMacSystemFont,sans-serif;color:var(--label);text-decoration:none}
.brand img{border-radius:8px}
.site-nav{display:flex;gap:20px;align-items:center}.site-nav a{color:var(--label2);text-decoration:none;font-weight:500}.site-nav a:hover{color:var(--label)}.site-nav a.btn{color:var(--onaccent);min-height:44px;padding:0 18px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 24px;border-radius:999px;background:var(--accent);color:var(--onaccent);font-weight:600;text-decoration:none}
.btn.ghost{background:var(--bg3);color:var(--label)}
.sky{background:#0B0B12 url(sky.webp) center/cover no-repeat;color:#fff;position:relative}.sky::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(4,6,15,.72),rgba(4,6,15,.15) 70%);pointer-events:none}
.sky>*{position:relative;z-index:1}.sky .lede,.sky .eyebrow,.sky .note{color:rgba(255,255,255,.82)}.sky .btn{background:#fff;color:#000}
.hero{padding-top:72px;padding-bottom:72px;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}
.eyebrow{font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--label2)}
h1{font:800 clamp(44px,7vw,84px)/.98 -apple-system,BlinkMacSystemFont,"SF Pro Display",sans-serif;letter-spacing:-.035em;margin:12px 0 18px}
h2{font:800 clamp(30px,4vw,46px)/1.05 -apple-system,BlinkMacSystemFont,"SF Pro Display",sans-serif;letter-spacing:-.025em;margin:0 0 12px}
h3{font-size:20px;margin:0 0 6px}
.lede{font-size:20px;color:var(--label2);max-width:34ch;margin:0 0 28px}
.cta{display:flex;gap:12px;flex-wrap:wrap;align-items:center}.note{color:var(--label3);font-size:15px}
.phone{width:100%;max-width:340px;justify-self:center;border-radius:44px;box-shadow:0 0 0 1px rgba(255,255,255,.14),0 30px 80px rgba(0,0,0,.55)}
section{padding-top:56px;padding-bottom:56px}.section-head{max-width:620px;margin-bottom:28px}.section-head p{color:var(--label2);margin:0}
.features{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.card{background:var(--bg2);border-radius:26px;padding:22px;box-shadow:inset 0 0 0 1px var(--sep)}
.card p{color:var(--label2);margin:0}
.shots{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;align-items:start}
.shot figure{margin:0}.shot img{width:100%;height:auto;border-radius:30px;box-shadow:0 0 0 1px var(--sep)}
.shot figcaption{margin-top:12px}.shot figcaption b{display:block}.shot figcaption span{color:var(--label2);font-size:15px}
.tools{columns:2;gap:28px;padding:0;margin:0;list-style:none}.tools li{break-inside:avoid;padding:8px 0;border-bottom:1px solid var(--sep)}
.pricing{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.price{font:800 34px/1.1 -apple-system,BlinkMacSystemFont,sans-serif;margin:8px 0}
.price small{font-size:16px;color:var(--label2);font-weight:500}
.card ul{margin:12px 0 0;padding-left:20px;color:var(--label2)}
.card.hi{background:var(--label);color:var(--bg)}.card.hi p,.card.hi ul,.card.hi .price small{color:var(--bg);opacity:.8}
.privacy{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.legal{max-width:760px;padding:40px 20px 72px}.legal h1{font-size:44px}.legal h2{font-size:24px;margin-top:36px}
.legal p,.legal li{color:var(--label2)}.legal strong{color:var(--label)}
.updated{color:var(--label3)}
table{width:100%;border-collapse:collapse;font-size:15px;margin:16px 0}th,td{text-align:left;vertical-align:top;padding:10px 8px;border-bottom:1px solid var(--sep)}th{color:var(--label);font-size:13px;text-transform:uppercase;letter-spacing:.05em}td{color:var(--label2)}
.faq dt{font-weight:600;margin-top:18px}.faq dd{margin:6px 0 0;color:var(--label2)}
.guide h2{font-size:28px;margin-top:40px}.guide .answer{font-size:20px;color:var(--label)}.guide li{margin-bottom:6px}.guide figure{margin:28px 0}.guide figure img{width:100%;max-width:300px;height:auto;border-radius:30px;box-shadow:0 0 0 1px var(--sep)}.guide figcaption{color:var(--label2);font-size:15px;margin-top:10px;max-width:46ch}
.scroll{overflow-x:auto}.guide table{min-width:420px}.guide-list{padding:0;margin:0;list-style:none;max-width:760px}.guide-list li{padding:14px 0;border-bottom:1px solid var(--sep)}.guide-list a{font-weight:600}.guide-list span{display:block;color:var(--label2)}
.site-foot{border-top:1px solid var(--sep);padding:28px 20px 48px;color:var(--label3);font-size:14px}
.site-foot nav{display:flex;gap:18px;flex-wrap:wrap;margin-bottom:10px}.site-foot a{color:var(--label2);text-decoration:none}
@media (max-width:560px){.site-nav a.btn{display:none}.site-nav{gap:16px}.lede{font-size:18px}}
@media (max-width:820px){.hero{grid-template-columns:1fr;padding-top:24px}.features,.shots,.pricing{grid-template-columns:1fr}.privacy{grid-template-columns:1fr 1fr}.tools{columns:1}.phone{max-width:280px}}
@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
"""

def page(title, desc, path, body, extra_head="", store=STORE, og_type="website"):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<meta name="theme-color" content="#04060F">
<link rel="canonical" href="{BASE}{path}">
<link rel="icon" type="image/png" href="assets/favicon.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Predawn">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}assets/og.png">
<link rel="stylesheet" href="assets/site.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="wrap site-head">
  <a class="brand" href="./" aria-label="Predawn home"><img src="assets/icon-192.png" alt="" width="30" height="30">Predawn</a>
  <nav class="site-nav" aria-label="Site">
    <a href="./#pricing">Pricing</a>
    <a href="support.html">Support</a>
    <a class="btn" href="{store}">Get the app</a>
  </nav>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot wrap">
  <nav aria-label="Footer"><a href="./">Home</a><a href="./#guides">Guides</a><a href="support.html">Support</a><a href="privacy-policy.html">Privacy Policy</a><a href="terms-of-service.html">Terms of Use</a><a href="mailto:{EMAIL}">Contact</a></nav>
  <p>&copy; 2026 Jake Williams. Apple, iPhone, iPad and App Store are trademarks of Apple Inc. Map data from Apple Maps; forecasts from Apple Weather; tide predictions from NOAA; building heights &copy; OpenStreetMap contributors (ODbL) and from Wikidata (CC0). Terrain: Copernicus DEM, &copy; DLR e.V. 2010&ndash;2014 and &copy; Airbus Defence and Space GmbH 2014&ndash;2018, provided under COPERNICUS by the European Union and ESA.</p>
</footer>
</body>
</html>
"""

LD = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"SoftwareApplication","name":"Predawn: Sun & Moon Planner","operatingSystem":"iOS 26 or later","applicationCategory":"PhotographyApplication","description":"Pick a landmark, choose the sun or the moon, and Predawn finds the dates it lines up, where to stand and the camera settings.","url":"{BASE}","downloadUrl":"{STORE}","offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}},"author":{{"@type":"Person","name":"Jake Williams"}}}}
</script>
"""

SHOTS = [
    ("detail", "Catch the moon there", "Each plan opens on its own sky: the minute, the moon where it will be, and the day around it."),
    ("matches", "Every date it lines up", "Full moon behind the lighthouse? Say so, and get every date in the year, best light first."),
    ("planner", "Stand exactly here", "Sun and moon lines on the map, your lens, your minute, to the foot."),
    ("tonight", "Know the sky first", "Go, Check or No for tonight, with the moon, true darkness and cloud by the hour."),
    ("saved", "Every shot, its own sky", "Your plans, each drawn in the light of its minute, with the forecast as it firms up."),
    ("rednight", "Keep your night vision", "Red night keeps your eyes adapted, and the maps stay readable."),
]
TOOLS = ["Long exposure (ND filters)", "Sharp stars (NPF and 500 rule)", "Star trails", "Time-lapse", "Exposure match",
         "Sun and moon exposure", "Hyperfocal distance", "Depth of field", "Focus stacking", "Field of view",
         "Panorama", "Subject size", "Lens match", "Shadow length", "Polar alignment"]

shots_html = "\n".join(f"""  <div class="shot"><figure><img src="assets/shot-{s}.webp" alt="Predawn {t.lower()} screen" width="440" height="956" loading="lazy"><figcaption><b>{t}</b><span>{d}</span></figcaption></figure></div>""" for s, t, d in SHOTS)
tools_html = "\n".join(f"    <li>{t}</li>" for t in TOOLS)

# Guides: one question per page. The questions at the end feed both the visible text and the FAQPage
# data, so the two can't drift. Sun figures: geometric altitude of the sun's centre, sunset at -0.833 degrees.
# Full and new moon times, and Denver rise and set times: US Naval Observatory, read December 23, 2026.
GUIDES_UPDATED = "December 23, 2026"
CPP = {
 "moon": "08ba3ebc-76c3-44b1-a42d-49bdd8d98672",
 "night": "5a3f5512-be5a-471d-b0bb-c14851f365a2",
 "sun": "a6207f2b-7eef-4c3c-9da2-bb2a97fdfa64",
}

def cpp_link(key, name):
    return f"{STORE}?ppid={CPP[key]}&amp;ct=site-{name}"

def table(head, rows):
    h = "".join(f'<th scope="col">{c}</th>' for c in head)
    b = "\n".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="scroll"><table>\n<thead><tr>{h}</tr></thead>\n<tbody>\n{b}\n</tbody>\n</table></div>'

def figure(shot, alt, caption):
    return f'<figure><img src="assets/shot-{shot}.webp" alt="{alt}" width="440" height="956" loading="lazy"><figcaption>{caption}</figcaption></figure>'

FULL_MOONS_2027 = [  # exact time in Eastern, then the Denver evening whose moonrise is closest to sunset
 ("Jan 22, 7:17 AM", "Jan 22", "5:08 PM", "5:38 PM"), ("Feb 20, 6:23 PM", "Feb 20", "5:42 PM", "5:44 PM"),
 ("Mar 22, 6:44 AM", "Mar 21", "7:13 PM", "6:47 PM"), ("Apr 20, 6:27 PM", "Apr 20", "7:43 PM", "7:58 PM"),
 ("May 20, 6:59 AM", "May 19", "8:11 PM", "7:59 PM"), ("Jun 18, 8:44 PM", "Jun 18", "8:31 PM", "8:46 PM"),
 ("Jul 18, 11:45 AM", "Jul 17", "8:26 PM", "8:09 PM"), ("Aug 17, 3:29 AM", "Aug 17", "7:54 PM", "8:02 PM"),
 ("Sep 15, 7:03 PM", "Sep 16", "7:07 PM", "7:13 PM"), ("Oct 15, 9:47 AM", "Oct 15", "6:21 PM", "6:06 PM"),
 ("Nov 13, 10:26 PM", "Nov 14", "4:45 PM", "4:55 PM"), ("Dec 13, 11:09 AM", "Dec 13", "4:36 PM", "4:35 PM"),
]

GUIDES = [
 {
  "file": "full-moon-behind-a-landmark.html", "cpp": "moon", "ct": "moon-landmark",
  "title": "How to photograph the full moon behind a landmark | Predawn",
  "desc": "How far back to stand, which evening to go and what lens to use for a full moon behind a building, with a worked example and 2027 dates.",
  "h1": "How do I photograph the full moon behind a landmark?",
  "home": "Distance, direction, lens size and the 2027 full moon evenings.",
  "answer": "To photograph the full moon behind a landmark, stand far back on the line where the moon's direction runs through it, on an evening when the moon rises close to sunset. Predawn: Sun &amp; Moon Planner, an app for iPhone and iPad, works out those dates and that spot for you.",
  "body": """<h2>How far back should I stand?</h2>
<p>The moon is about half a degree wide from anywhere on Earth. The landmark isn't fixed like that: it looks smaller the farther you walk away. So distance, and not zoom, decides how big the moon looks beside it.</p>
<p>Here's how a 100-foot lighthouse compares.</p>
""" + table(["Your distance", "Times its height", "Lighthouse looks", "Against the moon"], [
   ("1,000 ft", "10", "5.7° tall", "11 moons tall"),
   ("2,500 ft", "25", "2.3° tall", "About 4 moons"),
   ("5,000 ft", "50", "1.1° tall", "About 2 moons"),
   ("11,000 ft (2 miles)", "110", "0.5° tall", "Same height as the moon"),
  ]) + """
<p>The rule of thumb: <strong>110 times the landmark's height</strong> makes the two equal. For a moon that looks big but leaves the landmark in charge, try 25 to 50 times.</p>
<h2>Which direction, and how high?</h2>
<p>You need two angles for the same minute: azimuth, the compass direction, and elevation, the height above the horizon. The moon is behind the landmark when both match.</p>
<p>Take that lighthouse from 1 mile away on level ground. Its top sits about 1° above the horizon. For the moon to rest on top, the moon's center has to be about 1.3° up. At 40° north, with a flat horizon, that's roughly 10 minutes after moonrise.</p>
<p>The moon also slides sideways. At that latitude it moves right by about 0.15° a minute as it rises. From a mile away you'd step about 14 feet to the left each minute to keep it centered. A full moon width is about 48 feet.</p>
<h2>Which evening is best in 2027?</h2>
<p>Go when moonrise is close to sunset. The sky still has color and the land isn't black yet. That can be the evening before or after the exact full moon, and the disc looks full either way. This table shows Denver. Your own times will differ.</p>
""" + table(["Exact full moon (Eastern)", "Evening to try", "Sunset in Denver", "Moonrise in Denver"], FULL_MOONS_2027) + """
<p class="note">Times from the US Naval Observatory, which assumes a level horizon. A hill or ridge delays the moon.</p>
<h2>What lens do I need?</h2>
<p>Divide the focal length by 110 to get the size of the moon on the sensor. On full frame, 24 mm tall, 200 mm gives a moon that fills 8% of the height, 400 mm gives 15% and 600 mm gives 23%. Use a tripod and expose for the moon, because it blows out to white first.</p>
<h2>How Predawn does it</h2>
<ol>
<li>Pick the landmark. Predawn looks up its height in map data where there is one, or you can type it in.</li>
<li>Open Find dates and ask for the full moon, rising, within 45 minutes of sunset.</li>
<li>Read the list. Each date shows the minute, the light and how far to step left or right.</li>
<li>Check the line of sight. It tells you if a ridge is in the way, using terrain data with points about 30 meters apart.</li>
</ol>
""" + figure("matches", "Predawn's list of dates for a full moon rising behind Portland Head Light, Maine, each with the time, the light and how far to step", "Find dates for Portland Head Light in Maine: five dates, best light first."),
  "who": "It's for photographers who want the date and the spot for one planned picture. It's not for you if you use Android, or if you just want to know tonight's moon phase, which your Weather app shows. Predawn needs iOS 26 or later. Its terrain data doesn't know about every tree or new building, so scout the view in person.",
  "faq": [
   ("Why does the moon look so small in my photos?", "You're using a wide lens. At 24 mm the moon is only about 0.2 mm wide on the sensor. Move back from the landmark and use 200 mm or longer."),
   ("Is the moon bigger when it's near the horizon?", "No. It only looks that way to your eyes. Measured against the sky it's the same half a degree, so the size in your photo depends on your lens and the landmark's distance."),
   ("Can I shoot the full moon setting instead?", "Yes. A full moon sets around sunrise, so look west in the early morning near the full moon date and use the same distances."),
   ("Does this work for the sun too?", "Yes. The sun is also about half a degree wide. Never look at it through an optical viewfinder or a telephoto lens, even when it's low. Compose on the camera's screen."),
   ("Is Find dates free in Predawn?", "Yes. Find dates, the plan map and forecast alerts are free. There's no account."),
  ],
 },
 {
  "file": "milky-way-photography-dates-and-settings.html", "cpp": "night", "ct": "milky-way",
  "title": "When to photograph the Milky Way, and settings | Predawn",
  "desc": "Milky Way season for the US, 2027 new moon nights with hours of dark sky, and shutter speeds from the 500 and NPF rules, with their limits.",
  "h1": "When can I photograph the Milky Way, and with what settings?",
  "home": "The season, 2027 new moon nights, and the 500 and NPF rules.",
  "answer": "From most of the US, photograph the bright core of the Milky Way between March and September, on a clear night near new moon, with a wide lens wide open, ISO 3200 and a shutter of about 10 to 20 seconds. Predawn: Sun &amp; Moon Planner, an app for iPhone and iPad, scores tonight's sky and works out the sharp shutter for your camera.",
  "body": """<h2>Which nights are dark enough?</h2>
<p>You need the core up, the sun at least 18° below the horizon, and the moon down or very thin. These are the 2027 new moon nights in the season for 40° north, the latitude of Denver and Philadelphia. The hours count the time the core is at least 10° up in full darkness.</p>
""" + table(["New moon (Eastern)", "Core in a dark sky", "When to look"], [
   ("Mar 8", "About 1 hour", "Before dawn"), ("Apr 6", "About 2 hours", "Before dawn"),
   ("May 6", "About 3 hours", "After 1 AM"), ("Jun 4", "About 4½ hours", "11 PM to 3:30 AM"),
   ("Jul 3", "About 4 hours", "10:30 PM to 3 AM"), ("Aug 2", "About 3 hours", "10 PM to 1 AM"),
   ("Aug 31", "About 2 hours", "9 PM to 11 PM"), ("Sep 29", "Under 1 hour", "Right after dark"),
  ]) + """
<p>Clock times are daylight time near the middle of a time zone, so allow half an hour either way. A few nights on each side of new moon work too.</p>
<p>Farther south is better. To find how high the core gets, subtract your latitude from 61. That's 35° up at the southern tip of Texas, 21° in Denver and 16° in Minneapolis. Look south, and pick a place with no city in that direction.</p>
<h2>How long can the shutter stay open?</h2>
<p>The Earth turns, so stars smear into short lines if you wait too long. Two rules give you a limit in seconds.</p>
<ul>
<li><strong>500 rule:</strong> 500 ÷ (focal length × crop factor).</li>
<li><strong>NPF rule, short form:</strong> (35 × f-number + 30 × pixel size in microns) ÷ focal length.</li>
</ul>
""" + table(["Full-frame lens", "500 rule", "NPF, 24 megapixels", "NPF, 45 megapixels"], [
   ("14 mm at f/2.8", "36 s", "20 s", "16 s"), ("20 mm at f/1.8", "25 s", "12 s", "10 s"),
   ("24 mm at f/2.8", "21 s", "12 s", "10 s"), ("35 mm at f/1.8", "14 s", "7 s", "6 s"),
  ]) + """
<p>Worked example: 14 mm at f/2.8 on a 24-megapixel full-frame camera, with 6-micron pixels. 35 × 2.8 is 98, and 30 × 6 is 180. Add them and divide by 14, and you get about 20 seconds.</p>
<h2>Where do the rules stop working?</h2>
<p>The 500 rule ignores your pixels, so it runs long on a modern sensor. It's fine for a small print or a phone screen. NPF is stricter because it counts pixel size and aperture. The short form still ignores where you point: stars near the celestial equator move fastest across the frame, and stars near the North Star hardly move. Take one test frame, zoom to 100% in a corner, and shorten the shutter if you see lines.</p>
<h2>What should I set first?</h2>
<ol>
<li>Manual mode, raw files, tripod.</li>
<li>The widest aperture you have, f/2.8 or faster if you can.</li>
<li>ISO 3200. Go up if the frame is too dark, down if city glow washes it out.</li>
<li>The NPF shutter time.</li>
<li>Manual focus on a bright star, with the live view magnified until the star is as small as it gets.</li>
</ol>
<h2>How Predawn helps</h2>
<p>Tonight gives one answer, Go, Check or No, from the cloud forecast, the moon and how long it stays dark. Sharp stars shows both rules for your own camera and lens. Red night turns the screen red, maps included. All of that is free. Predawn Pro adds the Milky Way core on the map, plus star trails and time-lapse calculators.</p>
""" + figure("tonight", "Predawn's Tonight screen for Delicate Arch, Utah: Go for the night sky, 86 out of 100, dark and moonless from 6:39 PM", "Tonight at Delicate Arch: the answer, the reason and cloud by the hour."),
  "who": "It's for photographers planning a dark-sky night with a camera and tripod. It's not a star chart that names what you're looking at, and it isn't on Android. Predawn doesn't measure light pollution, so check a light pollution map before you drive. It needs iOS 26 or later.",
  "faq": [
   ("Can I photograph the Milky Way in winter?", "Part of it, yes. The bright core is too close to the sun in the sky from about November to January, so it isn't up in a dark sky. The fainter winter side near Orion is still there."),
   ("Should I use the 500 rule or the NPF rule?", "Use NPF if you'll print large or have a high-resolution camera. The 500 rule is easier to do in your head and is fine for small images. When they disagree, the shorter time is the safer one."),
   ("How much moonlight is too much?", "As a rule of thumb, wait until the moon is down or less than 15% lit. A brighter moon washes out the faint parts of the Milky Way even when the sky is clear."),
   ("What does Go, Check or No mean in Predawn?", "It's a score out of 100. Clear sky in full darkness counts most, then the moon, then how long it stays dark. 70 and up is Go, 40 to 69 is Check and under 40 is No."),
  ],
 },
 {
  "file": "golden-hour-and-blue-hour.html", "cpp": "sun", "ct": "golden-hour",
  "title": "When is golden hour, and how long does it last? | Predawn",
  "desc": "Golden hour and blue hour in minutes before and after sunset, by latitude and season, with the sun angles behind them and where the sun sets.",
  "h1": "When is golden hour, and how long does it last?",
  "home": "Minutes before and after sunset, by latitude and season.",
  "answer": "In most of the US, golden hour starts 30 to 50 minutes before sunset and ends 15 to 25 minutes after it, so it lasts about 45 to 70 minutes. Predawn: Sun &amp; Moon Planner, an app for iPhone and iPad, gives it to the minute for your place and date.",
  "body": """<h2>How do I work it out from the sunset time?</h2>
<p>Look up tonight's sunset, find the latitude closest to yours, and add or subtract. These are minutes from sunset over a level horizon.</p>
""" + table(["Latitude", "Season", "Golden hour starts", "Golden hour ends", "Blue hour ends"], [
   ("25° (Miami)", "March, September", "30 before", "14 after", "23 after"),
   ("25°", "June", "33 before", "16 after", "26 after"),
   ("25°", "December", "34 before", "15 after", "25 after"),
   ("35° (Charlotte)", "March, September", "33 before", "15 after", "25 after"),
   ("35°", "June", "38 before", "18 after", "30 after"),
   ("35°", "December", "39 before", "17 after", "28 after"),
   ("45° (Minneapolis)", "March, September", "39 before", "18 after", "29 after"),
   ("45°", "June", "45 before", "23 after", "38 after"),
   ("45°", "December", "49 before", "21 after", "34 after"),
  ]) + """
<p>Example: it's late June in Charlotte and sunset is at 8:42 PM. Golden hour runs from about 8:04 to 9:00 PM, and blue hour follows until about 9:12 PM.</p>
<p>For sunrise, flip it. Blue hour comes first, then golden hour starts 14 to 23 minutes before sunrise and lasts until 30 to 49 minutes after.</p>
<h2>What do the names mean?</h2>
<p>They describe how high the sun is, not a fixed clock hour.</p>
""" + table(["Light", "Sun's position"], [
   ("Golden hour", "6° above to 4° below the horizon"), ("Blue hour", "4° to 6° below"),
   ("Civil twilight ends", "6° below"), ("Nautical twilight ends", "12° below"),
   ("Full darkness", "18° or more below"),
  ]) + """
<p>The twilight angles are standard. The golden and blue hour angles aren't, so two apps can disagree by several minutes and both be right. These are the ones Predawn uses.</p>
<h2>Why does it last longer in some places?</h2>
<p>Near the equator the sun drops almost straight down, so it crosses those angles fast. Farther north it sets on a slant and takes longer. Around the equinoxes the slant is steepest, so March and September have the shortest golden hours and June and December the longest.</p>
<h2>Where will the sun set?</h2>
<p>It only sets due west, 270° on a compass, around the equinoxes. The rest of the year it moves along the horizon, and that decides whether a street, valley or beach gets the light.</p>
""" + table(["Latitude", "June sunset", "December sunset"], [
   ("25°", "296°, west-northwest", "244°, west-southwest"), ("35°", "300°, west-northwest", "242°, west-southwest"),
   ("45°", "305°, northwest", "237°, west-southwest"),
  ]) + """
<p>For sunrise, subtract the number from 360. At 35° north the June sun rises at about 60°.</p>
<h2>How to plan the light</h2>
<ol>
<li>Arrive before golden hour starts, so you've picked your spot when the light turns.</li>
<li>Check for hills. If a ridge stands 3° above the horizon, direct sun ends well before sunset.</li>
<li>Stay past sunset. Color in the clouds often peaks after the sun is gone.</li>
<li>Bring a tripod for blue hour. Shutter times run to several seconds.</li>
</ol>
<h2>How Predawn helps</h2>
<p>Predawn shows golden hour, blue hour and every twilight for a place on a strip you can scrub. The sun's line sits on the map from where you'll stand, and a 3D view shows the scene in the light of that minute. Those are free. The times work without a signal. Maps and the cloud forecast need a connection.</p>
""" + figure("planner", "Predawn's plan map at Cape Elizabeth, Maine, with sun and moon lines from the standing spot and a light strip for the evening", "The plan map: sun and moon lines from your spot, and a strip for the light."),
  "who": "It's for photographers and anyone planning portraits, a proposal or a drone flight around the light. It doesn't predict how colorful a sunset will be, because no angle can. It needs iOS 26 or later, and there's no Android version.",
  "faq": [
   ("Is golden hour really an hour?", "Rarely. Between Miami and Minneapolis it runs from about 44 to 70 minutes, depending on the date. It gets longer the farther north you go."),
   ("Is blue hour before or after golden hour?", "After it in the evening and before it in the morning. It's much shorter, about 9 to 15 minutes in most of the US with the angles used here."),
   ("Why does another app give a different time?", "There's no official definition of golden hour. Some apps stop it at sunset or use a different sun angle. Compare the angles, not the clock times."),
   ("Does golden hour happen when it's cloudy?", "The sun is at the same angle, but thick cloud blocks the warm light. Broken cloud with a clear strip near the horizon can be the best of all."),
   ("Is it free to see golden hour times in Predawn?", "Yes. Golden hour, blue hour and twilight times are free, and there's no account."),
  ],
 },
]

def guide_page(g):
    link = cpp_link(g["cpp"], g["ct"])
    others = "\n".join(f'<li><a href="{o["file"]}">{o["h1"]}</a></li>' for o in GUIDES if o is not g)
    faq = "\n".join(f"<h3>{q}</h3>\n<p>{a}</p>" for q, a in g["faq"])
    plain = lambda t: html.unescape(re.sub(r"<[^>]+>", "", t))
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in g["faq"]]},
        ensure_ascii=False, indent=1)
    body = f"""<article class="legal guide">
<h1>{g["h1"]}</h1>
<p class="answer">{g["answer"]}</p>
<p class="updated">Updated {GUIDES_UPDATED}</p>
{g["body"]}
<h2>Who it's for, and who it's not for</h2>
<p>{g["who"]}</p>
<h2>Questions</h2>
{faq}
<p style="margin-top:32px"><a class="btn" href="{link}">Get Predawn on the App Store</a></p>
<p class="note">Free to start on iPhone and iPad. No account.</p>
<h2>More guides</h2>
<ul>
{others}
</ul>
</article>
"""
    return page(g["title"], g["desc"], g["file"], body, f'<script type="application/ld+json">\n{ld}\n</script>\n', store=link, og_type="article")

guides_html = "\n".join(f'    <li><a href="{g["file"]}">{g["h1"]}</a><span>{g["home"]}</span></li>' for g in GUIDES)

INDEX = f"""<div class="sky"><section class="wrap hero">
  <div>
    <span class="eyebrow">Sun &amp; moon photo planner for iPhone and iPad</span>
    <h1>Know the minute.</h1>
    <p class="lede">Pick a landmark, choose the sun or the moon, and Predawn finds the dates it lines up, where to stand and what to dial in. Then it checks the sky and gets you there on time.</p>
    <div class="cta"><a class="btn" href="{STORE}">Download on the App Store</a><span class="note">Free to start. No account.</span></div>
  </div>
  <img class="phone" src="assets/shot-detail.webp" alt="A Predawn plan: full moon behind the lighthouse at 4:23 PM on Tuesday, November 24, drawn in that minute's sky" width="440" height="956">
</section></div>

<section class="wrap" aria-labelledby="how">
  <div class="section-head"><h2 id="how">Plan the picture, not the paperwork</h2><p>Predawn starts with the answer: the date, the spot and the minute. The map and the math are there when you want them.</p></div>
  <div class="features">
    <div class="card"><h3>An answer for tonight</h3><p>Go, Check or No for the night sky, with the reason: the moon, how long it's truly dark, and the cloud forecast hour by hour.</p></div>
    <div class="card"><h3>Dates from a sentence</h3><p>"Full moon rising behind the lighthouse, near sunset." Predawn searches the year and lists every match, best light first, with how far to step left or right.</p></div>
    <div class="card"><h3>Will anything block it?</h3><p>Line of sight checks the ground between you and the horizon and tells you when the moon clears the rocks or the sun clears the ridge.</p></div>
    <div class="card"><h3>See it from anywhere</h3><p>Scout shows a 3D view from your spot with the light at the minute you chose. On site, the camera view shows where the sun and moon will rise.</p></div>
    <div class="card"><h3>Gets you there on time</h3><p>A leave-now alert from the drive and walk time you add to a plan, an optional wake alarm, a countdown in the Dynamic Island, and forecast alerts 48 and 3 hours before.</p></div>
    <div class="card"><h3>Built for the dark</h3><p>Red night keeps your eyes adapted. Big targets for gloved hands. Sun and moon times work without signal.</p></div>
  </div>
</section>

<section class="wrap" aria-labelledby="look">
  <div class="section-head"><h2 id="look">A look inside</h2><p>Real screens from the app, planning a full moon behind Portland Head Light, Maine. Each plan is drawn in the sky of its own minute.</p></div>
  <div class="shots">
{shots_html}
  </div>
</section>

<section class="wrap" aria-labelledby="tools">
  <div class="section-head"><h2 id="tools">Every tool you reach for</h2><p>Set your camera and lens once. Every calculator starts from your gear and your plan.</p></div>
  <ul class="tools">
{tools_html}
  </ul>
</section>

<section class="wrap" id="pricing" aria-labelledby="price-h">
  <div class="section-head"><h2 id="price-h">Free to start</h2><p>Tonight, planning, Find dates, the camera view, forecast alerts and most tools are free. Pro is for the night shooters and the obsessive planners.</p></div>
  <div class="pricing">
    <div class="card"><h3>Free</h3><div class="price">$0</div><ul><li>Tonight's verdict and every light band</li><li>Plan map with sun and moon lines, line of sight and clouds</li><li>Find dates and matches</li><li>Camera view and Scout</li><li>Forecast and leave-now alerts</li><li>The tide on each plan</li><li>12 of the 14 calculators</li></ul></div>
    <div class="card hi"><h3>Pro, yearly</h3><div class="price">$9.99 <small>/ year from December 24, 2026</small></div><ul><li>1-week free trial for new subscribers</li><li>Milky Way, shadow and tide layers</li><li>Cloud by height</li><li>NOAA tide charts, polar alignment, star trails, time-lapse</li><li>Apple Watch app</li></ul></div>
    <div class="card"><h3>Pro, once</h3><div class="price">$14.99</div><ul><li>Everything in Pro</li><li>One purchase, no subscription</li><li>Yours to keep</li></ul></div>
  </div>
  <p class="note" style="margin-top:16px">US prices; they may differ in your country. The yearly plan renews automatically unless cancelled at least 24 hours before it ends. Manage it in your Apple Account settings.</p>
</section>

<section class="wrap" aria-labelledby="priv">
  <div class="section-head"><h2 id="priv">Private by default</h2></div>
  <div class="privacy">
    <div class="card"><h3>No account</h3><p>Nothing to sign up for.</p></div>
    <div class="card"><h3>On your iPhone</h3><p>Plans, places and gear stay on the device.</p></div>
    <div class="card"><h3>No tracking</h3><p>No ads, no analytics, no third-party code.</p></div>
    <div class="card"><h3>No server of ours</h3><p>Forecasts from Apple Weather, maps from Apple Maps, terrain from public Copernicus files. Only Apple sees your exact spot.</p></div>
  </div>
  <p class="note" style="margin-top:16px"><a href="privacy-policy.html">Read the privacy policy</a></p>
</section>

<section class="wrap" id="guides" aria-labelledby="guides-h">
  <div class="section-head"><h2 id="guides-h">Guides</h2><p>The method behind each shot. Useful with any camera, and without the app.</p></div>
  <ul class="guide-list">
{guides_html}
  </ul>
</section>

<section class="wrap" style="text-align:center">
  <h2>Know the minute.</h2>
  <p class="note">Predawn for iPhone and iPad. Requires iOS 26 or iPadOS 26, or later.</p>
  <a class="btn" href="{STORE}">Download on the App Store</a>
</section>
"""

PRIVACY = f"""<article class="legal">
<h1>Privacy Policy</h1>
<p class="updated">Last updated {UPDATED}</p>
<h2>The short version</h2>
<ul>
<li>Predawn has no accounts, no ads and no analytics or tracking software.</li>
<li>Your plans, places, gear and photos stay on your device.</li>
<li>Your location is used on your device. Its coordinates are sent to Apple to fetch the weather forecast, maps and place search. They are not sent to us.</li>
<li>We do not run a server that receives your data, and we do not sell or share personal information.</li>
</ul>
<h2>1. Who we are</h2>
<p>Predawn is a sun and moon photo planner for iPhone and iPad made by Jake Williams ("we", "us"). This policy explains what information the app handles, where it goes and the choices you have. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>2. What the app handles</h2>
<table>
<thead><tr><th>Information</th><th>What it is used for</th><th>Where it goes</th></tr></thead>
<tbody>
<tr><td>Precise location</td><td>Sun and moon times and positions where you are, tonight's verdict, and the forecast.</td><td>Used on your device. Coordinates are sent to Apple Weather for the forecast and to Apple Maps for maps and place names. Not sent to us.</td></tr>
<tr><td>Terrain</td><td>Ground heights for line of sight and for the spot and landmark you plan with.</td><td>Downloaded from the public Copernicus DEM files on Amazon Web Services. Requests name only the one-degree map square (about 100 km across), never your exact position, and carry no identifier. The files are kept on your device.</td></tr>
<tr><td>Tides (Pro)</td><td>Tide heights for the place you plan at, on US coasts.</td><td>NOAA's station list is downloaded and the nearest station is chosen on your device. NOAA is asked only for that station's number and the dates; never your location. Predictions are kept on your device.</td></tr>
<tr><td>Landmark heights</td><td>How tall a building or landmark you plan with is, so the angles are right.</td><td>When a landmark you chose has no height yet, its coordinates are sent to OpenStreetMap (Overpass) and, if that finds nothing, to Wikidata. Only the landmark&rsquo;s position is sent: not its name, not your location, and no identifier. The height is kept on your device.</td></tr>
<tr><td>Plans, places and gear</td><td>Your saved shoots, spots, cameras, lenses and settings.</td><td>Stored on your device. Widgets read them through a shared container on the same device.</td></tr>
<tr><td>Camera (optional)</td><td>The camera view that shows where the sun and moon will be over the scene, and Shoot, which takes the photos you plan.</td><td>The camera view is shown live on your screen and records nothing. Photos you take with Shoot are saved to your photo library on your device, with the spot's location and the plan's name written into the file. They are never uploaded or sent to us.</td></tr>
<tr><td>Photos (optional)</td><td>Saving the photos you take with Shoot, and attaching the photo you took to a plan.</td><td>Predawn asks for permission to add photos only: it can save to your library and cannot see what is in it. A result photo is only the one you pick, kept on your device.</td></tr>
<tr><td>Calendar (optional, add only)</td><td>Adding a shoot and its leave time to your calendar when you ask.</td><td>Written to your calendar on your device. Predawn cannot read your calendar.</td></tr>
<tr><td>Purchases</td><td>Unlocking Predawn Pro.</td><td>Handled by Apple. We do not receive your name, payment details or purchase history.</td></tr>
<tr><td>Crash reports</td><td>Fixing bugs.</td><td>Predawn sends none itself. If you have chosen to share analytics with app developers in iOS Settings, Apple may send us crash reports that do not identify you.</td></tr>
</tbody>
</table>
<p>On the App Store, Predawn's privacy label lists one item, Precise Location, used for App Functionality, not linked to you and not used for tracking. It is listed because forecast requests to Apple Weather include coordinates.</p>
<h2>3. Location</h2>
<p>With your permission, Predawn uses your location to work out tonight's light, the sun and the moon where you are, and to request the forecast for that spot. You can refuse or withdraw permission at any time in Settings &gt; Privacy &amp; Security &gt; Location Services &gt; Predawn. Without it you can still choose any place by searching or dropping a pin.</p>
<h2>4. Weather, maps, terrain, landmark heights and tides</h2>
<p>Forecasts come from Apple Weather (WeatherKit). Each request contains the coordinates of your location or a place you chose, and nothing that identifies you to us. Maps, place search, 3D views and Look Around use Apple Maps. Apple handles these requests under <a href="https://www.apple.com/legal/privacy/">its own privacy policy</a>. Tide predictions (Pro) come from NOAA's public tide service: Predawn downloads NOAA's list of stations, picks the nearest one on your device, and asks NOAA only for that station's number and the dates you are looking at, never your location. All sun and moon calculations, line of sight, terrain shadows and tonight's verdict are worked out on your device.</p>
<p>Hills and ridges come from Copernicus DEM, a free elevation model published by the European Union and ESA and hosted by Amazon Web Services. When you plan with a spot and a landmark, the app downloads the parts of the one-degree map squares they sit in. A request names the map square (for example "N39 W105") and a byte range, nothing that identifies you or your exact position; as with any download, Amazon sees the network address the request comes from. Amazon handles these requests under <a href="https://aws.amazon.com/privacy/">its own privacy notice</a>. Downloaded terrain is kept on your device (not backed up) so plans work without signal.</p>
<p>Landmark heights come from OpenStreetMap and Wikidata. When you make a building or landmark the subject of a plan and Predawn doesn&rsquo;t know its height, it asks the public OpenStreetMap Overpass service (overpass-api.de) for buildings within about 150&nbsp;m of the landmark&rsquo;s coordinates, and if none has a height, asks the Wikidata Query Service (query.wikidata.org, run by the Wikimedia Foundation) the same about tagged heights nearby. The request contains only those coordinates and the app&rsquo;s name and version; picking the right building happens on your device. Each landmark is looked up once, and a height you type yourself is never replaced. As with any download, these services see the network address the request comes from and handle it under their own privacy policies.</p>
<h2>5. Notifications and alarms</h2>
<p>Forecast re-checks, leave-now reminders and wake alarms are scheduled on your device. No push notification server is involved, and we do not know whether an alert was delivered or opened.</p>
<h2>6. Purchases</h2>
<p>Predawn Pro is sold by Apple as a yearly subscription or a one-time purchase. Apple processes the payment and tells the app on your device whether Pro is unlocked. We do not see your card number, billing address or Apple Account.</p>
<h2>7. What we do not do</h2>
<ul><li>No accounts or sign-in.</li><li>No advertising, and no advertising identifier.</li><li>No third-party analytics, tracking or crash-reporting software.</li><li>No sale or sharing of personal information.</li></ul>
<h2>8. Keeping and deleting your data</h2>
<p>Your plans, places, gear and settings stay on your device until you delete them. You can delete any plan in the app. Deleting Predawn removes everything it stored. Because we hold none of your data, there is nothing for us to delete on our side.</p>
<h2>9. Children</h2>
<p>Predawn is rated 4+ and is not directed at children. We do not knowingly collect personal information from children under 13. If you believe a child has sent us personal information by email, contact us and we will delete it.</p>
<h2>10. Your rights</h2>
<p>Depending on where you live, laws such as the GDPR or the CCPA give you rights to access, correct, delete or restrict the use of your personal data. Because your data is stored on your own device, you can do these things directly in the app. If you have a request we can help with, write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>11. Security</h2>
<p>Predawn relies on the protections built into iOS: its data sits inside the app's sandbox, protected by your passcode and the device's encryption, and every network request uses HTTPS.</p>
<h2>12. Changes</h2>
<p>If this policy changes, we will update the date at the top of this page. For a significant change we will also say so in the app.</p>
<h2>13. Contact</h2>
<p>Jake Williams<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</article>
"""

TERMS = f"""<article class="legal">
<h1>Terms of Use</h1>
<p class="updated">Last updated {TERMS_UPDATED}</p>
<h2>1. Agreement</h2>
<p>These terms cover your use of the Predawn app for iPhone and iPad, provided by Jake Williams ("we", "us"). By downloading or using Predawn you agree to them. If you do not agree, do not use the app. Apple's <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">standard end user license agreement</a> also applies.</p>
<h2>2. What Predawn does</h2>
<p>Predawn is a sun and moon photo planner. It includes:</p>
<ul>
<li><strong>Tonight.</strong> Light times, the moon and a verdict for the night sky based on Apple Weather data.</li>
<li><strong>Planning.</strong> Sun and moon positions on a map, Find dates for alignments with a subject, line of sight, a 3D scout view and a camera view.</li>
<li><strong>Saved plans.</strong> Timelines, pack lists, alerts and alarms, kept on your device.</li>
<li><strong>Tools.</strong> Photography calculators and polar alignment.</li>
<li><strong>Widgets and more.</strong> Home Screen and Lock Screen widgets, a Live Activity, Siri and Control Center controls.</li>
</ul>
<h2>3. Who can use it</h2>
<p>Predawn is rated 4+ on the App Store. You must be at least 13 to use it. If you are under the age of majority where you live, you need a parent's or guardian's permission.</p>
<h2>4. License</h2>
<p>We grant you a personal, non-exclusive, non-transferable, revocable license to use Predawn on Apple devices you own or control, as allowed by the App Store's usage rules. You may not copy, modify, sell, lease or reverse engineer the app, except where the law allows it.</p>
<h2>5. Predawn Pro</h2>
<p>Predawn is free to download and use. Predawn Pro unlocks extra features and is offered in two ways:</p>
<ul>
<li><strong>Yearly:</strong> $9.99 per year from December 24, 2026 ($19.99 before that date), renewing each year until cancelled, with a one-week free trial for eligible new subscribers.</li>
<li><strong>Once:</strong> $14.99. It does not renew and unlocks Pro for as long as the app is offered.</li>
</ul>
<p>Prices are for the United States and may differ elsewhere. Payment is charged to your Apple Account when you confirm the purchase. The subscription renews automatically unless you turn off auto-renew at least 24 hours before the end of the current period. Manage or cancel it in your App Store account settings. If you start a free trial and do not cancel before it ends, it becomes a paid subscription. Any unused part of a free trial is forfeited when you buy a subscription. Refunds are handled by Apple under its policies.</p>
<h2>6. Acceptable use and safety</h2>
<p>You agree not to use Predawn to break the law, to trespass, to enter closed or restricted areas, or to interfere with the app or the services it relies on. Places in the app, including the standing spots it suggests, may be private property, closed at certain hours, or dangerous: cliffs, tides, ice, wildlife, traffic and darkness. Check access rules and conditions yourself, and decide for yourself whether a place is safe.</p>
<h2>7. Calculations and forecasts are estimates</h2>
<p>Sun and moon positions are calculated to a high standard, but results depend on your device's location, the elevation data available and the settings you choose. Line of sight is an estimate from the terrain data available and the heights you enter. Forecasts come from Apple Weather and can be incomplete, delayed or wrong. Tide figures marked as sample data are illustrations, not predictions.</p>
<p>Do not rely on Predawn for navigation, safety, tide timing or any activity where a wrong time, place or forecast could cause harm.</p>
<h2>8. No warranty</h2>
<p>Predawn is provided "as is" and "as available", without warranties of any kind, express or implied, including merchantability, fitness for a particular purpose and non-infringement, to the extent the law allows.</p>
<h2>9. Limit of liability</h2>
<p>To the fullest extent the law allows, we are not liable for indirect, incidental, special, consequential or punitive damages, or for lost profits, data or goodwill, arising from your use of Predawn. Our total liability for any claim will not exceed the greater of what you paid us in the twelve months before the claim or twenty US dollars ($20).</p>
<h2>10. Ending these terms</h2>
<p>You can stop at any time by deleting the app. We may end or suspend your access if you seriously breach these terms or if we stop offering the app. Sections 7 to 9 and 12 continue to apply afterwards.</p>
<h2>11. Changes</h2>
<p>We may update these terms. If we do, we will change the date at the top of this page and, for a significant change, say so in the app. Using Predawn after a change means you accept the new terms.</p>
<h2>12. Governing law</h2>
<p>These terms are governed by the laws of the place where the developer lives, without regard to conflict-of-law rules. Disputes will be heard in the courts there, unless consumer law where you live gives you the right to bring a claim locally.</p>
<h2>13. Apple</h2>
<p>These terms are between you and us, not Apple. Apple is not responsible for Predawn or its content and has no obligation to provide support for it.</p>
<h2>14. Contact</h2>
<p>Jake Williams<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</article>
"""

FAQ = [
 ("Getting started", [
  ("What does Predawn need to work?", "An iPhone or iPad on iOS 26 or later. Location helps for tonight's light where you are; without it, search for a place or drop a pin."),
  ("Do I need an account?", "No. There is nothing to sign up for. Your plans stay on your device."),
 ]),
 ("Tonight and the forecast", [
  ("What do Go, Check and No mean?", "They answer whether tonight is worth going out for the night sky. The score combines how clear the forecast is during full darkness, whether the moon is down or thin, and how long it is truly dark. Tap the verdict for the reasons and the cloud by hour."),
  ("It says the forecast didn't load.", "Forecasts come from Apple Weather and need a connection. Sun and moon times always work offline. Open the app again when you are back online."),
  ("Why do the times differ from another app by a minute?", "Predawn uses the standard definitions: sunrise and sunset when the top of the sun touches the horizon, and twilights by the sun's centre. Golden hour runs from 6° above to 4° below the horizon, blue hour from 4° to 6° below. Other apps choose other angles."),
 ]),
 ("Planning", [
  ("How do I line up the moon with a landmark?", "Tap Find dates. Choose the sun or the moon, rising or setting, the landmark you want it behind, and where you can stand. Predawn searches the next year and lists every match, best light first, with how far to step to centre it."),
  ("What does \"stand 35 ft to the right\" mean?", "On that date the moon reaches the landmark a little to one side. Move that far, sideways to the line between you and the landmark, and it sits dead centre."),
  ("How does line of sight work?", "It checks the ground between you and the horizon in the direction of the sun or moon and tells you the margin, and the minute it clears anything in the way. Terrain comes from Copernicus DEM, downloaded for the area you plan in and kept for use offline. If it can't load, Predawn says so and treats both ends as level ground; you can also enter the height of what's in front of you."),
  ("Does the camera view work everywhere?", "It needs a device with a camera and works best after a short calibration: point at the sun or moon to lock the compass. Without a camera, use Scout's 3D view instead."),
 ]),
 ("Alerts and the field", [
  ("Which alerts will I get?", "For each saved plan: a forecast alert 48 hours and 3 hours before (when iOS lets Predawn refresh in the background, it says whether the sky looks clear), a leave-now alert once you add a drive or walk time to the plan, and an optional wake alarm 30 minutes before that. They are ordinary notifications, so Silent mode and Focus can quiet them. Change them in Settings > Alerts."),
  ("How do I turn on Red night?", "From Settings, the Control Center control, or let it turn on by itself after dark."),
  ("Will my plan work with no signal?", "Partly. Sun and moon times, positions and the timeline are worked out on your iPhone, so they always work. Terrain and tides you have already loaded stay on the phone. Maps, the forecast, place search and building heights need a connection."),
 ]),
 ("Predawn Pro", [
  ("What does Pro add?", "Milky Way core, terrain shadow and tide layers on the map, cloud by height, NOAA tide charts for US coasts, polar alignment, star trails, time-lapse and the Apple Watch app. Forecast alerts and the tide on each plan are free."),
  ("How do I restore a purchase?", "Open the Pro screen from Settings and tap Restore Purchases. Use the same Apple Account you bought with."),
  ("How do I cancel the yearly plan?", "In Settings > [your name] > Subscriptions on your iPhone, at least 24 hours before it renews."),
 ]),
]
faq_html = "\n".join(f"<h2>{sec}</h2>\n<dl class=\"faq\">" + "".join(f"<dt>{q}</dt><dd>{a}</dd>" for q, a in qs) + "</dl>" for sec, qs in FAQ)
SUPPORT = f"""<article class="legal">
<h1>Support</h1>
<p class="updated">Help with Predawn</p>
<h2>Get in touch</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>. It helps to include your device, your iOS version, the place and date you were planning, and what you expected to happen. A person reads every message.</p>
{faq_html}
</article>
"""

os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
open(os.path.join(OUT, "assets/site.css"), "w").write(CSS)
files = {
 "index.html": page("Predawn: Sun & Moon Photo Planner for iPhone. Know the minute.", "Pick a landmark, choose the sun or the moon, and Predawn finds the dates it lines up, where to stand and the camera settings. Free on iPhone and iPad.", "", INDEX, LD),
 "privacy-policy.html": page("Predawn Privacy Policy", "How Predawn handles your information: no accounts, no tracking, everything on your device.", "privacy-policy.html", PRIVACY),
 "terms-of-service.html": page("Predawn Terms of Use", "The terms for using Predawn and Predawn Pro.", "terms-of-service.html", TERMS),
 "support.html": page("Predawn Support", "Help with Predawn: the forecast, planning, alerts and Predawn Pro.", "support.html", SUPPORT),
}
files.update({g["file"]: guide_page(g) for g in GUIDES})
for name, text in files.items():
    open(os.path.join(OUT, name), "w").write(text)
# When a page changes, change its date here.
LASTMOD = {name: "2026-12-23" for name in files}
urls = "\n".join(f"  <url><loc>{BASE}{'' if n == 'index.html' else n}</loc><lastmod>{d}</lastmod></url>" for n, d in LASTMOD.items())
open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
open(os.path.join(OUT, "README.md"), "w").write("# predawn-site\n\nMarketing, guides, support, privacy and terms pages for Predawn, served by GitHub Pages at " + BASE + ".\n\nGenerated by `build_site.py`; edit that and run `python3 build_site.py .` to rebuild every page and `sitemap.xml`.\n")
open(os.path.join(OUT, ".nojekyll"), "w").write("")
print("wrote", ", ".join(files))
