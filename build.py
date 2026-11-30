#!/usr/bin/env python3
"""Builds the static pages of sonaia.com. Run: python3 build.py"""
from pathlib import Path

ROOT = Path(__file__).parent
FORM_KEY = "8eceb6b7-3dc3-4666-b84e-1563eb430782"  # Web3Forms public form key (info@sonaia.com)

def photo(pid, w, alt="", eager=False, cls=""):
    src = f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}&q=75"
    src2 = f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w * 2}&q=60"
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{src}" srcset="{src} 1x, {src2} 2x" alt="{alt}" {load}>'

P = {
    "hero": "photo-1714974528703-e5ad41abc259",
    "about": "photo-1714647212067-2fd0fa63ccf4",
    "home": "photo-1570129477492-45c003edd2be",
    "term": "photo-1685580388390-576100ae9ce3",
    "whole": "photo-1585813597616-63e881759e9d",
    "final": "photo-1758686253706-5d45c46112f0",
    "mortgage": "photo-1709787627975-9cb37bbeca60",
    "iul": "photo-1758691031749-607d43c14f63",
    "annuity": "photo-1508963493744-76fce69379c0",
    "process": "photo-1758691031730-640885ad19e5",
    "cta": "photo-1772310206808-28085225ac08",
    "contact": "photo-1758518729263-e26fb50db6bc",
}

def ic(name, sw="2"):
    paths = {
        "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
        "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
        "home": '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
        "trend": '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
        "sunrise": '<path d="M12 2v8"/><path d="m4.93 10.93 1.41 1.41"/><path d="M2 18h2"/><path d="M20 18h2"/><path d="m19.07 10.93-1.41 1.41"/><path d="M22 22H2"/><path d="m8 6 4-4 4 4"/><path d="M16 18a4 4 0 0 0-8 0"/>',
        "badge": '<path d="M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76Z"/><path d="m9 12 2 2 4-4"/>',
        "scale": '<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>',
        "wallet": '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
        "buoy": '<circle cx="12" cy="12" r="10"/><path d="m4.93 4.93 4.24 4.24"/><path d="m14.83 9.17 4.24-4.24"/><path d="m14.83 14.83 4.24 4.24"/><path d="m9.17 14.83-4.24 4.24"/><circle cx="12" cy="12" r="4"/>',
        "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
        "layers": '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
        "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
        "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
        "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
        "chev": '<path d="m6 9 6 6 6-6"/>',
        "lock": '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
        "check": '<polyline points="20 6 9 17 4 12"/>',
        "flag": '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" x2="4" y1="22" y2="15"/>',
        "briefcase": '<rect width="20" height="14" x="2" y="7" rx="2" ry="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
        "baby": '<path d="M9 12h.01"/><path d="M15 12h.01"/><path d="M10 16c.5.3 1.2.5 2 .5s1.5-.2 2-.5"/><path d="M19 6.3a9 9 0 0 1 1.8 3.9 2 2 0 0 1 0 3.6 9 9 0 0 1-17.6 0 2 2 0 0 1 0-3.6A9 9 0 0 1 12 3c2 0 3.5 1.1 3.5 2.5s-.9 2.5-2 2.5c-.8 0-1.5-.4-1.5-1"/>',
        "clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
        "menu": '<line x1="4" x2="20" y1="7" y2="7"/><line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="17" y2="17"/>',
    }
    cls = ' class="chev"' if name == "chev" else ""
    return f'<svg{cls} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'

SOLUTIONS = [
    ("term", "Term Life Insurance", "Affordable protection for the years your family depends on your income most.", "Term life insurance", "Affordable coverage for a set term"),
    ("whole", "Whole Life Insurance", "Lifelong coverage with level premiums and cash value that builds over time.", "Whole life insurance", "Lifelong coverage with cash value"),
    ("final", "Final Expense", "Simple policies that cover funeral costs and final bills, so loved ones are not left with the expense.", "Final expense", "Cover funeral costs and final bills"),
    ("mortgage", "Mortgage Protection", "Coverage designed to help your family keep the home if something happens to you.", "Mortgage protection", "Help your family keep the home"),
    ("iul", "Indexed Universal Life", "Permanent coverage with flexible premiums and cash value growth potential linked to a market index.", "Indexed universal life (IUL)", "Permanent coverage, index-linked growth"),
    ("annuity", "Annuities &amp; Retirement", "Options designed to help protect savings and create dependable income for retirement.", "Annuities / retirement", "Protect savings, create income"),
]

