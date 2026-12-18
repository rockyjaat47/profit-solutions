"""Service catalogue: 4 main categories (Recruitment, Payroll, Compliances, Others).
Payroll & Compliances text comes word-for-word from the client's DOCX via docx_content.py."""
import re
from html import escape
from docx_content import parse

DOCX = parse()

def _first_sentence(t):
    m = re.match(r"(.+?\.)(\s|$)", t)
    return m.group(1) if m else t

def _render(blocks):
    out = []
    for b in blocks:
        if b[0] == "p":
            out.append(f"<p>{escape(b[1])}</p>")
            continue
        _, head, items = b
        if head.lower().startswith("important scope note"):
            out.append(f'<div class="note"><b>{escape(head)}</b><p>{escape(items[0]) if items else ""}</p></div>')
            continue
        out.append(f"<h4>{escape(head)}</h4>")
        if len(items) == 1:
            out.append(f"<p>{escape(items[0])}</p>")
        elif items:
            lis = []
            for it in items:
                m = re.match(r"^([A-Z][A-Za-z ]{2,40}): (.+)$", it)
                lis.append(f"<li><b>{escape(m.group(1))}:</b> {escape(m.group(2))}</li>" if m else f"<li>{escape(it)}</li>")
            out.append(f'<ul class="ticks">{"".join(lis)}</ul>')
    return "".join(out)

def _docx_items(svcs):
    items = []
    for x in svcs:
        first_p = next(b[1] for b in x["blocks"] if b[0] == "p")
        items.append({"id": x["id"], "title": x["title"], "sub": x["sub"],
                      "short": _first_sentence(first_p), "html": _render(x["blocks"])})
    return items

RECRUITMENT = [
    {"id": "permanent-recruitment", "title": "Permanent Recruitment", "sub": "We are all about people. Permanently.",
     "short": "Connect with high-quality professionals for long-term roles through our structured recruitment process.",
     "html": """<p>In today's competitive market, attracting and retaining top talent is a critical differentiator. Our Permanent Recruitment services connect your organisation with high-quality professionals for long-term roles — we go beyond filling vacancies to build teams that drive real business impact.</p>
<p>We combine sectoral expertise, AI-powered recruitment tools and a rich pool of active and passive candidates to improve hiring effectiveness while reducing time-to-hire. Our skill-bucket approach maps each candidate's technical and soft skills to your business needs and culture.</p>
<h4>Leveraging innovation in talent acquisition</h4><ul class="ticks">
<li><b>AI-Driven Sourcing:</b> Advanced algorithms to identify and engage high-potential candidates efficiently.</li>
<li><b>Market Intelligence:</b> Real-time insights on workforce trends, salary benchmarks and skill availability.</li>
<li><b>Skill Assessment Tools:</b> Modern tools to evaluate technical and behavioural competencies.</li>
<li><b>Digital Platforms:</b> Multi-channel sourcing via social media, targeted campaigns and specialised platforms to reach niche talent pools.</li></ul>
<h4>A candidate-centric approach</h4><p>We prioritise diversity, inclusion and the candidate experience. Transparent communication throughout the recruitment journey enhances the candidate experience — and strengthens your organisation's brand in the talent market.</p>"""},
    {"id": "contract-staffing", "title": "Contract & General Staffing", "sub": "Flexible, compliant and scalable workforce solutions.",
     "short": "Scale your workforce quickly for projects, seasonal demand or market shifts — without long-term commitments.",
     "html": """<p>In an evolving business landscape, the ability to scale your workforce quickly and compliantly is essential. We manage end-to-end recruitment, onboarding, training, payroll and workforce administration — ensuring a seamless experience for our clients.</p>
<p>For specialised needs, our Professional Staffing services give you access to project-based and interim specialists across mainstream and niche technologies.</p>
<h4>Industry focus</h4><ul class="ticks"><li>Process, Manufacturing and Mining</li><li>Pharmaceuticals and Healthcare</li><li>Energy (Renewable and Non-renewable)</li><li>Media, Entertainment and Services</li><li>Engineering, Telecom and Construction</li><li>Real Estate and Infrastructure</li></ul>"""},
    {"id": "executive-search", "title": "Executive Search", "sub": "Leaders who move your organisation forward.",
     "short": "Identify leaders who can drive your organisation forward through our targeted executive search services.",
     "html": """<p>Senior hires shape strategy, culture and results. Our targeted executive search identifies visionary leaders through discreet market mapping, direct approach and in-depth assessment — so you get leaders who fit your vision, not just the job description.</p>
<ul class="ticks"><li><b>Confidential search:</b> Discreet outreach to passive, high-calibre leaders.</li><li><b>Market mapping:</b> Clear view of available leadership talent and compensation.</li><li><b>Deep assessment:</b> Leadership, competency and culture-fit evaluation.</li><li><b>Seamless integration:</b> Offer management and onboarding support for a smooth start.</li></ul>"""},
    {"id": "campus-recruitment", "title": "Campus Recruitment", "sub": "Build your future workforce.",
     "short": "Engage fresh talent through campus hiring programmes, managed end-to-end by our expert team.",
     "html": """<p>Build your future workforce by engaging with fresh talent through campus hiring programmes, managed end-to-end by our expert team — from institute partnerships to assessments, interviews and offer roll-outs.</p>
<ul class="ticks"><li>Institute tie-ups and scheduling</li><li>Aptitude and technical assessments</li><li>Group discussions and interviews</li><li>Offer roll-out and joining follow-up</li></ul>"""},
]

