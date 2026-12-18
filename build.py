#!/usr/bin/env python3
"""Generates the static pages for ProFit Solutions. Run: python3 build.py"""
from pathlib import Path

ROOT = Path(__file__).parent
V = "2"  # bump on deploy to bust caches

PHONE = "+91 78610 21958"
TEL = "+917861021958"
PHONE2 = "+91 99242 91958"
TEL2 = "+919924291958"
WA_DISP = "+91 76229 27564"
WA = "917622927564"
EMAIL = "info@profitsolutions.co.in"
EMAIL2 = "sales.profitsolutions@gmail.com"
ADDR = "405, 4th Floor, Gravity Retail & Work Spaces, Nikol, Ahmedabad – 380028"
HOURS = "Mon – Sat · 10:00 AM – 7:00 PM"

def ic(name, cls=""):
    p = {
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "arrow-l": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
        "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
        "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
        "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
        "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
        "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
        "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
        "search": '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
        "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
        "brief": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
        "crown": '<path d="m2 6 4 12h12l4-12-6 5-4-7-4 7z"/><path d="M6 21h12"/>',
        "cap": '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
        "wallet": '<path d="M20 12V8H6a2 2 0 0 1 0-4h12v4"/><path d="M4 6v12a2 2 0 0 0 2 2h14v-4"/><path d="M18 12a2 2 0 0 0 0 4h4v-4z"/>',
        "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
        "chart": '<path d="M3 3v18h18"/><path d="m19 9-5 5-4-4-3 3"/>',
        "bolt": '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
        "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
        "db": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14c0 1.7 4 3 9 3s9-1.3 9-3V5"/><path d="M3 12c0 1.7 4 3 9 3s9-1.3 9-3"/>',
        "star": '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
        "layers": '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/>',
        "handshake": '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.9-3.9a3 3 0 0 0-4.2 0l-.9.9a1 1 0 1 1-3-3l2.8-2.8a5.8 5.8 0 0 1 7.1-.9l.5.3a4 4 0 0 0 2.8.5L21 4"/><path d="m21 3 1 11h-2M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3M3 4h8"/>',
        "check": '<path d="M5 12l5 5L20 7"/>',
        "heart": '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/>',
        "trend": '<path d="m22 7-8.5 8.5-5-5L2 17"/><path d="M16 7h6v6"/>',
        "compass": '<circle cx="12" cy="12" r="10"/><path d="m16.2 7.8-2.1 6.3-6.3 2.1 2.1-6.3z"/>',
        "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6zM2 9h4v12H2z"/><circle cx="4" cy="4" r="2"/>',
        "insta": '<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".5"/>',
        "fb": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
    }[name]
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

WA_SVG = '<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.2.6 4.4 1.7 6.3L3.2 28.8l7.1-1.8a12.7 12.7 0 0 0 5.7 1.4c7 0 12.7-5.7 12.7-12.7S23 3 16 3zm0 23.1c-1.9 0-3.8-.5-5.4-1.5l-.4-.2-4.2 1.1 1.1-4.1-.3-.4a10.4 10.4 0 0 1-1.6-5.5C5.2 9.8 10 5.1 16 5.1s10.8 4.7 10.8 10.5S21.9 26.1 16 26.1zm5.9-7.8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.6 8.6 0 0 1-4.3-3.7c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4s-1.2 1.1-1.2 2.8 1.2 3.2 1.4 3.5 2.4 3.7 5.8 5.1c2.2.9 3 1 4.1.8.7-.1 1.9-.8 2.2-1.5s.3-1.4.2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'

def btn(href, label, kind="gold", icon="arrow", extra=""):
    target = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    i = WA_SVG if icon == "wa" else ic(icon)
    return f'<a class="btn btn-{kind}" href="{href}"{target}{extra}>{label}<span class="ic">{i}</span></a>'

def wa_link(msg):
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text={quote(msg)}"

NAV = [("index.html", "Home"), ("about.html", "About Us"), ("services.html", "Services"),
       ("careers.html", "Career & Reviews"), ("contact.html", "Contact Us")]