def quote_link(interest):
    from urllib.parse import quote
    return "/contact.html?interest=" + quote(interest)

def head(title, desc, path, extra=""):
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="https://sonaia.com/{path}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Sonaia">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="https://sonaia.com/{path}">
  <meta property="og:image" content="https://images.unsplash.com/{P["hero"]}?auto=format&fit=crop&w=1200&h=630&q=75">
  <meta name="theme-color" content="#0b2a52">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://images.unsplash.com">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@200;250;300;400;450;550;600;650;700;750;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/styles.css?v=3">{extra}
</head>
<body>
'''

def header(current=""):
    menu = "".join(
        f'<a href="{quote_link(sel)}"><strong>{t}</strong><span>{short}</span></a>'
        for key, t, _d, sel, short in SOLUTIONS
    )
    cur = lambda k: ' aria-current="page"' if current == k else ""
    return f'''<div class="utility">
  <div class="container">
    <div class="u-left"><span>Licensed insurance agency</span><span class="dot hide-sm"></span><span class="hide-sm">Agency NPN 22462878</span></div>
    <div class="u-right"><a class="hide-xs" href="mailto:info@sonaia.com">info@sonaia.com</a><span class="dot hide-xs"></span><a href="/contact.html">Contact us</a></div>
  </div>
</div>
<header class="site-header">
  <nav class="container nav" aria-label="Main">
    <a class="wordmark" href="/" aria-label="Sonaia home">SONAIA</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu">{ic("menu")}</button>
    <ul class="nav-links" id="nav-links">
      <li class="has-menu"><button type="button" aria-haspopup="true">Our Solutions {ic("chev")}</button><div class="menu">{menu}</div></li>
      <li><a href="/#about"{cur("about")}>About Us</a></li>
      <li><a href="/#how-it-works">How It Works</a></li>
      <li><a href="/contact.html"{cur("contact")}>Contact</a></li>
      <li class="nav-cta"><a class="btn btn-primary" href="/contact.html">Get a free quote</a></li>
    </ul>
  </nav>
</header>
'''

def footer():
    sol = "".join(f'<li><a href="{quote_link(sel)}">{t}</a></li>' for _k, t, _d, sel, _s in SOLUTIONS)
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div>
        <a class="wordmark" href="/" aria-label="Sonaia home">SONAIA</a>
        <p class="footer-about">Sonaia Life LLC is a licensed insurance agency helping families protect what matters most with life insurance, final expense, mortgage protection and retirement solutions.</p>
      </div>
      <div><h4>Solutions</h4><ul>{sol}</ul></div>
      <div><h4>Company</h4><ul><li><a href="/#about">About us</a></li><li><a href="/#how-it-works">How it works</a></li><li><a href="/#who-we-serve">Who we serve</a></li><li><a href="/contact.html">Contact</a></li></ul></div>
      <div><h4>Legal</h4><ul><li><a href="/privacy.html">Privacy Policy</a></li><li><a href="/terms.html">Terms &amp; Conditions</a></li></ul></div>
      <div class="footer-contact"><h4>Get in touch</h4><ul><li><a href="mailto:info@sonaia.com">info@sonaia.com</a></li><li>Agency NPN 22462878</li></ul><a class="btn btn-primary" href="/contact.html">Get a free quote</a></div>
    </div>
    <div class="footer-bottom">
      <p class="footer-links"><span>&copy; <span data-year>2026</span> Sonaia Life LLC. All rights reserved.</span><span class="sep">|</span><span>Agency NPN 22462878</span><span class="sep">|</span><a href="/privacy.html">Privacy Policy</a><span class="sep">|</span><a href="/terms.html">Terms &amp; Conditions</a></p>
      <p>Insurance products are offered through licensed insurance agents. Products, features and availability vary by state and by carrier. Annuities and indexed life insurance are not bank deposits and are not FDIC insured. The information on this website is for general informational purposes only and is not an offer to sell insurance or a guarantee of coverage.</p>
    </div>
  </div>
</footer>
<script src="/assets/main.js?v=2" defer></script>
</body>
</html>
'''