OTHERS = [
    {"id": "training-and-skilling", "title": "Training & Skilling", "sub": "Reinvent your workforce, future-proof your business.",
     "short": "Customised training and skilling programmes that enhance employability, productivity and retention.",
     "html": """<p>In a world where technology is transforming industries at an unprecedented pace, the key to sustainable growth lies in equipping your workforce with the skills of tomorrow. We co-create, design and deliver tailored skilling solutions that align with your organisational needs and culture.</p>
<h4>Key differentiators</h4><ul class="ticks"><li><b>Learner-Centric:</b> Personalised, engaging and employability-focused training.</li><li><b>Industry-Specific Expertise:</b> Modules shaped by real-time talent market data.</li><li><b>Focus on Employability:</b> Future-proof capabilities that enhance organisational resilience.</li><li><b>Collaborative Co-Creation:</b> Solutions co-designed with you to match your objectives and culture.</li><li><b>Full Lifecycle Support:</b> Needs analysis, assessments, content creation, delivery and impact evaluation.</li></ul>
<h4>Areas of specialization</h4><ul class="ticks"><li><b>Digital and IT Skills:</b> Cloud computing, cybersecurity, data analytics, AI/ML and software development.</li><li><b>Leadership Development:</b> Managerial and executive coaching to build high-performing leaders.</li><li><b>Functional Skills:</b> Sales effectiveness, customer service excellence, HR and finance competencies.</li><li><b>Soft Skills:</b> Communication, critical thinking, problem-solving and adaptability.</li></ul>"""},
    {"id": "hr-consulting", "title": "HR & Business Consulting", "sub": "Strategy that turns people into performance.",
     "short": "Strategic HR and business consulting to optimise operations and drive growth.",
     "html": """<p>Strategic consulting services to optimise your business operations and drive growth — from workforce planning and organisation design to building high-performance teams.</p>
<ul class="ticks"><li><b>Strategic Planning:</b> Long-term business strategy development.</li><li><b>Team Development:</b> Building high-performance teams.</li><li><b>Growth Optimization:</b> Maximising business potential.</li></ul>"""},
]

CATS = [
    {"id": "recruitment", "title": "Recruitment", "tag": "Find the right people", "icon": "search",
     "banner": "banner-right-minds.webp", "crop": "find-hire-grow-crop.webp",
     "banner_alt": "The Right Minds, In the Right Roles — End-to-End Recruitment, Staffing & Talent Acquisition",
     "lead": "Find. Hire. Grow.",
     "intro": ["Find the right talent for your organisation through our structured recruitment process. We source, screen and shortlist candidates who match your requirements and align with your company culture — for permanent, contract, leadership and campus roles."],
     "short": "Permanent recruitment, contract staffing, executive search and campus hiring — the right people, matched to your culture.",
     "items": RECRUITMENT},
    {"id": "compliances", "title": "Compliances", "tag": "Stay compliant", "icon": "shield",
     "banner": "banner-potential.webp", "crop": "talent-opportunity-crop.webp",
     "banner_alt": "Unlocking Potential, Powering Future Success",
     "lead": DOCX["comp_intro"][0], "intro": DOCX["comp_intro"][1:],
     "short": "Statutory, factory, payroll, vendor and establishment compliance, audits and single window support.",
     "items": _docx_items(DOCX["comp"])},
    {"id": "payroll", "title": "Payroll", "tag": "Accurate payroll", "icon": "wallet",
     "banner": "banner-innovation.webp", "crop": "hero-growth-crop.webp",
     "banner_alt": "Powering Innovation, Driving Excellence",
     "lead": DOCX["pay_intro"][0], "intro": DOCX["pay_intro"][1:],
     "short": "Payroll outsourcing and customised payroll solutions for small, medium, large and enterprise businesses — plus global payroll.",
     "items": _docx_items(DOCX["pay"])},
    {"id": "others", "title": "Others", "tag": "Grow your people", "icon": "layers",
     "banner": "banner-stronger-teams.webp", "crop": "teams-tomorrow-crop.webp",
     "banner_alt": "Building Stronger Teams, Powering Future Growth",
     "lead": "Building stronger teams, powering future growth.",
     "intro": ["Beyond hiring, compliance and payroll, we help you develop your people and shape your HR strategy — through customised training programmes and practical HR and business consulting."],
     "short": "Training & skilling programmes and HR & business consulting to build stronger, future-ready teams.",
     "items": OTHERS},
]

# order as the client listed it: Recruitment | Payroll | Compliances | Others
CATS = [CATS[0], CATS[2], CATS[1], CATS[3]]