def header(active):
    links = "".join(f'<a href="{h}"{" class=\"active\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    mlinks = "".join(f'<a class="m" href="{h}">{t}<span>0{i+1}</span></a>' for i, (h, t) in enumerate(NAV))
    return f'''
<div class="topstrip"><div class="wrap">
  <div class="ts-l"><a href="tel:{TEL}">{ic("phone")}{PHONE}</a><a href="mailto:{EMAIL}">{ic("mail")}{EMAIL}</a></div>
  <div class="ts-r"><span>{ic("clock")}{HOURS}</span><span>{ic("pin")}Nikol, Ahmedabad</span></div>
</div></div>
<header class="header over"><div class="wrap">
  <a class="brand" href="index.html" aria-label="ProFit Solutions home"><img src="assets/img/logo.png" alt="ProFit Solutions logo" width="44" height="46"><span><b>ProFit Solutions</b><small>Recruitment · Staffing · Payroll</small></span></a>
  <nav class="nav" aria-label="Primary">{links}</nav>
  <span class="hdr-cta">{btn("contact.html", "Hire Talent")}</span>
  <button class="burger" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
</div></header>
<div class="mobile-nav">{mlinks}{btn(wa_link("Hi ProFit Solutions, I would like to know more about your services."), "Chat on WhatsApp", "wa", "wa")}</div>'''

def cta():
    return f'''
<section class="sec-sm"><div class="wrap"><div class="cta rv">
  <div><span class="eyebrow light">Let's build your team</span>
  <h2>Looking to hire the <span class="hl">right talent?</span></h2>
  <p>We are here to support your recruitment needs efficiently and professionally — from a single critical hire to an entire workforce.</p></div>
  <div class="ctas">{btn(wa_link("Hi ProFit Solutions, please call me back regarding a hiring requirement."), "Request a Callback", "gold", "phone")}{btn("contact.html#form", "Send Requirements", "ghost")}</div>
</div></div></section>'''

def footer():
    return f'''
<footer class="footer"><div class="wrap">
  <div class="f-top">
    <div><a class="brand" href="index.html"><img src="assets/img/logo.png" alt="" width="44" height="46"><span><b>ProFit Solutions</b><small>Recruitment · Staffing · Payroll</small></span></a>
      <p>Your trusted recruitment partner — connecting businesses across India with people who make a difference, with quality, transparency and speed.</p>
      <div class="socials"><a href="#" aria-label="LinkedIn">{ic("linkedin")}</a><a href="#" aria-label="Instagram">{ic("insta")}</a><a href="#" aria-label="Facebook">{ic("fb")}</a><a href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_SVG}</a></div></div>
    <div><h4>Company</h4><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
    <div><h4>Services</h4><ul>
      <li><a href="services.html#permanent">Permanent Recruitment</a></li><li><a href="services.html#staffing">Contract Staffing</a></li>
      <li><a href="services.html#executive">Executive Search</a></li><li><a href="services.html#campus">Campus Recruitment</a></li>
      <li><a href="services.html#payroll">Payroll Management</a></li><li><a href="services.html#training">Training &amp; Skilling</a></li></ul></div>
    <div><h4>Get in touch</h4><ul class="f-contact">
      <li>{ic("pin")}<span>{ADDR}</span></li>
      <li>{ic("phone")}<span><a href="tel:{TEL}">{PHONE}</a><br><a href="tel:{TEL2}">{PHONE2}</a></span></li>
      <li>{ic("mail")}<span><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="mailto:{EMAIL2}">{EMAIL2}</a></span></li>
      <li>{ic("clock")}<span>{HOURS}</span></li></ul></div>
  </div>
  <div class="f-big" aria-hidden="true">ProFit Solutions</div>
  <div class="f-bot"><span>© <span id="yr">2026</span> ProFit Solutions. All rights reserved.</span><span>Recruitment &amp; Workforce Solutions · Ahmedabad, Gujarat</span></div>
</div></footer>
<a class="wa-float" href="{wa_link("Hi ProFit Solutions! I'd like to know more about your services.")}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp"><span class="bubble">Need hiring help? Chat with us 👋</span><span class="btnwa">{WA_SVG}</span></a>
<button class="to-top" aria-label="Back to top">{ic("up")}</button>'''

def page(fname, title, desc, body):
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0a2350">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/hero-growth.webp">
<link rel="icon" href="assets/img/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={V}">
</head>
<body>
{header(fname)}
<main>
{body}
{cta()}
</main>
{footer()}
<script src="assets/js/main.js?v={V}"></script>
</body>
</html>
'''
    (ROOT / fname).write_text(html)

def phero(img, crumb, eyebrow, h1, lead, ctas=""):
    return f'''
<section class="hero phero">
  <div class="hero-bg"><img src="assets/img/{img}" alt=""></div>
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Home</a> &nbsp;/&nbsp; {crumb}</div>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    {f'<div class="ctas">{ctas}</div>' if ctas else ''}
  </div>
  <div class="hero-foot"><div class="wrap"><span>{eyebrow}</span><span class="scroll-cue"><i></i>Scroll to explore</span><span>Ahmedabad · India</span></div></div>
</section>'''

def lines(*ls):
    return "".join(f'<span class="line"><span>{l}</span></span>' for l in ls)

# ------------------------------------------------------------------ data
BANNERS = {"find-hire-grow.webp","hero-growth.webp","teams-tomorrow.webp","talent-opportunity.webp"}
SERVICES = [
    ("permanent", "Permanent Recruitment", "Core service", "search", "team-meeting.webp",
     "Find the right talent through our structured recruitment process. We source, screen and shortlist candidates who match your requirements and align with your culture."),
    ("staffing", "Contract Staffing", "Flexible workforce", "layers", "workspace.webp",
     "Meet project-specific needs with flexible contract staffing — scale your workforce up or down without long-term commitments."),
    ("executive", "Executive Search", "Leadership hiring", "crown", "consultation.webp",
     "Identify leaders who can drive your organisation forward through our targeted, confidential executive search."),
    ("campus", "Campus Recruitment", "Future workforce", "cap", "remote-interview.webp",
     "Build your future workforce by engaging fresh talent through campus hiring programmes, managed end-to-end by our team."),
    ("payroll", "Payroll Management", "Compliance first", "wallet", "office-cabin.webp",
     "Streamline payroll with compliant, accurate and secure outsourcing — salaries, statutory filings and analytics handled."),
    ("training", "Training & Skilling", "Upskill teams", "book", "workspace.webp",
     "Customised training programmes that build future-ready skills, boost productivity and improve retention."),
]
INDUSTRIES = ["Manufacturing", "IT & Software", "Logistics & Supply Chain", "Pharmaceuticals",
              "Construction", "BFSI (Banking & Finance)", "FMCG", "Healthcare", "Engineering", "Retail & E-commerce",
              "Energy & Infrastructure", "Telecom"]
PROCESS = [
    ("Understanding Requirements", "We take the time to understand your specific needs, role expectations and company culture."),
    ("Targeted Search", "Using advanced sourcing tools and our candidate network, we identify suitable profiles quickly."),
    ("Screening & Assessment", "Candidates are evaluated for skills, experience and cultural fit before profiles reach you."),
    ("Interview Coordination", "We schedule and coordinate interviews end-to-end, saving your HR team valuable time."),
    ("Selection & Onboarding", "Once you finalise a candidate, we assist with smooth onboarding for a seamless experience."),
    ("Post-Placement Follow-up", "We stay connected after joining to ensure mutual satisfaction and resolve concerns promptly."),
]
WHY = [
    ("bolt", "Quick Turnaround", "Shortlists in days, not weeks — without cutting corners on quality."),
    ("target", "Industry-Specific Recruiters", "Consultants who know your sector, its roles and its salary benchmarks."),
    ("shield", "Transparent Processes", "Clear terms, regular updates and no hidden surprises at any stage."),
    ("db", "Large Candidate Database", "Active and passive talent pools across functions, levels and cities."),
    ("heart", "Quality & Cultural Fit", "We hire for the long run — people who stay, perform and belong."),
    ("handshake", "Flexible Engagement", "Permanent, contract, RPO or project hiring — models that fit your budget."),
]
TESTIMONIALS = [
    ("ProFit Solutions helped us find the right candidates quickly for our urgent project requirements. They understood our needs and provided excellent support throughout the process.", "HR Manager", "Manufacturing Client", "HM"),
    ("Their transparent and systematic recruitment approach saved us time and ensured we hired people who truly fit our culture.", "CEO", "IT Startup", "CE"),
    ("From payroll to statutory compliance, everything runs on time every month. Our HR team can finally focus on people instead of paperwork.", "Finance Head", "Logistics Company", "FH"),
    ("They closed three senior positions for us within a month. The profiles were well-screened and the coordination was seamless.", "Director", "Pharmaceutical Company", "DR"),
]

# ------------------------------------------------------------------ HOME
def home():
    svc_items = "".join(f'''
      <div class="svc-item{" on" if i == 0 else ""}" data-tag="{s[2]}" data-desc="{s[5]}">
        <span class="num">0{i+1}</span><h3>{s[1]}</h3><span class="arr">{ic("arrow")}</span></div>''' for i, s in enumerate(SERVICES))
    svc_imgs = "".join(f'<img src="assets/img/{s[4]}" alt=""{" class=\"on\"" if i == 0 else ""} loading="lazy">' for i, s in enumerate(SERVICES))
    chips = "".join(f'<span class="chip"><i></i>{x}</span>' for x in INDUSTRIES) * 2
    steps = "".join(f'<div class="step rv d{i%3+1}"><div class="big">0{i+1}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(PROCESS))
    why = "".join(f'<div class="row rv"><span class="num">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (_, t, d) in enumerate(WHY))
    qs = "".join(f'''<div class="q"><div class="stars">★★★★★</div><blockquote>“{q}”</blockquote>
      <cite><span class="av">{a}</span><span><b>{r}</b><small>{c}</small></span></cite></div>''' for q, r, c, a in TESTIMONIALS)
    body = f'''
<section class="hero">
  <div class="hero-bg"><img src="assets/img/team-meeting.webp" alt="ProFit Solutions team in a hiring discussion" fetchpriority="high"></div>
  <div class="wrap">
    <span class="eyebrow light">Recruitment · Staffing · Payroll</span>
    <h1>{lines("Connecting", 'Talent with', '<span class="hl">Opportunity.</span>')}</h1>
    <p class="lead">At ProFit Solutions, we provide reliable recruitment and outsourcing services that help businesses grow with the right people — with a commitment to quality, transparency and speed.</p>
    <div class="ctas">{btn("contact.html", "Get Started")}{btn("services.html", "Explore Services", "ghost")}</div>
  </div>
  <div class="hero-badge"><div class="avs"><span style="background:#f5a623">R</span><span style="background:#7cc4ff">H</span><span style="background:#ffd27a">S</span><span style="background:#fff">+</span></div>
    <b>2,000+</b><small>candidates placed with 440+ satisfied clients across India</small></div>
  <div class="hero-foot"><div class="wrap"><span>01 — Find · Hire · Grow</span><span class="scroll-cue"><i></i>Scroll to explore</span><span>Est. Ahmedabad · Gujarat</span></div></div>
</section>

<div class="wrap"><div class="stats rv">
  <div class="stat"><b><span data-count="2000">0</span><em>+</em></b><span>Candidates Recruited</span></div>
  <div class="stat"><b><span data-count="440">0</span><em>+</em></b><span>Satisfied Clients</span></div>
  <div class="stat"><b><span data-count="5">0</span><em>+</em></b><span>Years of Experience</span></div>
  <div class="stat"><b><span data-count="17">0</span><em>+</em></b><span>Team Members</span></div>
</div></div>

<section class="sec"><div class="wrap">
  <div class="about-grid">
    <div><span class="eyebrow">Who we are</span></div>
    <div>
      <p class="statement">ProFit Solutions is a recruitment partner committed to delivering <span class="g">quality manpower</span> to businesses across industries. With a focus on long-term relationships and ethical practices, we make sure every person we place brings <span class="g">real value</span> to your organisation.</p>
      <div style="margin-top:36px">{btn("about.html", "More about us", "navy")}</div>
    </div>
  </div>
  <div class="pillars">
    <div class="pillar rv d1"><div class="top"><span class="icn">{ic("users")}</span><span class="num">01</span></div><div><h3>Recruit</h3><p>Permanent, executive and campus hiring with a structured, quality-first process.</p></div></div>
    <div class="pillar rv d2"><div class="top"><span class="icn">{ic("layers")}</span><span class="num">02</span></div><div><h3>Staff</h3><p>Flexible contract staffing to scale your workforce for projects and seasonal demand.</p></div></div>
    <div class="pillar rv d3"><div class="top"><span class="icn">{ic("wallet")}</span><span class="num">03</span></div><div><h3>Manage</h3><p>Payroll, compliance and training — the people operations that keep you moving.</p></div></div>
  </div>
</div></section>

<section class="sec white"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">02 — What we do</span><h2 class="rv">Six ways we help<br>you <span class="hl-navy">hire better.</span></h2></div>
    <div class="rv"><p>One partner for your entire talent journey — from the first job description to payroll on day thirty and beyond.</p><div style="margin-top:22px">{btn("services.html", "View all services", "line")}</div></div></div>
  <div class="svc">
    <div class="svc-list">{svc_items}</div>
    <div class="svc-panel">{svc_imgs}<div class="txt"><span class="tag">{SERVICES[0][2]}</span><h3 style="font-size:34px;margin-bottom:12px">{SERVICES[0][1]}</h3><p>{SERVICES[0][5]}</p><a class="more" href="services.html">Learn more {ic("arrow")}</a></div></div>
  </div>
</div></section>

<section class="sec dark" style="overflow:hidden"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">03 — Industries</span><h2 class="rv">Sector expertise,<br><span class="hl">every direction.</span></h2></div>
  <p class="rv">Industry-specific recruiters who understand your roles, your market and the skills that matter.</p></div>
  </div>
  <div class="marquee"><div class="track">{chips}</div></div>
</section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">04 — Our process</span><h2 class="rv">A hiring process<br>built on <span class="hl-navy">clarity.</span></h2></div>
  <p class="rv">Six clear steps from requirement to retention — so you always know where every position stands.</p></div>
  <div class="process">{steps}</div>
</div></section>

<section class="sec white"><div class="wrap why">
  <div class="why-side"><span class="eyebrow">05 — Why choose us</span><h2 class="h2 rv">Principles<br>before <span class="hl-navy">promises.</span></h2>
    <p class="muted rv" style="margin-top:20px;max-width:380px">Every placement reflects our name. Here's what you can hold us to on every engagement.</p>
    <div class="band rv" style="margin-top:30px"><img src="assets/img/find-hire-grow.webp" alt="Find. Hire. Grow. — Your trusted recruitment partner" loading="lazy"></div></div>
  <div class="why-list">{why}</div>
</div></section>

<section class="sec dark"><div class="wrap tst-wrap">
  <div class="tst-img rv"><img src="assets/img/consultation.webp" alt="ProFit consultant meeting a client" loading="lazy"></div>
  <div><span class="eyebrow">06 — Client voices</span>
    <div class="tst" style="margin-top:30px">{qs}</div>
    <div class="tst-ctrl"><button class="tst-prev" aria-label="Previous">{ic("arrow-l")}</button><button class="tst-next" aria-label="Next">{ic("arrow")}</button><span class="count">01 / 04</span>
    <a href="careers.html#reviews" style="margin-left:auto;color:var(--gold);font-weight:700">All reviews →</a></div></div>
</div></section>

<section class="sec-sm"><div class="wrap"><div class="band rv"><img src="assets/img/teams-tomorrow.webp" alt="Building stronger teams for a brighter tomorrow" loading="lazy"></div></div></section>
'''
    page("index.html", "ProFit Solutions | Recruitment, Staffing & Payroll Services in Ahmedabad",
         "ProFit Solutions — trusted recruitment agency in Ahmedabad. Permanent recruitment, contract staffing, executive search, campus hiring, payroll and training across India.", body)

# ------------------------------------------------------------------ ABOUT
def about():
    vals = [("bolt", "Speed", "Fast turnaround without compromising on quality."),
            ("shield", "Integrity", "Ethical, transparent practices at every step."),
            ("target", "Precision", "Hiring aligned to skills, goals and culture."),
            ("handshake", "Partnership", "Long-term relationships over one-time deals.")]
    v = "".join(f'<div class="pillar rv d{i+1}"><div class="top"><span class="icn">{ic(a)}</span><span class="num">0{i+1}</span></div><div><h3>{t}</h3><p>{d}</p></div></div>' for i, (a, t, d) in enumerate(vals))
    why = "".join(f'<div class="row rv"><span class="num">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (_, t, d) in enumerate(WHY))
    body = phero("workspace.webp", "About Us", "About ProFit Solutions",
                 lines("Your Trusted", '<span class="hl">Recruitment</span>', "Partner."),
                 "A recruitment and workforce solutions company helping businesses across India grow with the right people since day one.") + f'''

<section class="sec"><div class="wrap split">
  <div class="img-stack rv"><div class="a"><img src="assets/img/office-cabin.webp" alt="ProFit Solutions office cabin" loading="lazy"></div>
    <div class="b"><img src="assets/img/workspace.webp" alt="ProFit Solutions team workspace" loading="lazy"></div>
    <div class="yrs"><b>5+</b><span>Years of hiring<br>excellence</span></div></div>
  <div><span class="eyebrow">Our story</span>
    <h2 class="h2 rv">People first.<br><span class="hl-navy">Always.</span></h2>
    <p class="rv" style="margin-top:24px;font-size:17px;color:#33415a">ProFit Solutions is a recruitment agency committed to delivering quality manpower solutions to businesses across industries. With a focus on long-term relationships and ethical practices, we ensure every candidate we place brings value to your organisation.</p>
    <p class="rv muted">Whether you are a startup or an established enterprise, we align our approach to your hiring needs with precision and speed — sourcing highly skilled professionals and ensuring seamless workforce integration that meets and exceeds expectations.</p>
    <ul class="checks rv"><li>{ic("check")}Tailored hiring strategies</li><li>{ic("check")}Cross-sector expertise</li><li>{ic("check")}Top-quality candidates only</li><li>{ic("check")}Fast, efficient turnaround</li></ul>
    {btn("contact.html", "Talk to our team", "navy")}</div>
</div></section>

<div class="wrap"><div class="stats rv" style="margin-top:0">
  <div class="stat"><b><span data-count="2000">0</span><em>+</em></b><span>Candidates Recruited</span></div>
  <div class="stat"><b><span data-count="440">0</span><em>+</em></b><span>Satisfied Clients</span></div>
  <div class="stat"><b><span data-count="5">0</span><em>+</em></b><span>Years of Experience</span></div>
  <div class="stat"><b><span data-count="17">0</span><em>+</em></b><span>Team Members</span></div>
</div></div>

<section class="sec"><div class="wrap mv">
  <div class="mv-card n rv"><span class="bgnum">M</span><span class="eyebrow light">Our mission</span><h3>Seamless workforce integration.</h3>
    <p>To connect organisations with skilled, dedicated professionals through a process that is fast, transparent and built on trust — so every placement exceeds expectations.</p></div>
  <div class="mv-card g rv d1"><span class="bgnum">V</span><span class="eyebrow" style="color:rgba(11,20,36,.7)">Our vision</span><h3>Your growth is our mission.</h3>
    <p>To be India's most trusted talent partner — building stronger teams for a brighter tomorrow, one right hire at a time.</p></div>
</div></section>

<section class="sec white"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Our values</span><h2 class="rv">What we<br><span class="hl-navy">stand for.</span></h2></div><p class="rv">Four principles that shape every search, every shortlist and every client relationship.</p></div>
  <div class="pillars" style="grid-template-columns:repeat(4,1fr);margin-top:0">{v}</div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Inside ProFit</span><h2 class="rv">Where great<br>hires <span class="hl-navy">begin.</span></h2></div><p class="rv">Our Nikol, Ahmedabad office — where our recruiters, payroll specialists and consultants work for you.</p></div>
  <div class="gallery rv">
    <figure><img src="assets/img/workspace.webp" alt="Recruiter workstations" loading="lazy"><figcaption>Recruitment floor</figcaption></figure>
    <figure><img src="assets/img/office-cabin.webp" alt="Office cabin" loading="lazy"><figcaption>Consultation cabin</figcaption></figure>
    <figure><img src="assets/img/remote-interview.webp" alt="Virtual interview" loading="lazy"><figcaption>Virtual interviews</figcaption></figure>
    <figure><img src="assets/img/team-meeting.webp" alt="Team meeting" loading="lazy"><figcaption>Client strategy</figcaption></figure>
    <figure><img src="assets/img/consultation.webp" alt="Executive consultation" loading="lazy"><figcaption>Executive search</figcaption></figure>
  </div>
</div></section>

<section class="sec white"><div class="wrap why">
  <div class="why-side"><span class="eyebrow">Why choose us</span><h2 class="h2 rv">The ProFit<br><span class="hl-navy">difference.</span></h2>
    <div class="band rv" style="margin-top:30px"><img src="assets/img/talent-opportunity.webp" alt="Connecting talent with opportunity" loading="lazy"></div></div>
  <div class="why-list">{why}</div>
</div></section>
'''
    page("about.html", "About Us | ProFit Solutions — Your Trusted Recruitment Partner",
         "Learn about ProFit Solutions, an Ahmedabad recruitment agency with 5+ years of experience, 2000+ candidates placed and 440+ satisfied clients.", body)

# ------------------------------------------------------------------ SERVICES
def services():
    nav = "".join(f'<a href="#{s[0]}"{" class=\"on\"" if i == 0 else ""}><span>0{i+1}</span>{s[1]}</a>' for i, s in enumerate(SERVICES))
    nav += f'<a href="#consulting"><span>07</span>Business Consulting</a>'
    def block(i, key, title, sub, icon, img, intro, extra, cta_msg):
        return f'''
<article class="svc-block rv" id="{key}">
  <div class="hd"><div><span class="num">SERVICE 0{i}</span><h2>{title}</h2><div class="sub">{sub}</div></div><span class="icn">{ic(icon)}</span></div>
  {intro}
  {f'<div class="img{" banner" if img in BANNERS else ""}"><img src="assets/img/{img}" alt="{title}" loading="lazy"></div>' if img else ''}
  {extra}
  <div class="foot">{btn(wa_link(cta_msg), "Enquire on WhatsApp", "wa", "wa")}{btn("contact.html#form", "Send requirement", "line")}</div>
</article>'''
    blocks = "".join([
        block(1, "permanent", "Permanent Recruitment", "We are all about people. Permanently.", "search", "find-hire-grow.webp",
          "<p>In today's competitive market, attracting and retaining top talent is a critical differentiator. Our Permanent Recruitment services connect your organisation with high-quality professionals for long-term roles — we go beyond filling vacancies to build teams that drive real business impact.</p><p>We combine sectoral expertise, AI-powered recruitment tools and a rich pool of active and passive candidates to improve hiring effectiveness while reducing time-to-hire. Our skill-bucket approach maps each candidate's technical and soft skills to your business needs and culture.</p>",
          f'''<h3>Leveraging innovation in talent acquisition</h3><div class="feat">
          <div><b>AI-Driven Sourcing</b><p>Advanced algorithms to identify and engage high-potential candidates efficiently.</p></div>
          <div><b>Market Intelligence</b><p>Real-time insights on workforce trends, salary benchmarks and skill availability.</p></div>
          <div><b>Skill Assessment Tools</b><p>Modern tools to evaluate technical and behavioural competencies.</p></div>
          <div><b>Digital Platforms</b><p>Multi-channel sourcing via social, targeted campaigns and niche talent platforms.</p></div></div>
          <h3>A candidate-centric approach</h3><p>We prioritise diversity, inclusion and the candidate experience. Transparent communication throughout the journey improves their experience — and strengthens your employer brand.</p>''',
          "Hi ProFit Solutions, I'm interested in Permanent Recruitment services."),
        block(2, "staffing", "Contract & General Staffing", "Flexible, compliant and scalable workforce solutions.", "layers", "workspace.webp",
          "<p>Meet project-specific needs, seasonal demand or sudden market shifts with confidence. We manage end-to-end recruitment, onboarding, training, payroll and workforce administration — so you can scale quickly without long-term commitments or compliance headaches.</p><p>For specialised or interim needs, our <b>Professional Staffing</b> services give you access to project-based and interim specialists across mainstream and niche technologies.</p>",
          '''<h3>Industry focus</h3><ul class="ticks"><li>Process, Manufacturing & Mining</li><li>Pharmaceuticals & Healthcare</li><li>Energy — Renewable & Non-renewable</li><li>Media, Entertainment & Services</li><li>Engineering, Telecom & Construction</li><li>Real Estate & Infrastructure</li></ul>''',
          "Hi ProFit Solutions, I need contract staffing support."),
        block(3, "executive", "Executive Search", "Leaders who move your organisation forward.", "crown", "",
          "<p>Senior hires shape strategy, culture and results. Our targeted executive search identifies visionary leaders through discreet market mapping, direct approach and in-depth assessment — so you get leaders who fit your vision, not just the job description.</p>",
          '''<div class="feat"><div><b>Confidential search</b><p>Discreet outreach to passive, high-calibre leaders.</p></div><div><b>Market mapping</b><p>Clear view of available leadership talent and compensation.</p></div>
          <div><b>Deep assessment</b><p>Leadership, competency and culture-fit evaluation.</p></div><div><b>Seamless integration</b><p>Offer management and onboarding support for a smooth start.</p></div></div>''',
          "Hi ProFit Solutions, I'd like to discuss an executive search mandate."),
        block(4, "campus", "Campus Recruitment", "Build your future workforce.", "cap", "",
          "<p>Engage fresh, motivated talent through campus hiring programmes managed end-to-end by our team — from institute partnerships and pre-placement talks to assessments, interviews and offer roll-outs.</p>",
          '<ul class="ticks"><li>Institute tie-ups & scheduling</li><li>Aptitude & technical assessments</li><li>Group discussions & interviews</li><li>Offer roll-out & joining follow-up</li></ul>',
          "Hi ProFit Solutions, I'm interested in campus recruitment."),
        block(5, "payroll", "Payroll Management", "Simplifying payroll, ensuring compliance, empowering your workforce.", "wallet", "office-cabin.webp",
          "<p>We take the complexity out of payroll with tech-enabled, secure and precise outsourcing — from salary processing and reimbursements to statutory and tax compliance, delivered with complete confidentiality. Our solutions scale with startups, mid-sized businesses and large enterprises alike.</p>",
          '''<h3>What we handle</h3><ul class="ticks"><li>Salary & reimbursement processing</li><li>Payslip generation & distribution</li><li>Employee tax planning & declarations</li><li>PF, ESIC & Professional Tax</li><li>Gratuity & leave encashment</li><li>Full & final settlements</li><li>Compliance filings & remittances</li><li>Payroll MIS & analytics</li><li>Audit support for payroll compliance</li></ul>
          <div class="feat" style="margin-top:24px"><div><b>Secure & confidential</b><p>Encryption, secure transfers, strict access control and clear audit trails.</p></div>
          <div><b>Seamless integration</b><p>Works with your HRIS, attendance and benefits systems — fewer manual reconciliations.</p></div></div>''',
          "Hi ProFit Solutions, I'd like to know about your payroll services."),
        block(6, "training", "Training & Skilling", "Reinvent your workforce, future-proof your business.", "book", "",
          "<p>The key to sustainable growth is a workforce equipped with tomorrow's skills. We co-create, design and deliver tailored skilling programmes that enhance employability, productivity and retention — with measurable business outcomes.</p>",
          '''<h3>Key differentiators</h3><div class="feat">
          <div><b>Learner-centric</b><p>Personalised, engaging and employability-focused learning.</p></div><div><b>Industry-specific</b><p>Modules shaped by real-time talent market data.</p></div>
          <div><b>Co-created</b><p>Designed with you to match your objectives and culture.</p></div><div><b>Full lifecycle</b><p>Needs analysis, content, delivery and impact evaluation.</p></div></div>
          <h3>Areas of specialisation</h3><ul class="ticks"><li>Digital & IT — cloud, cybersecurity, data, AI/ML</li><li>Leadership development & coaching</li><li>Sales, customer service, HR & finance</li><li>Communication, problem-solving & adaptability</li></ul>''',
          "Hi ProFit Solutions, I'm interested in training & skilling programmes."),
        block(7, "consulting", "Business Consulting", "Strategy that turns people into performance.", "compass", "",
          "<p>Strategic HR and business consulting to optimise operations and drive growth — from workforce planning and organisation design to building high-performance teams.</p>",
          '<div class="feat"><div><b>Strategic planning</b><p>Long-term business and workforce strategy development.</p></div><div><b>Team development</b><p>Building and structuring high-performance teams.</p></div><div><b>Growth optimisation</b><p>Maximising business potential through people.</p></div><div><b>HR compliance support</b><p>Policies and processes aligned with labour laws.</p></div></div>',
          "Hi ProFit Solutions, I'd like to discuss business consulting."),
    ])
    body = phero("office-cabin.webp", "Services", "Our Solutions",
                 lines("Workforce", "solutions that", '<span class="hl">scale with you.</span>'),
                 "Recruitment, staffing, payroll and skilling — comprehensive services designed to accelerate your business growth.",
                 btn("#permanent", "Explore services") + btn(wa_link("Hi ProFit Solutions, I have a hiring requirement."), "WhatsApp us", "ghost", "wa")) + f'''
<section class="sec"><div class="wrap svc-layout">
  <aside class="svc-nav">{nav}<div class="help"><b>Not sure what you need?</b>Tell us your challenge and we'll recommend the right model.<a href="contact.html#form">Get free consultation →</a></div></aside>
  <div>{blocks}</div>
</div></section>

<section class="sec dark"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Industries we serve</span><h2 class="rv">Expertise across<br><span class="hl">sectors.</span></h2></div><p class="rv">Dedicated recruiters with deep domain knowledge for every industry we hire for.</p></div>
  <div class="ind-grid">{"".join(f'<div class="ind rv d{i%4+1}"><span class="num">{i+1:02d}</span><h4>{x}</h4></div>' for i, x in enumerate(INDUSTRIES))}</div>
</div></section>
'''
    page("services.html", "Services | Recruitment, Staffing, Payroll & Training — ProFit Solutions",
         "Permanent recruitment, contract staffing, executive search, campus hiring, payroll management, training & skilling and business consulting by ProFit Solutions.", body)

# ------------------------------------------------------------------ CAREERS & REVIEWS
def careers():
    jobs = [
        ("Sales Executive", "sales", "Ahmedabad", "1–3 yrs", "FMCG", True),
        ("Production Supervisor", "mfg", "Sanand / Changodar", "3–6 yrs", "Manufacturing", False),
        ("Software Developer (Full Stack)", "it", "Ahmedabad / Hybrid", "2–5 yrs", "IT & Software", True),
        ("Accounts Executive", "fin", "Ahmedabad", "1–4 yrs", "BFSI", False),
        ("Warehouse Executive", "mfg", "Ahmedabad", "1–3 yrs", "Logistics", False),
        ("QA / QC Officer", "mfg", "Ahmedabad", "2–5 yrs", "Pharmaceuticals", False),
        ("HR Recruiter (In-house – ProFit)", "hr", "Nikol, Ahmedabad", "0–2 yrs", "Join our team", True),
        ("Relationship Manager", "fin", "Gujarat", "2–5 yrs", "Banking", False),
    ]
    jhtml = "".join(f'''<div class="job rv" data-cat="{c}"><div><h3>{t}</h3><div class="meta"><span>{ic("pin","")}{l}</span><span>{e}</span><span>{ind}</span>{'<span class="hot">Urgent</span>' if hot else ''}</div></div>
      <a class="btn btn-navy" href="#apply" data-apply="{t}">Apply now<span class="ic">{ic("arrow")}</span></a></div>''' for t, c, l, e, ind, hot in jobs)
    opts = "".join(f"<option>{j[0]}</option>" for j in jobs) + "<option>Other / General application</option>"
    perks = [("trend", "Better opportunities", "Access to roles with 440+ hiring companies."), ("shield", "100% genuine jobs", "Verified employers — we never charge candidates."),
             ("users", "Personal guidance", "Interview prep and career advice from our recruiters."), ("bolt", "Faster hiring", "Shortlisting and interview scheduling in days.")]
    p = "".join(f'<div class="perk rv d{i+1}"><span class="icn">{ic(a)}</span><h4>{t}</h4><p>{d}</p></div>' for i, (a, t, d) in enumerate(perks))
    reviews = [
        ("Client", TESTIMONIALS[0][0], "HR Manager", "Manufacturing Client", "HM"),
        ("Client", TESTIMONIALS[1][0], "CEO", "IT Startup", "CE"),
        ("Candidate", "I was guided at every step — from resume tips to interview prep. Got placed in a reputed company within two weeks. Very professional team!", "Placed Candidate", "Sales Executive", "PC"),
        ("Client", TESTIMONIALS[2][0], "Finance Head", "Logistics Company", "FH"),
        ("Candidate", "Genuine consultancy with honest communication. They kept me updated throughout and never asked for any fees.", "Placed Candidate", "Accounts Executive", "AE"),
        ("Client", TESTIMONIALS[3][0], "Director", "Pharmaceutical Company", "DR"),
    ]
    r = "".join(f'''<div class="review rv"><span class="tag">{t}</span><div class="stars">★★★★★</div><p>“{q}”</p>
      <div class="who"><span class="av"{' style="background:var(--gold);color:var(--ink)"' if t=="Candidate" else ""}>{a}</span><span><b>{n}</b><small>{c}</small></span></div></div>''' for t, q, n, c, a in reviews)
    body = phero("remote-interview.webp", "Career &amp; Reviews", "Careers · Reviews",
                 lines("Your next", '<span class="hl">career move</span>', "starts here."),
                 "Explore current openings with our client companies, send us your resume, and read what clients and candidates say about working with ProFit.",
                 btn("#openings", "View openings") + btn("#reviews", "Read reviews", "ghost")) + f'''

<section class="sec" id="openings"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Current openings</span><h2 class="rv">Find the role<br>that <span class="hl-navy">fits you.</span></h2></div>
    <p class="rv">New positions are added every week. Don't see your role? Send a general application and we'll match you when the right one comes up.</p></div>
  <div class="filters"><button class="on" data-f="all">All roles</button><button data-f="sales">Sales</button><button data-f="it">IT</button><button data-f="mfg">Manufacturing &amp; Ops</button><button data-f="fin">Finance &amp; BFSI</button><button data-f="hr">HR</button></div>
  <div class="jobs">{jhtml}</div>
</div></section>

<section class="sec dark"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">For job seekers</span><h2 class="rv">Why candidates<br><span class="hl">choose ProFit.</span></h2></div><p class="rv">We believe in a candidate-centric approach — transparent, supportive and focused on your long-term growth.</p></div>
  <div class="perks">{p}</div>
</div></section>

<section class="sec" id="apply"><div class="wrap split" style="align-items:start">
  <div><span class="eyebrow">Apply now</span><h2 class="h2 rv">Send us your<br><span class="hl-navy">profile.</span></h2>
    <p class="rv muted" style="margin-top:22px;font-size:17px">Fill in your details and they'll reach our recruitment team on WhatsApp instantly. You can attach your resume in the chat, or email it to <a href="mailto:{EMAIL}" style="color:var(--navy-3);font-weight:700">{EMAIL}</a>.</p>
    <div class="band rv" style="margin-top:30px"><img src="assets/img/find-hire-grow.webp" alt="Find. Hire. Grow." loading="lazy"></div></div>
  <form class="form-card rv" data-wa="📄 *New Job Application — ProFit Solutions website*">
    <h3>Job application</h3><p class="muted" style="margin:0">Takes less than a minute.</p>
    <div class="fgrid">
      <div class="field"><label for="c-name">Full name *</label><input id="c-name" name="Name" required></div>
      <div class="field"><label for="c-phone">Phone *</label><input id="c-phone" name="Phone" type="tel" required></div>
      <div class="field"><label for="c-email">Email</label><input id="c-email" name="Email" type="email"></div>
      <div class="field"><label for="c-exp">Experience</label><select id="c-exp" name="Experience"><option>Fresher</option><option>1–2 years</option><option>3–5 years</option><option>6–10 years</option><option>10+ years</option></select></div>
      <div class="field full"><label for="c-role">Applying for</label><select id="c-role" name="Position">{opts}</select></div>
      <div class="field full"><label for="c-msg">Current role / skills</label><textarea id="c-msg" name="About me" placeholder="Current company, key skills, preferred location, notice period…"></textarea></div>
    </div>
    <div style="margin-top:22px"><button class="btn btn-wa" type="submit">Send via WhatsApp<span class="ic">{WA_SVG}</span></button></div>
    <p class="form-note">ProFit Solutions never charges candidates any fee for placement.</p>
    <div class="form-ok">✅ WhatsApp opened with your details — just hit send and attach your resume!</div>
  </form>
</div></section>

<section class="sec white" id="reviews"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Reviews</span><h2 class="rv">What people<br><span class="hl-navy">say about us.</span></h2></div><p class="rv">Feedback from the companies we hire for and the candidates we've placed.</p></div>
  <div class="rating-sum rv"><div><b>4.9</b><div class="stars" style="margin:6px 0 0">★★★★★</div><small style="opacity:.7">Average client &amp; candidate rating</small></div>
    <div class="bars"><div class="bar">5<i style="--w:92%"></i></div><div class="bar">4<i style="--w:7%"></i></div><div class="bar">3<i style="--w:1%"></i></div><div class="bar">2<i style="--w:0%"></i></div><div class="bar">1<i style="--w:0%"></i></div></div>
    {btn(wa_link("Hi ProFit Solutions, I'd like to share a review: "), "Share your review", "gold", "star")}</div>
  <div class="reviews">{r}</div>
</div></section>
'''
    page("careers.html", "Career & Reviews | Jobs and Testimonials — ProFit Solutions",
         "Explore current job openings through ProFit Solutions, apply instantly on WhatsApp, and read reviews from clients and placed candidates.", body)

# ------------------------------------------------------------------ CONTACT
def contact():
    faqs = [
        ("How quickly can you share candidate profiles?", "For most roles we share the first set of screened profiles within 3–7 working days, depending on seniority and niche skills."),
        ("Which industries and locations do you hire for?", "We hire across manufacturing, IT, logistics, pharma, construction, BFSI, FMCG and more — for locations across Gujarat and pan-India."),
        ("Do you charge candidates any fee?", "No. ProFit Solutions never charges job seekers. Our services are paid for by the hiring company."),
        ("What engagement models do you offer?", "Permanent recruitment, contract staffing, executive search, campus hiring, payroll outsourcing and training — individually or as a combined package."),
        ("Do you offer a replacement guarantee?", "Yes, permanent placements come with a replacement period. Exact terms are shared in our service agreement."),
    ]
    f = "".join(f'<details class="rv"{" open" if i == 0 else ""}><summary>{q}<i></i></summary><p>{a}</p></details>' for i, (q, a) in enumerate(faqs))
    body = phero("consultation.webp", "Contact Us", "Contact · Ahmedabad",
                 lines("Ready to find", "your next", '<span class="hl">great hire?</span>'),
                 "Let's connect. Tell us what you need — our team usually responds within a few working hours.",
                 btn(wa_link("Hi ProFit Solutions, I'd like to connect."), "Chat on WhatsApp", "wa", "wa") + btn(f"tel:{TEL}", "Call now", "ghost", "phone")) + f'''

<section class="sec" id="form"><div class="wrap contact-grid">
  <div class="cinfo">
    <span class="eyebrow">Get in touch</span>
    <h2 class="h2 rv" style="margin-bottom:20px">Let's <span class="hl-navy">talk.</span></h2>
    <a class="cbox wa rv" href="https://wa.me/{WA}" target="_blank" rel="noopener"><span class="icn">{WA_SVG}</span><span><small>WhatsApp</small><b>{WA_DISP}</b></span></a>
    <a class="cbox rv" href="tel:{TEL}"><span class="icn">{ic("phone")}</span><span><small>Call us</small><b>{PHONE}</b></span></a>
    <a class="cbox rv" href="tel:{TEL2}"><span class="icn">{ic("phone")}</span><span><small>Alternate number</small><b>{PHONE2}</b></span></a>
    <div class="cbox rv"><span class="icn">{ic("mail")}</span><span><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a><a href="mailto:{EMAIL2}">{EMAIL2}</a></span></div>
    <div class="cbox rv"><span class="icn">{ic("pin")}</span><span><small>Office</small><b>{ADDR}</b></span></div>
    <div class="cbox rv"><span class="icn">{ic("clock")}</span><span><small>Business hours</small><b>{HOURS}</b></span></div>
  </div>
  <form class="form-card rv" data-wa="📩 *New Enquiry — ProFit Solutions website*">
    <span class="eyebrow">Business enquiry</span>
    <h3 style="margin-top:14px">Send your requirements</h3><p class="muted" style="margin:0">Your enquiry goes straight to our team on WhatsApp.</p>
    <div class="fgrid">
      <div class="field"><label for="f-name">Your name *</label><input id="f-name" name="Name" required></div>
      <div class="field"><label for="f-co">Company</label><input id="f-co" name="Company"></div>
      <div class="field"><label for="f-phone">Phone *</label><input id="f-phone" name="Phone" type="tel" required></div>
      <div class="field"><label for="f-email">Email</label><input id="f-email" name="Email" type="email"></div>
      <div class="field"><label for="f-svc">Service needed</label><select id="f-svc" name="Service">{"".join(f"<option>{s[1]}</option>" for s in SERVICES)}<option>Business Consulting</option><option>Other</option></select></div>
      <div class="field"><label for="f-n">No. of positions</label><select id="f-n" name="Positions"><option>1</option><option>2–5</option><option>6–20</option><option>20+</option></select></div>
      <div class="field full"><label for="f-msg">Requirement details</label><textarea id="f-msg" name="Message" placeholder="Role, location, experience, budget, timeline…"></textarea></div>
    </div>
    <div style="margin-top:22px;display:flex;gap:12px;flex-wrap:wrap"><button class="btn btn-gold" type="submit">Send enquiry<span class="ic">{ic("arrow")}</span></button>
      <a class="btn btn-line" href="mailto:{EMAIL}?subject=Hiring%20requirement">Email instead<span class="ic">{ic("mail")}</span></a></div>
    <div class="form-ok">✅ WhatsApp opened with your enquiry — just hit send. We'll get back to you shortly!</div>
  </form>
</div></section>

<section class="sec-sm"><div class="wrap"><div class="map rv">
  <iframe title="ProFit Solutions office location" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=Gravity%20Retail%20%26%20Work%20Spaces%2C%20Nikol%2C%20Ahmedabad%20380028&t=&z=15&ie=UTF8&iwloc=&output=embed"></iframe>
</div></div></section>

<section class="sec"><div class="wrap why">
  <div class="why-side"><span class="eyebrow">FAQ</span><h2 class="h2 rv">Questions,<br><span class="hl-navy">answered.</span></h2>
    <p class="muted rv" style="margin-top:20px">Can't find what you're looking for? Message us on WhatsApp — we're happy to help.</p></div>
  <div class="faq">{f}</div>
</div></section>
'''
    page("contact.html", "Contact Us | ProFit Solutions — Recruitment Agency in Ahmedabad",
         "Contact ProFit Solutions, Nikol, Ahmedabad. Call +91 78610 21958 / +91 99242 91958, WhatsApp +91 76229 27564 or email info@profitsolutions.co.in for recruitment, staffing and payroll services.", body)

if __name__ == "__main__":
    home(); about(); services(); careers(); contact()
    print("built 5 pages")