# ---------------- Home ----------------
def home():
    sols = "".join(f'''
        <a class="sol reveal" href="{quote_link(sel)}">
          {photo(P[key], 800, alt="")}
          <div class="sol-body"><h3>{t}</h3><p>{d}</p><span class="more">Get a quote {ic("arrow", "2.4")}</span></div>
        </a>''' for key, t, d, sel, _s in SOLUTIONS)
    ld = '''
  <script type="application/ld+json">{"@context":"https://schema.org","@type":"InsuranceAgency","name":"Sonaia Life LLC","alternateName":"Sonaia","url":"https://sonaia.com/","email":"info@sonaia.com","description":"Licensed insurance agency offering life insurance, final expense, mortgage protection, indexed universal life and annuities."}</script>'''
    body = f'''<main>
  <section class="hero">
    <div class="hero-media">{photo(P["hero"], 1920, alt="", eager=True)}</div>
    <div class="container">
      <div class="hero-copy">
        <span class="eyebrow">Life &middot; Final Expense &middot; Mortgage Protection &middot; Retirement</span>
        <h1>Protecting what matters <strong>at every stage of life.</strong></h1>
        <p class="lead">Sonaia is a licensed insurance agency that helps families compare coverage from multiple carriers and choose protection that fits their goals and their budget.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="/contact.html">Get a free quote {ic("arrow")}</a>
          <a class="btn btn-ghost" href="#solutions">Explore our solutions</a>
        </div>
      </div>
    </div>
  </section>

  <section class="quicklinks">
    <div class="container">
      <div class="quicklinks-grid">
        <a class="ql" href="{quote_link("Term life insurance")}"><span class="ql-icon">{ic("shield")}</span><span class="ql-text"><strong>Life Insurance</strong><span>Term, whole and indexed life</span></span></a>
        <a class="ql" href="{quote_link("Final expense")}"><span class="ql-icon">{ic("heart")}</span><span class="ql-text"><strong>Final Expense</strong><span>Cover final costs with dignity</span></span></a>
        <a class="ql" href="{quote_link("Mortgage protection")}"><span class="ql-icon">{ic("home")}</span><span class="ql-text"><strong>Mortgage Protection</strong><span>Keep your family in the home</span></span></a>
        <a class="ql" href="{quote_link("Annuities / retirement")}"><span class="ql-icon">{ic("sunrise")}</span><span class="ql-text"><strong>Retirement</strong><span>Annuities and lifetime income</span></span></a>
      </div>
    </div>
  </section>

  <section class="statement" id="about">
    <div class="container reveal">
      <span class="eyebrow">About Sonaia</span>
      <h2>A trusted partner in <strong>protecting families</strong></h2>
      <p>Sonaia Life LLC is a licensed insurance agency built on one idea: every family deserves clear advice and coverage they can count on. Our agents take the time to understand your goals, compare options from multiple insurance carriers and guide you from your first question to a policy in place.</p>
    </div>
  </section>

  <section>
    <div class="split-row">
      <div class="split-media">{photo(P["about"], 1200, alt="A Sonaia agent reviewing coverage options with clients at home")}</div>
      <div class="split-panel grad-teal">
        <div class="inner reveal">
          <div class="kicker">Committed to every client</div>
          <div class="big-num"><span class="ic">{ic("wallet")}</span><strong>$0</strong></div>
          <div class="num-label">Cost for a personal coverage review</div>
          <p>Every conversation starts with listening. We review what you have today, explain what may be missing and show you options side by side, with no cost and no obligation.</p>
          <a class="btn btn-light" href="/contact.html">Schedule your review</a>
        </div>
      </div>
    </div>
    <div class="split-row reverse">
      <div class="split-panel grad-navy">
        <div class="inner reveal">
          <div class="kicker">Solutions under one roof</div>
          <div class="big-num"><span class="ic">{ic("layers")}</span><strong>6</strong></div>
          <div class="num-label">Coverage solutions for every stage of life</div>
          <p>From term and whole life to final expense, mortgage protection, indexed universal life and annuities, Sonaia brings the protection families need together in one place, with one team that knows your plan.</p>
          <a class="btn btn-light" href="#solutions">See our solutions</a>
        </div>
      </div>
      <div class="split-media">{photo(P["home"], 1200, alt="A family home on a sunny day")}</div>
    </div>
  </section>

  <section class="section" id="solutions">
    <div class="container">
      <div class="section-head center reveal">
        <span class="eyebrow">Our Solutions</span>
        <h2>Coverage built around <strong>your life</strong></h2>
        <p>Whether you are starting a family, paying off a home or planning for retirement, we help you find the right protection.</p>
      </div>
      <div class="solutions-grid">{sols}
      </div>
    </div>
  </section>

  <section class="section section-soft">
    <div class="container">
      <div class="section-head center reveal">
        <span class="eyebrow">The Sonaia Standard</span>
        <h2>What every client can <strong>count on</strong></h2>
      </div>
      <div class="commit-grid reveal">
        <div class="commit"><div class="ic">{ic("badge", "1.8")}</div><h3>Licensed professionals</h3><p>Guidance from licensed insurance agents who know the products and the process.</p></div>
        <div class="commit"><div class="ic">{ic("scale", "1.8")}</div><h3>Multiple carriers compared</h3><p>We shop options from multiple insurance carriers, so you can compare before you choose.</p></div>
        <div class="commit"><div class="ic">{ic("wallet", "1.8")}</div><h3>No-cost reviews</h3><p>Your consultation and coverage review are free, with no pressure and no obligation.</p></div>
        <div class="commit"><div class="ic">{ic("buoy", "1.8")}</div><h3>Ongoing support</h3><p>Help with questions, beneficiary updates and policy changes long after you buy.</p></div>
      </div>
    </div>
  </section>

  <section class="section" id="how-it-works">
    <div class="container process">
      <div class="process-media reveal">
        {photo(P["process"], 1000, alt="A couple reviewing their coverage options together")}
        <div class="badge"><span class="ic">{ic("check", "2.6")}</span><span><strong>Simple, guided and personal</strong>A licensed agent walks you through every step.</span></div>
      </div>
      <div>
        <div class="section-head reveal" style="margin-bottom:44px">
          <span class="eyebrow">How It Works</span>
          <h2>Clear coverage in <strong>three simple steps</strong></h2>
        </div>
        <ol class="steps">
          <li class="reveal"><span class="n">01</span><div><h3>Tell us about you</h3><p>Share a few details about your family, your goals and your budget by phone or through our online form.</p></div></li>
          <li class="reveal"><span class="n">02</span><div><h3>Compare your options</h3><p>Your agent reviews plans from multiple carriers and explains the differences in plain language.</p></div></li>
          <li class="reveal"><span class="n">03</span><div><h3>Get protected</h3><p>Choose the plan that fits. We handle the application and stay with you after your policy is in place.</p></div></li>
        </ol>
        <a class="btn btn-navy reveal" href="/contact.html" style="margin-top:36px">Start your free review {ic("arrow")}</a>
      </div>
    </div>
  </section>

  <section class="audience" id="who-we-serve">
    <div class="container">
      <div class="reveal">
        <span class="eyebrow">Who We Serve</span>
        <h2>Protection for <strong>every chapter</strong></h2>
        <p>Every family is different. Our agents work with people at every stage of life to build coverage around what matters most to them.</p>
      </div>
      <div class="aud-grid reveal">
        <div class="aud">{ic("baby", "1.8")}<strong>Young families</strong><span>Income protection while children grow</span></div>
        <div class="aud">{ic("home", "1.8")}<strong>Homeowners</strong><span>Keep the home if the unexpected happens</span></div>
        <div class="aud">{ic("trend", "1.8")}<strong>Pre-retirees</strong><span>Grow and protect savings</span></div>
        <div class="aud">{ic("sunrise", "1.8")}<strong>Retirees</strong><span>Dependable income and final expense</span></div>
        <div class="aud">{ic("flag", "1.8")}<strong>Veterans</strong><span>Coverage that honors your service</span></div>
        <div class="aud">{ic("briefcase", "1.8")}<strong>Business owners</strong><span>Protect your family and your business</span></div>
      </div>
    </div>
  </section>

  <section class="cta-banner">
    {photo(P["cta"], 1920, alt="")}
    <div class="container">
      <div class="reveal">
        <h2>Talk to a licensed agent <strong>today.</strong></h2>
        <p>Get a free, no-obligation coverage review. Tell us what you need and an agent will reach out to you.</p>
      </div>
      <div class="cta-actions reveal">
        <a class="btn btn-primary" href="/contact.html">Get a free quote</a>
        <a class="btn btn-ghost" href="mailto:info@sonaia.com">Email us</a>
      </div>
    </div>
  </section>
</main>
'''
    return head("Sonaia | Life Insurance, Final Expense, Mortgage Protection &amp; Retirement",
                "Sonaia Life LLC is a licensed insurance agency helping families compare life insurance, final expense, mortgage protection and retirement coverage from multiple carriers.",
                "", ld) + header() + body + footer()

