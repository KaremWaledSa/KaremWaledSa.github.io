"""Build both portfolio sites into the repository root.

    python _build/build.py

Case-study text lives in projects.json; everything else is in this file.
Standard library only.
"""
import html, json, re
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://karemwaledsa.github.io/'
EMAIL = 'karemwaledmay@gmail.com'
GITHUB = 'https://github.com/KaremWaledSa'
LINKEDIN = 'https://www.linkedin.com/in/karemwaled/'
PREPLY = 'https://preply.com/en/tutor/5317400'
P = json.loads((Path(__file__).parent / 'projects.json').read_text(encoding='utf-8'))
VER = sha256((ROOT / 'styles.css').read_bytes() + (ROOT / 'script.js').read_bytes()).hexdigest()[:10]
e = lambda s: html.escape(s, quote=True)

# slug: (discipline, evidence labels). Order is the order of the index.
META = {
    'inmoov': ('robotics', ['Photos']),
    'interactive-robot-demonstrators': ('robotics', ['Video', 'Photos']),
    'plc-process-station': ('robotics', ['Photos']),
    'dc-motor-trainer': ('embedded', ['Photos']),
    'raspberry-pi-mobile-robots': ('robotics', ['Photos']),
    'industrial-prototypes': ('robotics', ['Video', 'Photos']),
    'adas': ('embedded', ['Simulation', 'Code']),
    'computer-vision': ('software', ['Code']),
    'rag-assistant': ('software', ['Code']),
    'ai-fitness-coach': ('software', ['Code']),
    'mechanical-design': ('mechanical', ['Video', 'CAD']),
    'mechanical-vice': ('mechanical', ['CAD']),
    'bevel-gear-assembly': ('mechanical', ['CAD']),
    'sheet-metal-enclosure': ('mechanical', ['CAD']),
    'odoo-workflows': ('software', ['Case notes']),
    'kingdom-of-steps': ('software', ['Code']),
    'relay-controller': ('embedded', ['Code']),
    'assistive-glove': ('embedded', ['Code']),
    'door-buzzer': ('embedded', ['Code']),
    'ntp-lantern': ('embedded', ['Code']),
    'ros2-mobile-robot': ('robotics', ['In progress']),
    'embedded-drivers': ('embedded', ['Write-up']),
    'smart-scooter': ('embedded', ['Write-up']),
    'smart-home': ('embedded', ['Write-up']),
    'firefighter-robot': ('robotics', ['Write-up']),
    'sunrise-alarm-circuit': ('embedded', ['Teaching project']),
}
assert set(META) == set(P)
NAMES = {'robotics': 'Robotics', 'embedded': 'Embedded', 'mechanical': 'Mechanical', 'software': 'Software'}


def clip(name, alt, up='', w=540, h=960):
    return (f'<video data-loop muted loop playsinline preload="metadata" width="{w}" height="{h}" '
            f'poster="{up}assets/video/{name}.webp" aria-label="{e(alt)}"><source src="{up}assets/video/{name}.mp4" type="video/mp4"></video>')


ARM = 'Orange 3D-printed robot arm moving through a programmed sequence on a desk'
TRACKED = 'White tracked robot moving its two arms through a programmed routine'
CAD = 'SolidWorks motion study of a crank turning a universal joint in a bracket'