# ---------------- Contact ----------------
STATES = ["Alabama","Alaska","Arizona","Arkansas","California","Colorado","Connecticut","Delaware","District of Columbia","Florida","Georgia","Hawaii","Idaho","Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana","Maine","Maryland","Massachusetts","Michigan","Minnesota","Mississippi","Missouri","Montana","Nebraska","Nevada","New Hampshire","New Jersey","New Mexico","New York","North Carolina","North Dakota","Ohio","Oklahoma","Oregon","Pennsylvania","Rhode Island","South Carolina","South Dakota","Tennessee","Texas","Utah","Vermont","Virginia","Washington","West Virginia","Wisconsin","Wyoming"]

def contact():
    states = "\n".join(f"                  <option>{s}</option>" for s in STATES)
    interests = "\n".join(f"                  <option>{sel}</option>" for _k, _t, _d, sel, _s in SOLUTIONS) + "\n                  <option>Not sure yet</option>"
    body = f'''<main>
  <section class="page-hero">
    {photo(P["contact"], 1920, alt="", eager=True)}
    <div class="container">
      <span class="eyebrow">Contact Us</span>
      <h1>Let&rsquo;s talk about <strong>your coverage</strong></h1>
      <p>Tell us a little about what you are looking for and a licensed agent will reach out to you. There is no cost and no obligation.</p>
    </div>
  </section>

  <section class="contact-wrap">
    <div class="container contact-grid">
      <div class="panel">
        <div id="form-area">
          <h2>Request a free quote</h2>
          <p class="sub">It only takes a minute. Fields marked optional can be left blank.</p>
          <form id="contact-form" novalidate>
            <input type="hidden" name="access_key" value="{FORM_KEY}">
            <input type="hidden" name="from_name" value="Sonaia Website">
            <!-- Bot traps: hidden from people, bots fill them in -->
            <input type="checkbox" name="botcheck" class="hp-field" tabindex="-1" autocomplete="off" aria-hidden="true">
            <div class="hp-field" aria-hidden="true"><label for="website">Leave this field empty</label><input type="text" id="website" name="website" tabindex="-1" autocomplete="off"></div>
            <div class="form-grid">
              <div class="field"><label for="first_name">First name</label><input id="first_name" name="first_name" type="text" autocomplete="given-name" required maxlength="60"></div>
              <div class="field"><label for="last_name">Last name</label><input id="last_name" name="last_name" type="text" autocomplete="family-name" required maxlength="60"></div>
              <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required maxlength="120"></div>
              <div class="field"><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel" required inputmode="tel" pattern="[0-9()+.\\-\\s]{{10,20}}" maxlength="20"></div>
              <div class="field"><label for="state">State</label>
                <select id="state" name="state" required autocomplete="address-level1">
                  <option value="">Select your state</option>
{states}
                </select></div>
              <div class="field"><label for="interest">I&rsquo;m interested in</label>
                <select id="interest" name="interest" required>
                  <option value="">Choose a coverage type</option>
{interests}
                </select></div>
              <div class="field full"><label for="best_time">Best time to reach you <span class="opt">(optional)</span></label>
                <select id="best_time" name="best_time"><option value="">Any time</option><option>Morning</option><option>Afternoon</option><option>Evening</option></select></div>
              <div class="field full"><label for="message">How can we help? <span class="opt">(optional)</span></label><textarea id="message" name="message" maxlength="2000" placeholder="Tell us about your family, your goals or any questions you have."></textarea></div>
              <div class="field full"><label class="consent"><input type="checkbox" name="consent" value="Yes" required><span>I agree that Sonaia may contact me by phone, text or email at the information above about my request. Consent is not a condition of purchase. Message and data rates may apply. See our <a href="/privacy.html" target="_blank" rel="noopener">Privacy Policy</a> and <a href="/terms.html" target="_blank" rel="noopener">Terms</a>.</span></label></div>
              <div class="field full captcha-row"><div class="h-captcha" data-captcha="true"></div></div>
            </div>
            <div class="form-actions">
              <button class="btn btn-primary" type="submit" id="submit-btn"><span>Send my request</span>{ic("arrow")}</button>
              <span class="form-secure">{ic("lock")} Secure, spam-protected form</span>
            </div>
            <div class="form-status" id="form-status" role="alert" aria-live="polite"></div>
          </form>
        </div>
        <div class="success-state" id="success-state" tabindex="-1">
          <div class="badge">{ic("check", "2.4")}</div>
          <h2>Thank you, we got it.</h2>
          <p>Your request is on its way to our team. A licensed agent will reach out to you soon.</p>
          <a class="btn btn-navy" href="/">Back to home</a>
        </div>
      </div>
      <div>
        <div class="panel side-card dark">
          <h3>Get in touch</h3>
          <div class="info-row"><div class="ic">{ic("mail")}</div><div><strong>Email</strong><a href="mailto:info@sonaia.com">info@sonaia.com</a></div></div>
          <div class="info-row"><div class="ic">{ic("badge")}</div><div><strong>Licensed agency</strong><span>Sonaia Life LLC &middot; Agency NPN 22462878</span></div></div>
        </div>
        <div class="panel side-card">
          <h3>What happens next</h3>
          <ol class="mini-steps">
            <li><b>1</b><div><strong>We review your request</strong>So the agent who calls already knows what you need.</div></li>
            <li><b>2</b><div><strong>An agent reaches out</strong>At the time that works best for you.</div></li>
            <li><b>3</b><div><strong>You compare your options</strong>With no pressure and no obligation to buy.</div></li>
          </ol>
        </div>
      </div>
    </div>
  </section>
</main>
'''
    extra = '\n  <script src="https://web3forms.com/client/script.js" async defer></script>'
    return head("Contact Sonaia | Get a Free Insurance Quote",
                "Contact Sonaia for a free, no-obligation insurance quote. A licensed agent will help you compare life insurance, final expense, mortgage protection and retirement options.",
                "contact.html", extra) + header("contact") + body + footer()

# ---------------- Legal ----------------
def legal(fname, title, h1, desc):
    content = (ROOT / "_legal" / fname).read_text()
    body = f'''<main>
  <section class="page-hero compact">
    <div class="container">
      <span class="eyebrow">Legal</span>
      <h1>{h1}</h1>
      <p class="updated">Effective November 30, 2026</p>
    </div>
  </section>
  <section class="legal">
    <div class="container">
{content}
    </div>
  </section>
</main>
'''
    return head(f"{title} | Sonaia", desc, fname) + header() + body + footer()

if __name__ == "__main__":
    (ROOT / "index.html").write_text(home())
    (ROOT / "contact.html").write_text(contact())
    (ROOT / "privacy.html").write_text(legal("privacy.html", "Privacy Policy", "Privacy Policy", "How Sonaia Life LLC collects, uses and protects information submitted through sonaia.com."))
    (ROOT / "terms.html").write_text(legal("terms.html", "Terms &amp; Conditions", "Terms &amp; Conditions", "Terms and conditions for using sonaia.com, operated by Sonaia Life LLC."))
    print("built: index.html contact.html privacy.html terms.html")