def head(title, desc, path, image, up, body_class='', extra=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}assets/{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@112,700&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{up}styles.css?v={VER}">
<script src="{up}script.js?v={VER}" defer></script>{extra}
</head>
<body{f' class="{body_class}"' if body_class else ''}>
<a class="skip-link" href="#main">Skip to content</a>
'''


def header(up, tutor=False, home=False):
    eng = up or './'
    here = ' aria-current="true"'
    if tutor:
        links = '<a href="#courses">Courses</a><a href="#lessons">How lessons work</a><a href="#reviews">Reviews</a><a href="#faq">FAQ</a>'
        cta = f'<a class="button primary" href="{PREPLY}">Book a trial lesson</a>'
        brand = './'
    else:
        b = '' if home else up
        links = f'<a href="{b}#work">Projects</a><a href="{b}#experience">Experience</a><a href="{b}#skills">Skills</a>'
        cta = f'<a class="button primary" href="{b}#contact">Contact</a>'
        brand = eng
    return f'''<header class="site-header"><div class="shell nav-shell">
<a class="brand" href="{brand}">Karem Waled</a>
<div class="switch" role="navigation" aria-label="Choose a site"><a href="{eng}"{'' if tutor else here}>Engineering</a><a href="{'./' if tutor else up + 'tutor/'}"{here if tutor else ''}>Tutoring</a></div>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav class="site-nav" id="site-nav" aria-label="Main">{links}{cta}</nav>
</div></header>
<main id="main">
'''


def footer(up, tutor=False):
    other = f'<a href="{up}">Engineering site</a>' if tutor else f'<a href="{up}tutor/">Tutoring site</a>'
    return f'''</main>
<footer class="site-footer"><div class="shell"><p>Karem Waled Saleh, Egypt</p>{other}<a href="mailto:{EMAIL}">Email</a><a href="{GITHUB}">GitHub</a><a href="{LINKEDIN}">LinkedIn</a></div></footer>
'''


def tags(items):
    cls = {'Video': ' strong', 'Simulation': ' warn', 'In progress': ' warn'}
    return '<span class="tags">' + ''.join(f'<span class="tag{cls.get(t, "")}">{e(t)}</span>' for t in items) + '</span>'


# ---------------------------------------------------------------- engineering
def feature(slug, title, media, rows, links, pair=False):
    dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows)
    ls = ''.join(f'<a class="link" href="{u}">{t}</a>' for t, u in links)
    return (f'<article class="feature"><div class="feature-media{" pair" if pair else ""}">{media}</div><div class="feature-copy">'
            f'{tags(META[slug][1])}<h3>{title}</h3><dl class="spec">{dl}</dl><div class="links">{ls}</div></div></article>')


def engineering():
    count = lambda k: sum(1 for d, t in META.values() if d == k)
    code = sum('Code' in t for _, t in META.values())
    video = sum('Video' in t for _, t in META.values())
    rows = ''
    for slug, (disc, ev) in META.items():
        keys = [disc] + (['code'] if 'Code' in ev else []) + (['video'] if 'Video' in ev else [])
        rows += (f'<a href="projects/{slug}/" data-tags="{" ".join(keys)}"><h3>{e(P[slug]["title"])}</h3>'
                 f'<p>{e(P[slug]["intro"])}</p>{tags(ev)}</a>\n')
    chips = [('all', 'All', len(META))] + [(k, v, count(k)) for k, v in NAMES.items()] + [('code', 'With code', code), ('video', 'With video', video)]
    filters = ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v} ({n})</button>' for k, v, n in chips)

    feats = ''.join([
        feature('inmoov', 'InMoov humanoid robot',
                '<img src="assets/inmoov-hardware.webp" alt="Wired upper body of the InMoov humanoid during hardware integration" width="579" height="814" loading="lazy">'
                '<img src="assets/inmoov-rviz.webp" alt="InMoov model with joint controls in RViz" width="1286" height="852" loading="lazy" style="object-position:82% 50%">',
                [('What it is', 'A life-size, 3D-printed humanoid on a mobile base, with a ROS 1 software stack for arm motion, mapping and navigation.'),
                 ('My part', 'Arduino motion and joint calibration for fingers, shoulders and arms, subsystem integration, and ROS and OpenCV experiments.'),
                 ('Context', 'Ain Shams University graduation project by a team of seven, graded Excellent. Built on the open-source InMoov design.')],
                [('InMoov case study', 'projects/inmoov/')], pair=True),
        feature('interactive-robot-demonstrators', 'Robot arm and tracked robot',
                clip('robot-arm', ARM) + clip('tracked-robot', TRACKED),
                [('What it is', 'Two robots that run programmed motion routines for teaching and demonstration. I worked on them at Bedo Innovation Education.'),
                 ('My part', 'R&amp;D, assembly and integration of mechanisms, actuators, electronics and programmed motion.'),
                 ('Limits', 'Company work, so design files and source code stay private.')],
                [('Robot demonstrators case study', 'projects/interactive-robot-demonstrators/')], pair=True),
        feature('plc-process-station', 'PLC process station and motor trainer',
                '<img src="assets/plc-process.webp" alt="Karem Waled beside the PLC process station with its tanks, pipework and control panel" width="1300" height="2309" loading="lazy" style="object-position:50% 40%">'
                '<img src="assets/motor-trainer.webp" alt="DC motor trainer with a linear-motion axis above a labelled control panel" width="1300" height="731" loading="lazy">',
                [('What it is', 'A process rig with tanks, pumps, valves and sensors sequenced by a PLC, and a DC-motor trainer that shows drive, travel and limits.'),
                 ('My part', 'Design participation, assembly, integration and troubleshooting on both devices at Bedo Innovation Education.'),
                 ('Limits', 'Photos only. Performance figures were not kept, so none are quoted.')],
                [('Process station', 'projects/plc-process-station/'), ('Motor trainer', 'projects/dc-motor-trainer/')], pair=True),
        feature('adas', 'STM32 driver-assistance simulation',
                '<img class="fit" src="assets/adas-proteus.webp" alt="Proteus schematic of the STM32 controller with ultrasonic, infrared, motor and display connections" width="1800" height="1204" loading="lazy">',
                [('What it is', 'Register-level C firmware for an STM32F401 that changes speed state with obstacle distance and corrects its line from two IR sensors.'),
                 ('My part', 'One of about five trainees who wrote the firmware from scratch for the NTI embedded-systems capstone.'),
                 ('Limits', 'Runs in Proteus simulation only. No physical vehicle was built or tested.')],
                [('Driver-assistance case study', 'projects/adas/'), ('Source code on GitHub', P['adas']['repo'])]),
    ])

    jobs = [
        ('August 2026 to now', 'Odoo ERP software developer', '', 'Customer-service and delivery workflows in Python and XML: data models, access rules, validation, debugging and integration.', ('Anonymized case study', 'projects/odoo-workflows/')),
        ('September 2025 to January 2026', 'R&amp;D mechatronics engineer', 'El Sewedy Engineering Industrial', 'Concept development, mechanical design and SolidWorks documentation through quick design iterations.', None),
        ('June 2024 to May 2025', 'R&amp;D mechatronics engineer', 'Bedo Innovation Education', 'Robotic manipulators, automation stations, motor control and sensor integration, from design input to assembly and troubleshooting.', ('The four devices', 'projects/industrial-prototypes/')),
        ('January to March 2024', 'Embedded systems intern', 'Appraid-Tech', 'Firmware and automation in C, C++ and Python, connecting sensors, actuators and IoT gateways.', None),
        ('August 2022 to now', 'Robotics and STEM instructor, FLL coach', '', 'Project-based teaching with Arduino, Raspberry Pi, ESP boards and robotics challenges.', ('Tutoring site', 'tutor/')),
    ]
    job_html = ''.join(f'<article class="job"><p class="when">{w}</p><h3>{t}{f"<span>{c}</span>" if c else ""}</h3><div><p>{d}</p>{f"""<a class="link" href="{l[1]}">{l[0]}</a>""" if l else ""}</div></article>' for w, t, c, d, l in jobs)

    skills = [
        ('Robotics', 'ROS 1, URDF, MoveIt, RViz, joint calibration, robot assembly', ['inmoov', 'interactive-robot-demonstrators', 'raspberry-pi-mobile-robots']),
        ('Embedded and control', 'C and C++, STM32, AVR, Arduino, ESP8266 and ESP32, UART, PWM, PLC sequencing', ['adas', 'plc-process-station', 'relay-controller']),
        ('Mechanical design', 'SolidWorks parts, assemblies, sheet metal, motion studies and drawings', ['mechanical-design', 'sheet-metal-enclosure', 'dc-motor-trainer']),
        ('Software and vision', 'Python, OpenCV, Flask, Flutter, Node.js, PostgreSQL, Odoo', ['computer-vision', 'rag-assistant', 'ai-fitness-coach']),
    ]
    skill_rows = ''.join(f'<tr><th scope="row">{n}</th><td>{t}</td><td>{"".join(f"""<a href="projects/{s}/">{e(P[s]["title"])}</a>""" for s in sl)}</td></tr>' for n, t, sl in skills)
    creds = [('2025', 'NVIDIA, Fundamentals of Deep Learning'), ('2025', 'micro1, Certified R&amp;D Mechatronics Engineer'), ('2024', 'HackerRank, Introduction to Programming Using Python'),
             ('2023', 'NTI, Embedded Software Intensive Diploma'), ('2022', 'MATLAB Onramp'), ('2021', 'Edges for Training, Embedded Systems Diploma')]
    cred = ''.join(f'<li><time>{y}</time><span>{t}</span></li>' for y, t in creds)
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'Person', 'name': 'Karem Waled Saleh', 'jobTitle': 'Mechatronics and Robotics Engineer', 'url': BASE,
                     'image': BASE + 'assets/og-engineering.jpg', 'alumniOf': 'Ain Shams University', 'sameAs': [GITHUB, LINKEDIN, BASE + 'tutor/']})
    desc = 'Mechatronics and robotics engineer in Egypt. Real robots on video, embedded firmware, mechanical design and software, with my own part stated for each project.'
    page = head('Karem Waled | Mechatronics and robotics engineer', desc, '', 'og-engineering.jpg', '', extra=f'\n<script type="application/ld+json">{ld}</script>') + header('', home=True) + f'''
<section class="shell hero" id="top">
<div class="hero-copy"><h1>I build robots and the firmware that moves them.</h1>
<p class="lead">I’m Karem Waled, a mechatronics and robotics engineer in Egypt. I work where mechanics, electronics and code meet: assembling the machine, wiring it, programming it, and finding out why it doesn’t move yet.</p>
<div class="actions"><a class="button primary" href="#work">See the projects</a><a class="button" href="mailto:{EMAIL}">Email me</a></div></div>
<div class="machines"><button class="motion-toggle" type="button" hidden>Pause videos</button>
<figure><img src="assets/karem-inmoov-hero.webp" alt="Karem Waled standing beside the life-size InMoov humanoid robot" width="900" height="1852" fetchpriority="high"><figcaption><b>InMoov humanoid</b>Team graduation project</figcaption></figure>
<figure>{clip('robot-arm', ARM)}<figcaption><b>Robot arm</b>Bedo Innovation Education</figcaption></figure>
<figure>{clip('tracked-robot', TRACKED)}<figcaption><b>Tracked robot</b>Bedo Innovation Education</figcaption></figure></div>
</section>
<div class="shell"><ul class="facts">
<li><b>About two years</b>in engineering roles, since 2024</li>
<li><b>B.Sc. Mechatronics</b>Ain Shams University, 2022</li>
<li><b>{len(META)} projects</b>each with my part and its limits</li>
<li><b>{code} with public code</b>to read on GitHub</li></ul></div>
<section class="section shell" id="work" style="padding-top:var(--sec)"><div class="section-head"><h2>Four projects to start with</h2><p>For each one: what it is, what I did myself, and what it does not prove.</p></div>
{feats}</section>
<section class="section shell" id="all-projects"><div class="section-head"><h2>All {len(META)} projects</h2><p>The labels show what you can check for yourself: video, photos, code or CAD.</p></div>
<div class="filters" role="group" aria-label="Filter projects">{filters}</div><p class="sr-only" role="status" data-status></p>
<div class="index">{rows}</div></section>
<section class="section dark" id="experience"><div class="shell"><div class="section-head"><h2>Experience</h2></div>{job_html}</div></section>
<section class="section shell" id="skills" style="padding-top:var(--sec)"><div class="section-head"><h2>Skills, and where I used them</h2></div><span id="expertise"></span>
<table class="skills"><thead><tr><th scope="col">Area</th><th scope="col">Tools</th><th scope="col">Used in</th></tr></thead><tbody>{skill_rows}</tbody></table></section>
<section class="section shell two"><div class="stack" id="research"><h2>Where I’m heading</h2>
<p>I’m preparing for graduate study in robotics and intelligent systems. The questions that interest me are how a robot turns camera input into useful behavior, how it maps and moves on its own, and how mechanical limits shape both.</p>
<p>Right now I’m learning ROS 2 navigation, SLAM Toolbox and Nav2. That project is still at the setup stage, and its page says so.</p>
<a class="link" href="projects/ros2-mobile-robot/">ROS 2 study, in progress</a></div>
<div class="stack"><h2>Education</h2><p><strong>B.Sc. in Mechatronics Engineering</strong><br>Ain Shams University, 2017 to 2022. Graduation project graded Excellent.</p>
<ul class="dated">{cred}</ul><p>Arabic (native), English (B2), German (A2)</p></div></section>
<section class="section shell"><div class="other-site"><div><h2>I also teach this</h2><p>Robotics, Arduino, Python and beginner AI lessons for children, teens and adults, in Arabic or English.</p></div><a class="button" href="tutor/">Go to the tutoring site</a></div></section>
<section class="section dark" id="contact"><div class="shell closing"><div><h2>Have a machine that needs to work?</h2><p>I’m open to robotics, mechatronics and embedded roles, graduate research and technical collaboration.</p></div>
<div class="actions"><a class="button primary" href="mailto:{EMAIL}">{EMAIL}</a><a class="button" href="{LINKEDIN}">LinkedIn</a><a class="button" href="{GITHUB}">GitHub</a></div></div></section>
''' + footer('') + '</body></html>\n'
    (ROOT / 'index.html').write_text(page, encoding='utf-8', newline='\n')


# ---------------------------------------------------------------- case studies
FILLER = ('This page records the confirmed', 'Claims on this page are limited', 'No unrecorded benchmark', 'Project evidence is retained', 'The available engineering record')


def tidy(s):
    s = re.sub(r"^Karem Waled(?:'s)? (\w)", lambda m: m[1].upper(), s)
    return s.replace("Karem's role and permission", 'My role and permission').replace("Karem Waled's", 'my').replace('from Karem Waled', 'from me')


def fresh(items, seen):
    out = []
    for i in map(tidy, items):
        if i.startswith(FILLER) or i in seen:
            continue
        seen.add(i)
        out.append(i)
    return out


def case(slug, following):
    d, (disc, ev), up = P[slug], META[slug], '../../'
    seen = {tidy(d['role']), d['intro']}
    para = lambda items: ''.join(f'<p>{e(x)}</p>' for x in items)
    bl = lambda items: '<ul class="bullets">' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul>'
    problem, approach, result = (fresh(d[k], seen) for k in ('problem', 'approach', 'result'))
    did, system, evidence, limits = (fresh(d[k], seen) for k in ('did', 'system', 'evidence', 'limits'))
    if not limits:
        limits = ['I have no recorded performance measurements for this project, so none are quoted.']
    secs = ''
    for title, body in (('The problem', para(problem)), ('What I did', bl(did) if did else ''), ('How it was built', para(approach)),
                        ('How the system fits together', bl(system) if system else ''),
                        ('Details worth knowing', '<div class="steps">' + ''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in d['impl']) + '</div>' if d['impl'] else ''),
                        ('The result', para(result) + (bl(evidence) if evidence else ''))):
        if body:
            secs += f'<section><h2>{title}</h2>{body}</section>'
    secs += f'<section class="limits"><h2>Limits</h2>{para(limits)}</section>'
    links = [s for s in d['sources'] if s[2]]
    if links:
        secs += '<section><h2>Read the source</h2><ul class="source-list">' + ''.join(f'<li><a class="link" href="{e(u)}">{e(t)}</a><p>{e(x)}</p></li>' for t, x, u in links) + '</ul></section>'

    robots = (f'<div class="machines"><button class="motion-toggle" type="button" hidden>Pause videos</button><figure>{clip("robot-arm", ARM, up)}<figcaption><b>Robot arm</b>Running a programmed motion sequence</figcaption></figure>'
              f'<figure>{clip("tracked-robot", TRACKED, up)}<figcaption><b>Tracked robot</b>Moving both arms through a routine</figcaption></figure></div>')
    cover_img = {'computer-vision.png': 'computer-vision.webp', 'adas-architecture.png': 'adas-proteus.webp'}.get(d['cover'], d['cover'])
    gallery = [[{'computer-vision.png': 'computer-vision.webp'}.get(a, a), tidy(c)] for a, c in d['gallery']]
    if slug == 'adas':
        gallery.insert(0, ['adas-proteus.webp', 'Proteus schematic of the simulated vehicle controller.'])
    if slug == 'computer-vision':
        gallery.append(['cv-esp8266-board.webp', 'The ESP8266 board used as the alert device.'])
    if slug in ('interactive-robot-demonstrators', 'industrial-prototypes'):
        cover = f'<div class="shell case-cover">{robots}</div>'
    elif slug == 'mechanical-design':
        cover = f'<div class="shell case-cover"><div style="position:relative"><button class="motion-toggle" type="button" hidden>Pause videos</button>{clip("cad-mechanism", CAD, up, 1280, 720)}</div></div>'
    elif cover_img:
        photo = ' photo' if disc != 'mechanical' and slug not in ('adas', 'inmoov') else ''
        cover = f'<div class="shell case-cover{photo}"><img src="{up}assets/{cover_img}" alt="{e(gallery[0][1])}" fetchpriority="high"></div>'
    else:
        cover = ''
    gal = ''
    if gallery and not (len(gallery) == 1 and gallery[0][0] == cover_img and cover):
        gal = '<section class="shell section" style="padding-top:0"><div class="section-head"><h2>Pictures</h2></div><div class="gallery-grid">' + ''.join(
            f'<figure><button type="button" class="gallery-button" data-image="{up}assets/{a}" data-caption="{e(c)}" aria-label="Enlarge: {e(c)}"><img src="{up}assets/{a}" alt="{e(c)}" loading="lazy" width="800" height="600"></button><figcaption>{e(c)}</figcaption></figure>' for a, c in gallery) + '</div></section>'
    credit = f'<section class="shell credit" style="padding-bottom:56px"><h2>Credits</h2>{tidy(d["credit"])}</section>' if d['credit'] else ''
    repo = f'<a class="button primary" href="{d["repo"]}">{"Code on GitHub" if "Code" in ev else "Repository on GitHub"}</a>' if d['repo'] else ''
    og = 'og-engineering.jpg' if not cover_img else cover_img
    page = head(f'{d["title"]} | Karem Waled', d['intro'], f'projects/{slug}/', og, up) + header(up) + f'''
<div class="shell case-top"><a class="link" href="{up}#all-projects">All projects</a>{tags([NAMES[disc]] + ev)}<h1>{e(d['title'])}</h1><p class="lead">{e(d['intro'])}</p>
<div class="actions">{repo}<a class="button" href="mailto:{EMAIL}?subject={e(d['title']).replace(' ', '%20').replace('&amp;', '%26')}">Ask me about it</a></div></div>
{cover}
<div class="shell case-grid"><aside class="case-side"><div><h2>My part</h2><p>{e(tidy(d['role']))}</p></div><div><h2>Context</h2><p>{e(d['context'].replace(' · ', ', '))}</p></div><div><h2>Tools</h2>{tags(d['tech'])}</div></aside>
<div class="case-main">{secs}</div></div>
{gal}{credit}
<div class="shell next"><a class="link" href="../{following}/">Next: {e(P[following]['title'])}</a><a class="link" href="{up}#all-projects">All projects</a></div>
''' + footer(up) + ('<dialog class="lightbox" aria-label="Image viewer"><button type="button" class="lightbox-close">Close</button><img alt=""><p></p></dialog>\n' if gal else '') + '</body></html>\n'
    (ROOT / 'projects' / slug / 'index.html').write_text(page, encoding='utf-8', newline='\n')


# ---------------------------------------------------------------- tutoring
def tutoring():
    courses = [
        ('PictoBlox and AI', 'Ages 6 to 11', 'Block coding first, then simple AI ideas such as face detection, without typing syntax.', 'a jump-over-the-cactus game.'),
        ('MIT App Inventor', 'Ages 8 to 12', 'Design an Android app on screen, then make it respond with logic blocks.', 'a picture button that makes a sound.'),
        ('Robotics and LEGO', 'Ages 7 and up', 'Mechanisms, sensors, control loops and competition-style problem solving.', 'a robot that reacts to what its sensor sees.'),
        ('Python', 'Ages 10 and up', 'From variables and functions to windows, files and object-oriented projects.', 'a small ordering app with its own window.'),
        ('Arduino and IoT', 'Ages 12 and up', 'Electronics, sensors, motors and C++ on real boards or in a simulator.', 'a line-following robot.'),
        ('Fusion 360', 'Ages 12 and up', 'Sketching, 3D modeling and design for parts you can print.', 'a simple part modeled from a sketch.'),
    ]
    cards = ''.join(f'<article class="course"><span class="age">{a}</span><h3>{t}</h3><p>{d}</p><p><b>An early project:</b> {p}</p></article>' for t, a, d, p in courses)
    vids = [('intro-arduino', 'Arduino', '2 minutes', 'Sensors, motors and the projects you can reach.'), ('intro-python', 'Python', '2 minutes', 'What the code looks like, and a finished app running.'), ('intro-pictoblox', 'PictoBlox and AI', '5 minutes', 'Blocks, a small game and face detection.')]
    vid = ''.join(f'<figure><video controls playsinline preload="none" width="1280" height="720" poster="../assets/video/{n}.webp" aria-label="{t} course introduction"><source src="../assets/video/{n}.mp4" type="video/mp4"></video><figcaption><b>{t}</b>, {m}<br>{d}</figcaption></figure>' for n, t, m, d in vids if (ROOT / f'assets/video/{n}.mp4').exists())
    revs = [('Karem is a very chill person and understanding I never studied python before and after 2 classes only i understand almost everything now', 'Basem', 'December 2024'),
            ('Taking lessons with Mr. Karem is a great gain. He is an understanding, knowledgeable, and patient person. The most important thing for him is that you leave the lesson fully understanding every detail.', 'Majed', 'August 2025'),
            ('Karem is the best mechatronics engineer, he understands his work very well, and his approach is very clear. His explanations are excellent, and his experience in various fields is legendary.', 'Mohammed', 'June 2025')]
    rev = ''.join(f'<figure><blockquote>“{e(q)}”</blockquote><figcaption>{n}, {d}</figcaption></figure>' for q, n, d in revs)
    faqs = [('Which course should we start with?', 'Start with the trial lesson. I check what the learner already knows and what they want to make, then suggest the course. The ages on this page are a guide, and level matters more.'),
            ('Do we need to buy a robot or a kit?', 'Not at first. A laptop and an internet connection are enough for coding courses, and Arduino can begin in a simulator. If hardware makes sense later, I’ll suggest a simple starter kit.'),
            ('Are lessons in Arabic or English?', 'Either one, or a mix. I use the language the learner thinks in and add the English technical terms as we go.'),
            ('Online or in person?', 'Most lessons are online. In-person robotics sessions in Cairo are possible, depending on schedule and topic.'),
            ('Do you teach adults and university students?', 'Yes. I support university students and adult learners with Python, Arduino and robotics projects. I explain and debug with you, and you do the building.')]
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs)
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'Person', 'name': 'Karem Waled', 'jobTitle': 'Robotics, coding and STEM tutor', 'url': BASE + 'tutor/',
                     'knowsLanguage': ['ar', 'en'], 'alumniOf': 'Ain Shams University', 'sameAs': [PREPLY, LINKEDIN, BASE]})
    page = head('Karem Waled | Robotics, coding and STEM tutor', 'One-to-one robotics, Arduino, Python and beginner AI lessons with a mechatronics engineer, in Arabic or English. Book a trial lesson.', 'tutor/', 'og-tutoring.jpg', '../', 'tutor', f'\n<script type="application/ld+json">{ld}</script>') + header('../', tutor=True) + f'''
<section class="shell t-hero"><div class="hero-copy"><h1>Learn to code by building <mark>things that move</mark>.</h1>
<p class="lead">I’m Karem, a mechatronics engineer who teaches robotics, Arduino, Python and beginner AI to children, teens and adults. Lessons are in Arabic or English, and every course is built around projects.</p>
<div class="actions"><a class="button primary" href="{PREPLY}">Book a trial lesson</a><a class="button" href="#courses">Find a course</a></div><small>Booking and payment are handled by Preply.</small></div>
<img src="../assets/tutor/arduino-car.webp" alt="Blue four-wheel Arduino robot car with yellow wheels on a workbench" width="1600" height="863" fetchpriority="high"></section>
<div class="shell"><ul class="facts"><li><b>5.0 on Preply</b>11 reviews and 106 lessons as of December 2026</li><li><b>Teaching since 2022</b>robotics, coding and FLL coaching</li><li><b>Arabic and English</b>whichever the learner prefers</li><li><b>B.Sc. Mechatronics</b>Ain Shams University</li></ul></div>
<section class="section shell" id="courses" style="padding-top:var(--sec)"><div class="section-head"><h2>Courses by starting age</h2><p>Pick by age, then we adjust to the learner’s level.</p></div><div class="courses">{cards}</div></section>
<section class="section tint" id="showreel"><div class="shell"><div class="section-head"><h2>Watch a course introduction</h2><p>Recorded by me, so you can hear how I explain before you book.</p></div><div class="videos">{vid}</div></div></section>
<section class="section dark" id="lessons"><div class="shell"><div class="section-head"><h2>How the first lessons go</h2></div><ol class="flow"><li><h3>We find the real level</h3><p>In the trial lesson I check what the learner knows, what they enjoy and what they want to make.</p></li><li><h3>We build something small</h3><p>One idea at a time, used straight away in code, a circuit or a simulation that can be finished and understood.</p></li><li><h3>The learner explains it back</h3><p>We fix what breaks together, and the lesson ends when they can say in their own words why it works.</p></li></ol></div></section>
<section class="section tint" id="reviews"><div class="shell"><div class="section-head"><h2>What learners say</h2><p>Public reviews from my Preply profile. Two are shown in Preply’s translation.</p></div><div class="reviews">{rev}</div><p style="margin-top:28px"><a class="link" href="{PREPLY}">Read all reviews on Preply</a></p></div></section>
<section class="section shell teacher" id="about" style="padding-top:var(--sec)"><img src="../assets/tutor/karem-inmoov-portrait.webp" alt="Karem Waled with the InMoov humanoid robot" width="1100" height="1709" loading="lazy">
<div class="stack"><h2>Your teacher builds robots too</h2><p>I studied mechatronics at Ain Shams University, where my team’s graduation project was this life-size humanoid. Since then I’ve worked on robot arms, automation stations and embedded systems, so the examples in lessons come from machines I’ve had to fix myself.</p><p>I also coach robotics teams and took part in the MRC Egypt robotics competition in December 2023.</p><a class="link" href="../">See my engineering projects</a></div></section>
<section class="section shell two" id="faq"><h2>Questions parents and students ask</h2><div class="faq">{faq}</div></section>
<section class="section dark" id="book"><div class="shell closing"><div><h2>Start with one trial lesson.</h2><p>Tell me the learner’s age, what they’ve tried and what they’d love to make. If you’re not ready to book, email me first.</p></div><div class="actions"><a class="button primary" href="{PREPLY}">Book a trial lesson</a><a class="button" href="mailto:{EMAIL}?subject=Lessons">Email me</a></div></div></section>
''' + footer('../', tutor=True) + '</body></html>\n'
    (ROOT / 'tutor/index.html').write_text(page, encoding='utf-8', newline='\n')


engineering()
order = list(META)
for i, s in enumerate(order):
    case(s, order[(i + 1) % len(order)])
tutoring()
urls = ['', 'tutor/'] + [f'projects/{s}/' for s in order]
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{BASE}{u}</loc></url>\n' for u in urls) + '</urlset>\n', encoding='utf-8', newline='\n')
print('built', len(urls), 'pages', VER)
