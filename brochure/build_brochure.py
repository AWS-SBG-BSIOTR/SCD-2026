"""Generator & PDF compiler for AWS Student Community Day Pune 2026 Sponsorship Brochure.
Generates:
  1) brochure/sponsorship-brochure.html  (fully editable 23-page 1:1 square HTML/CSS/SVG source)
  2) public/assets/sponsorship-deck.pdf  (high-resolution print-ready PDF via headless Edge/Chrome)
"""

import os
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent
sys.path.insert(0, str(BASE_DIR))

from illustrations import (
    load_asset_data_uri,
    make_qr_svg,
    svg_audience_network,
    svg_cover_art,
    svg_event_flow,
    svg_event_overview,
    svg_our_reach,
    svg_past_events,
    svg_pillar_icon,
    svg_speakers_podium,
    svg_tiers_bridge,
    svg_venue_map,
    svg_who_are_we,
    svg_who_mini,
    svg_why_sponsor_hero,
)


def build_html() -> str:
    public_dir = ROOT_DIR / "public"
    sbg_logo = load_asset_data_uri(str(public_dir / "assets" / "aws-sbg-logo.svg"), "image/svg+xml")
    bsiotr_logo = load_asset_data_uri(str(public_dir / "assets" / "jspm-bsiotr-logo.png"), "image/png")
    aws_logo = load_asset_data_uri(str(public_dir / "logos" / "aws-full.svg"), "image/svg+xml")
    ug_pune_logo = load_asset_data_uri(str(public_dir / "logos" / "aws-ug-pune.png"), "image/png")

    qr_website = make_qr_svg("https://www.awsscdpune2026.in/", fg="#010101", bg="#ECE6D8")
    qr_email = make_qr_svg(
        "mailto:awssbgbsiotr@gmail.com?subject=Sponsorship%20Inquiry%20-%20AWS%20SCD%20Pune%202026",
        fg="#010101",
        bg="#ECE6D8",
    )

    def folio(page_num: int, section_label: str, dark: bool = False) -> str:
        cls = "page-folio folio-dark" if dark else "page-folio"
        return f"""
        <footer class="{cls}">
          <span>AWS SCD PUNE 2026 // AWS SBG BSIOTR</span>
          <span class="folio-mid">{section_label}</span>
          <span class="folio-num">P.{page_num:02d} / 23</span>
        </footer>"""

    def topbar(tag: str, right_tag: str = "27 DEC 2026 // WAGHOLI, PUNE", dark: bool = False) -> str:
        cls = "page-topbar topbar-dark" if dark else "page-topbar"
        return f"""
        <header class="{cls}">
          <div class="tb-left">
            <img src="{sbg_logo}" alt="AWS SBG" class="tb-logo"/>
            <span>{tag}</span>
          </div>
          <div class="tb-right">{right_tag}</div>
        </header>"""

    def photo_slot(label: str, ratio_note: str = "ADD PHOTOGRAPH", dark: bool = False, tall: bool = False) -> str:
        cls = "photo-slot"
        if dark:
            cls += " photo-slot-dark"
        if tall:
            cls += " photo-slot-tall"
        return f"""
        <div class="{cls}">
          <div class="slot-corner slot-tl"></div>
          <div class="slot-corner slot-br"></div>
          <span class="slot-tag">[{ratio_note}]</span>
          <strong class="slot-title">{label}</strong>
          <span class="slot-hint">Replace with official high-res image</span>
        </div>"""

    # Reusable mini browser nav for pages 14 & 15
    def browser_sidebar(active: int) -> str:
        c1 = "mb-win is-active" if active == 1 else "mb-win"
        c2 = "mb-win is-active" if active == 2 else "mb-win"
        return f"""
        <div class="browser-nav-rail">
          <div class="{c1}">
            <div class="mb-bar"><span></span><span></span><i>01</i></div>
            <div class="mb-body"><strong>EVENT SPEAKERS</strong><small>Keynote &amp; Tech Lineup</small></div>
          </div>
          <div class="rail-connector"></div>
          <div class="{c2}">
            <div class="mb-bar"><span></span><span></span><i>02</i></div>
            <div class="mb-body"><strong>AUDIENCE DEMOGRAPHICS</strong><small>300+ Student Builders</small></div>
          </div>
        </div>"""

    pages_html = []

    # -------------------------------------------------------------------------
    # PAGE 01 — COVER PAGE
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-cover" id="page-01">
      <div class="cover-grid">
        <div class="cover-left">
          <div class="cover-top-strip">
            <div class="brand-lockup">
              <img src="{sbg_logo}" alt="AWS SBG Logo" class="cover-sbg-icon"/>
              <div>
                <div class="mono-xs text-orange">OFFICIAL PROSPECTUS</div>
                <div class="brand-org">AWS STUDENT BUILDER GROUP · BSIOTR</div>
              </div>
            </div>
            <span class="edition-pill">EDITION // 2026</span>
          </div>

          <div class="cover-title-wrap">
            <div class="cover-kicker">[SPONSORSHIP PROPOSAL // PUNE EDITION]</div>
            <h1 class="cover-headline">
              AWS<br/>
              STUDENT<br/>
              COMMUNITY<br/>
              DAY <span class="text-vermilion">2026</span>
            </h1>
            <p class="cover-sub">
              Where Pune's next wave of student builders, cloud architects, and technology partners converge for a full-day engineering summit.
            </p>
          </div>

          <div class="cover-meta-box">
            <div class="cm-row">
              <span class="cm-lbl">DATE</span>
              <strong class="cm-val">27 DECEMBER 2026 · 08:00 AM – 05:00 PM IST</strong>
            </div>
            <div class="cm-row">
              <span class="cm-lbl">VENUE</span>
              <strong class="cm-val">SEASONS 24 BANQUET &amp; CONVENTIONS, WAGHOLI, PUNE</strong>
            </div>
            <div class="cm-row">
              <span class="cm-lbl">WEB</span>
              <strong class="cm-val text-orange">HTTPS://WWW.AWSSCDPUNE2026.IN/</strong>
            </div>
          </div>

          <div class="cover-partners-bar">
            <div class="cp-item">
              <span class="cp-lbl">HOST INSTITUTION</span>
              <div class="cp-logo-box"><img src="{bsiotr_logo}" alt="JSPM BSIOTR"/><span>JSPM's BSIOTR</span></div>
            </div>
            <div class="cp-item">
              <span class="cp-lbl">COMMUNITY PARTNER</span>
              <div class="cp-logo-box"><img src="{ug_pune_logo}" alt="AWS UG Pune"/><span>AWS UG Pune</span></div>
            </div>
            <div class="cp-item">
              <span class="cp-lbl">CLOUD ECOSYSTEM</span>
              <div class="cp-logo-box cp-aws"><img src="{aws_logo}" alt="AWS"/></div>
            </div>
          </div>
        </div>

        <div class="cover-right">
          {svg_cover_art()}
        </div>
      </div>
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 02 — INDEX / TABLE OF CONTENTS
    # -------------------------------------------------------------------------
    toc_items = [
        ("01", "WHO ARE WE?", "AWS Student Builder Group BSIOTR, vision, mission & builder ethos", "P.03 – 04"),
        ("02", "OUR REACH", "Community scale, event capacity & digital presence matrix", "P.05 – 06"),
        ("03", "PAST EVENTS", "Bootcamps, hands-on labs, GenAI & career initiatives", "P.07 – 10"),
        ("04", "EVENT OVERVIEW", "Conference vision, venue radar, domains, speakers & audience", "P.11 – 15"),
        ("05", "EVENT FLOW", "08:00 AM – 05:00 PM IST roadmap & sponsor touchpoints", "P.16 – 17"),
        ("06", "SPONSORSHIP TIERS", "Platinum, Gold, Silver packages & comparison matrix", "P.18 – 21"),
        ("07", "WHY SPONSOR US?", "Strategic visibility, talent pipeline & CSR impact", "P.22"),
        ("08", "CONTACT US", "Organizing leads, QR codes & partnership onboarding", "P.23"),
    ]
    toc_rows = "".join(
        f"""
        <div class="toc-row">
          <span class="toc-num">{num}</span>
          <div class="toc-main">
            <strong>{title}</strong>
            <span>{desc}</span>
          </div>
          <span class="toc-pg">{pg}</span>
        </div>"""
        for num, title, desc, pg in toc_items
    )
    pages_html.append(f"""
    <section class="page page-cream" id="page-02">
      {topbar("[00] // TABLE OF CONTENTS", "PROSPECTUS STRUCTURE")}
      <div class="toc-layout">
        <div class="toc-left">
          <div class="eyebrow-tag">NAVIGATION INDEX</div>
          <h2 class="section-h2">PROSPECTUS<br/>ROADMAP.</h2>
          <div class="toc-list">
            {toc_rows}
          </div>
        </div>
        <div class="toc-right">
          <div class="browser-card">
            <div class="browser-chrome">
              <div class="bc-dots"><i></i><i></i><i></i></div>
              <span class="bc-url">https://www.awsscdpune2026.in</span>
            </div>
            <div class="browser-preview-body">
              <div class="bp-stat-grid">
                <div><strong>300+</strong><span>BUILDERS</span></div>
                <div><strong>7+</strong><span>SPEAKERS</span></div>
                <div><strong>8+ HRS</strong><span>IMMERSION</span></div>
              </div>
              <div class="bp-tagline">
                FROM LOCALHOST TO GLOBAL CLOUD INTELLIGENCE.
              </div>
              <div class="bp-meta">27 DEC 2026 · SEASONS 24 · WAGHOLI, PUNE</div>
            </div>
          </div>
          {photo_slot("BSIOTR COMMUNITY ASSEMBLY", "FEATURE PHOTOGRAPH", tall=True)}
        </div>
      </div>
      {folio(2, "TABLE OF CONTENTS")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 03 — SECTION DIVIDER 01: WHO ARE WE?
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-divider-split" id="page-03">
      <div class="div-split-grid">
        <div class="div-rail-dark">
          <div class="div-rail-top">
            <img src="{sbg_logo}" alt="AWS SBG" class="div-sbg-logo"/>
            <span class="div-badge-orange">SECTION 01</span>
          </div>
          <div class="div-title-block">
            <div class="div-num-giant">01</div>
            <h2 class="div-h2-white">WHO<br/>ARE<br/>WE?</h2>
            <p class="div-lead">
              AWS Student Builder Group at JSPM's BSIOTR — cultivating Pune's student-driven cloud engineering culture.
            </p>
          </div>
          <div class="div-rail-foot">
            <span>JSPM'S BHIVARABAI SAWANT INSTITUTE OF TECHNOLOGY &amp; RESEARCH</span>
          </div>
        </div>
        <div class="div-art-pane">
          {svg_who_are_we()}
        </div>
      </div>
      {folio(3, "SECTION 01 // WHO ARE WE?", dark=False)}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 04 — WHO ARE WE? (CONTENT)
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-beige" id="page-04">
      {topbar("[01] // WHO ARE WE?", "AWS STUDENT BUILDER GROUP BSIOTR")}
      <div class="p04-grid">
        <div class="p04-intro">
          <div class="eyebrow-tag">IDENTITY &amp; ORIGIN</div>
          <h2 class="section-h2-sm">EMPOWERING THE NEXT GENERATION OF CLOUD BUILDERS.</h2>
          <p class="lead-para">
            <strong>AWS Student Builder Group at JSPM's BSIOTR (AWS SBG BSIOTR)</strong> is an official student-driven cloud community in Wagholi, Pune — evolved from the AWS student community lineage to equip engineering students with practical cloud computing skills, real-world architecture exposure, and direct mentorship alongside <strong>AWS User Group Pune</strong>.
          </p>
        </div>

        <div class="p04-pillars">
          <div class="pillar-col">
            <span class="pillar-idx">01 // VISION</span>
            <h3>BUILD BEYOND THEORY</h3>
            <p>Bridge academic foundations with production AWS architectures so every student can design, deploy, and scale cloud-native systems with confidence.</p>
          </div>
          <div class="pillar-col">
            <span class="pillar-idx">02 // MISSION</span>
            <h3>PEER-LED MASTERY</h3>
            <p>Deliver accessible, hands-on workshops, study jams, architecture talks, and certification pathways across Meetup, LinkedIn, and campus labs.</p>
          </div>
          <div class="pillar-col">
            <span class="pillar-idx">03 // OBJECTIVES</span>
            <h3>INDUSTRY READINESS</h3>
            <p>Connect aspiring builders in Cloud, GenAI, DevOps, and Security directly with AWS leaders, practitioners, and recruiting technology organizations.</p>
          </div>
        </div>

        <div class="p04-ethos-strip">
          <span>CORE ETHOS //</span>
          <strong>&ldquo;FROM LOCALHOST TO GLOBAL CLOUD INTELLIGENCE — BUILT BY STUDENTS, BACKED BY PRACTITIONERS.&rdquo;</strong>
        </div>

        <div class="p04-bottom">
          <div class="p04-art-box">
            {svg_who_mini()}
            <div class="logo-strip-box">
              <div class="lsb-item"><img src="{sbg_logo}" alt="AWS SBG"/><span>AWS SBG BSIOTR</span></div>
              <div class="lsb-item"><img src="{bsiotr_logo}" alt="JSPM BSIOTR"/><span>JSPM's BSIOTR</span></div>
              <div class="lsb-item"><img src="{ug_pune_logo}" alt="AWS UG Pune"/><span>AWS UG Pune</span></div>
            </div>
          </div>
          <div class="p04-photo-box">
            {photo_slot("AWS SBG BSIOTR CORE TEAM / CAMPUS", "OFFICIAL GROUP PHOTO")}
          </div>
        </div>
      </div>
      {folio(4, "WHO ARE WE?")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 05 — SECTION DIVIDER 02: OUR REACH
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-dark" id="page-05">
      <div class="div-split-grid">
        <div class="div-rail-cream">
          <div class="div-rail-top">
            <span class="div-badge-black">SECTION 02</span>
            <span class="mono-xs">PUNE &amp; BEYOND</span>
          </div>
          <div class="div-title-block">
            <div class="div-num-giant text-vermilion">02</div>
            <h2 class="div-h2-black">OUR<br/>REACH</h2>
            <p class="div-lead-dark">
              Connected builders, campus outreach partners, and multi-channel digital engagement powering AWS Student Community Day Pune 2026.
            </p>
          </div>
          <div class="div-rail-foot-dark">
            <span>ECOSYSTEM TOPOLOGY // MEETUP · LINKEDIN · INSTAGRAM</span>
          </div>
        </div>
        <div class="div-art-pane-dark">
          {svg_our_reach()}
        </div>
      </div>
      {folio(5, "SECTION 02 // OUR REACH", dark=True)}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 06 — OUR REACH (DATA & BROWSER DASHBOARD)
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-cream" id="page-06">
      {topbar("[02] // OUR REACH", "CONFERENCE SCALE & COMMUNITY CHANNELS")}
      <div class="p06-wrap">
        <div class="browser-card browser-full">
          <div class="browser-chrome">
            <div class="bc-dots"><i></i><i></i><i></i></div>
            <span class="bc-url">GET https://www.awsscdpune2026.in/telemetry // VERIFIED &amp; AUDIT SLOTS</span>
            <span class="bc-pill">LIVE EVENT TARGET</span>
          </div>

          <div class="p06-dash-body">
            <!-- Verified Conference Scale -->
            <div class="p06-subhdr">
              <span>01 // VERIFIED CONFERENCE CAPACITY &amp; IMPACT (AWSSCDPUNE2026.IN)</span>
              <span class="verified-chip">[VERIFIED ON SITE]</span>
            </div>
            <div class="kpi-strip-4">
              <div class="kpi-block kpi-accent">
                <div class="kpi-val">300+</div>
                <div class="kpi-lbl">EXPECTED STUDENT BUILDERS</div>
                <div class="kpi-sub">Seasons 24 In-Person Capacity</div>
              </div>
              <div class="kpi-block">
                <div class="kpi-val">7+</div>
                <div class="kpi-lbl">KEYNOTES &amp; TECH TALKS</div>
                <div class="kpi-sub">Plus Live Community Panel</div>
              </div>
              <div class="kpi-block">
                <div class="kpi-val">8+ HRS</div>
                <div class="kpi-lbl">CONTINUOUS IMMERSION</div>
                <div class="kpi-sub">08:00 AM – 05:00 PM IST</div>
              </div>
              <div class="kpi-block">
                <div class="kpi-val">5+</div>
                <div class="kpi-lbl">CORE CLOUD DOMAINS</div>
                <div class="kpi-sub">Cloud · GenAI · DevOps · Sec</div>
              </div>
            </div>

            <!-- Pipeline Topology Strip -->
            <div class="p06-subhdr mt-sm">
              <span>02 // SPONSOR AMPLIFICATION PIPELINE</span>
              <span class="verified-chip">[MULTI-CHANNEL FLOW]</span>
            </div>
            <div class="reach-pipeline">
              <div class="rp-node"><span>STAGE 01</span><strong>CAMPUS OUTREACH</strong><small>BSIOTR &amp; Pune Tech Clubs</small></div>
              <div class="rp-arrow">→</div>
              <div class="rp-node"><span>STAGE 02</span><strong>DIGITAL CHANNELS</strong><small>Meetup · LinkedIn · Instagram</small></div>
              <div class="rp-arrow">→</div>
              <div class="rp-node"><span>STAGE 03</span><strong>EVENT FLOOR</strong><small>300+ Verified KonfHub Delegates</small></div>
              <div class="rp-arrow">→</div>
              <div class="rp-node rp-node-accent"><span>STAGE 04</span><strong>POST-EVENT</strong><small>Credly · Recaps · Talent Funnel</small></div>
            </div>

            <!-- Editable BSIOTR Digital Channel Metrics -->
            <div class="p06-subhdr mt-sm">
              <span>03 // AWS SBG BSIOTR DIGITAL &amp; COMMUNITY REACH</span>
              <span class="verify-chip">[UPDATE WITH VERIFIED NUMBERS BEFORE PRINT]</span>
            </div>
            <div class="reach-channels-grid">
              <div class="rc-card">
                <div class="rc-top"><span class="rc-plat">MEETUP</span><span class="rc-tag">CREDLY LINKED</span></div>
                <div class="rc-num">[VERIFY]</div>
                <div class="rc-handle">meetup.com/aws-sbg-at-jspm-bsiotr-pune</div>
                <div class="rc-bar"><i style="width:82%; background:#FD0B03;"></i></div>
              </div>
              <div class="rc-card">
                <div class="rc-top"><span class="rc-plat">LINKEDIN</span><span class="rc-tag">PROFESSIONAL</span></div>
                <div class="rc-num">[VERIFY]</div>
                <div class="rc-handle">/company/aws-student-builder-group-at-bsiotr</div>
                <div class="rc-bar"><i style="width:68%; background:#010101;"></i></div>
              </div>
              <div class="rc-card">
                <div class="rc-top"><span class="rc-plat">INSTAGRAM</span><span class="rc-tag">CAMPUS BUZZ</span></div>
                <div class="rc-num">[VERIFY]</div>
                <div class="rc-handle">@awssbg.bsiotr</div>
                <div class="rc-bar"><i style="width:74%; background:#FF9900;"></i></div>
              </div>
              <div class="rc-card">
                <div class="rc-top"><span class="rc-plat">ACTIVE MEMBERS</span><span class="rc-tag">ALL PLATFORMS</span></div>
                <div class="rc-num">[VERIFY]</div>
                <div class="rc-handle">Cross-campus Pune student developers</div>
                <div class="rc-bar"><i style="width:78%; background:#010101;"></i></div>
              </div>
              <div class="rc-card">
                <div class="rc-top"><span class="rc-plat">MONTHLY REACH</span><span class="rc-tag">IMPRESSIONS</span></div>
                <div class="rc-num">[VERIFY]</div>
                <div class="rc-handle">Organic outreach + campus ambassadors</div>
                <div class="rc-bar"><i style="width:86%; background:#FD0B03;"></i></div>
              </div>
              <div class="rc-card">
                <div class="rc-top"><span class="rc-plat">CORE VOLUNTEERS</span><span class="rc-tag">OPERATIONS</span></div>
                <div class="rc-num">[VERIFY]</div>
                <div class="rc-handle">Student organizers, leads &amp; tech crew</div>
                <div class="rc-bar"><i style="width:60%; background:#FF9900;"></i></div>
              </div>
            </div>
          </div>
        </div>
        <div class="editorial-footnote">
          <strong>DATA INTEGRITY NOTE:</strong> Verified conference capacity (300+ builders, 7+ speakers, 8+ hours) is synced with awsscdpune2026.in. Replace <code>[VERIFY]</code> slots with confirmed BSIOTR analytics prior to external sponsor distribution.
        </div>
      </div>
      {folio(6, "OUR REACH")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 07 — SECTION DIVIDER 03: PAST EVENTS
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-beige" id="page-07">
      <div class="div-split-grid">
        <div class="div-rail-dark">
          <div class="div-rail-top">
            <span class="div-badge-red">SECTION 03</span>
            <span class="mono-xs text-cream">TRACK RECORD</span>
          </div>
          <div class="div-title-block">
            <div class="div-num-giant">03</div>
            <h2 class="div-h2-white">PAST<br/>EVENTS</h2>
            <p class="div-lead">
              Hands-on bootcamps, AWS study jams, and technical community sessions building cloud momentum across campus.
            </p>
          </div>
          <div class="div-rail-foot">
            <span>STRUCTURED SHOWCASE READY FOR VERIFIED BSIOTR ARCHIVES</span>
          </div>
        </div>
        <div class="div-art-pane">
          {svg_past_events()}
        </div>
      </div>
      {folio(7, "SECTION 03 // PAST EVENTS")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 08 — PAST EVENTS 01: FLAGSHIP BOOTCAMP SHOWCASE
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-cream" id="page-08">
      {topbar("[03] // PAST EVENTS — 01", "FLAGSHIP BOOTCAMP TEMPLATE")}
      <div class="p08-grid">
        <div class="vertical-title-rail">
          <span>CLOUD FUNDAMENTALS BOOTCAMP</span>
        </div>
        <div class="p08-content">
          <div class="p08-top-bar">
            <div>
              <span class="eyebrow-tag">INITIATIVE 01 // MULTI-DAY TRAINING</span>
              <h2 class="section-h2-sm">AWS CLOUD FOUNDATIONS &amp; CERTIFICATION BOOTCAMP</h2>
            </div>
            <div class="stat-pill-dark">
              <span>ATTENDANCE</span>
              <strong>[VERIFY COUNT]</strong>
            </div>
          </div>

          <div class="speaker-slots-row">
            <div class="spk-mini-slot">
              <div class="spk-circle">[PHOTO]</div>
              <strong>[SPEAKER 01 — VERIFY]</strong>
              <span>Role &amp; Organization</span>
            </div>
            <div class="spk-mini-slot">
              <div class="spk-circle">[PHOTO]</div>
              <strong>[SPEAKER 02 — VERIFY]</strong>
              <span>Role &amp; Organization</span>
            </div>
            <div class="spk-mini-slot">
              <div class="spk-circle">[PHOTO]</div>
              <strong>[SPEAKER 03 — VERIFY]</strong>
              <span>Role &amp; Organization</span>
            </div>
            <div class="spk-mini-slot">
              <div class="spk-circle">[PHOTO]</div>
              <strong>[SPEAKER 04 — VERIFY]</strong>
              <span>Role &amp; Organization</span>
            </div>
          </div>

          <div class="p08-body-split">
            <div class="p08-text">
              <p>
                Structured to introduce undergraduate engineers to core AWS services, cloud economics, IAM security, and serverless architecture through guided multi-day technical sessions.
              </p>
              <ul class="brutalist-list">
                <li><strong>MODULE 01:</strong> Cloud Infrastructure, Networking &amp; Compute Foundations (EC2, VPC, S3).</li>
                <li><strong>MODULE 02:</strong> Serverless Ecosystems, Cost Optimization &amp; Cloud Security Practices.</li>
                <li><strong>DATE &amp; FORMAT:</strong> <code>[VERIFY: DD/MM/YYYY · IN-PERSON / HYBRID]</code></li>
              </ul>
              <div class="p08-outcomes-box">
                <span class="po-lbl">BOOTCAMP IMPACT SUMMARY</span>
                <div class="po-grid">
                  <div><strong>HANDS-ON LABS</strong><span>Live AWS Console Deployments</span></div>
                  <div><strong>CERT PREP</strong><span>Cloud Practitioner Readiness</span></div>
                </div>
              </div>
            </div>
            <div class="p08-gallery">
              {photo_slot("BOOTCAMP SESSION GALLERY 01", "EVENT PHOTOGRAPH")}
              {photo_slot("PARTICIPANTS &amp; SPEAKERS", "GROUP PHOTOGRAPH")}
            </div>
          </div>
        </div>
      </div>
      {folio(8, "PAST EVENTS // BOOTCAMP")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 09 — PAST EVENTS 02: HANDS-ON GENAI & SERVERLESS WORKSHOPS
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-beige" id="page-09">
      {topbar("[03] // PAST EVENTS — 02", "HANDS-ON LABS & STUDY JAMS")}
      <div class="p09-grid">
        <div class="p09-left">
          <span class="eyebrow-tag">INITIATIVE 02 // APPLIED WORKSHOPS</span>
          <h2 class="section-h2-sm">HANDS-ON GENAI, SERVERLESS &amp; CLOUD STUDY JAMS.</h2>
          <p class="lead-para">
            Interactive build-along labs where students transition from theory to live deployments using modern AWS developer tooling—walking out with deployed prototypes and architectural confidence.
          </p>

          <div class="process-steps">
            <div class="ps-item">
              <span class="ps-num">01</span>
              <div><strong>ARCHITECT</strong><p>Explore Bedrock, PartyRock, Lambda &amp; modern cloud patterns</p></div>
            </div>
            <div class="ps-item">
              <span class="ps-num">02</span>
              <div><strong>BUILD LIVE</strong><p>Guided console &amp; CLI labs with AWS SBG mentors</p></div>
            </div>
            <div class="ps-item">
              <span class="ps-num">03</span>
              <div><strong>DEPLOY &amp; DEMO</strong><p>Live cloud endpoints, peer review &amp; community showcase</p></div>
            </div>
          </div>

          <div class="verify-stats-strip">
            <div><span>TOTAL PARTICIPANTS</span><strong>[VERIFY]</strong></div>
            <div><span>STUDENTS</span><strong>[VERIFY]</strong></div>
            <div><span>MENTORS / PROS</span><strong>[VERIFY]</strong></div>
          </div>
        </div>

        <div class="p09-right">
          <div class="masked-arch-frame">
            {photo_slot("WORKSHOP LAB DEMO PHOTO", "ARCH MASK // PHOTO 01", tall=True)}
          </div>
          <div class="masked-pill-frame">
            {photo_slot("HANDS-ON BUILDERS IN ACTION", "FRAMED // PHOTO 02")}
          </div>
        </div>
      </div>
      {folio(9, "PAST EVENTS // HANDS-ON LABS")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 10 — PAST EVENTS 03: CAMPUS & CAREER INITIATIVES
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-cream" id="page-10">
      {topbar("[03] // PAST EVENTS — 03", "CAREER & COMMUNITY ARCHIVE")}
      <div class="p10-wrap">
        <div class="p10-header">
          <div>
            <span class="eyebrow-tag">INITIATIVE ARCHIVE // CAMPUS SERIES</span>
            <h2 class="section-h2-sm">COMMUNITY SESSIONS, DEVOPS &amp; CLOUD ORIENTATIONS.</h2>
          </div>
          <span class="verify-chip">[POPULATE WITH CONFIRMED BSIOTR DATES &amp; PHOTOS]</span>
        </div>

        <div class="p10-cols">
          <article class="archive-col">
            <div class="ac-top"><span>01 // CAREER &amp; DEVOPS</span><i>[DATE: VERIFY]</i></div>
            {photo_slot("CAREER IN CLOUD &amp; DEVOPS", "EVENT PHOTO 01")}
            <h3>CLOUD &amp; DEVOPS ROADMAPS</h3>
            <p>Industry-insider sessions exploring real engineering workflows, CI/CD pipelines, and entry points into cloud-native careers.</p>
            <ul class="ac-topics">
              <li>Engineering SOPs &amp; Cloud Workflows</li>
              <li>Mini-DevOps Pipeline Deployment</li>
              <li>Industry Career Pathways</li>
            </ul>
            <div class="ac-meta">
              <span>SPEAKER: [VERIFY NAME]</span>
              <span>TURNOUT: [VERIFY COUNT]</span>
            </div>
          </article>

          <article class="archive-col">
            <div class="ac-top"><span>02 // APPLIED AI</span><i>[DATE: VERIFY]</i></div>
            {photo_slot("GENAI &amp; CLOUD INTEGRATION", "EVENT PHOTO 02")}
            <h3>GENAI &amp; CLOUD FOUNDATIONS</h3>
            <p>Practical demonstrations connecting generative AI APIs with scalable AWS cloud infrastructure for student hackathon and capstone teams.</p>
            <ul class="ac-topics">
              <li>Generative AI &amp; Prompt Workflows</li>
              <li>Integrating AI Models with AWS</li>
              <li>Student Prototype Showcase</li>
            </ul>
            <div class="ac-meta">
              <span>SPEAKER: [VERIFY NAME]</span>
              <span>TURNOUT: [VERIFY COUNT]</span>
            </div>
          </article>

          <article class="archive-col">
            <div class="ac-top"><span>03 // ORIENTATION</span><i>[DATE: VERIFY]</i></div>
            {photo_slot("AWS SBG ORIENTATION", "EVENT PHOTO 03")}
            <h3>INTRO TO AWS SBG BSIOTR</h3>
            <p>Campus onboarding introducing core cloud computing principles, AWS builder communities, and our peer-learning roadmap at BSIOTR.</p>
            <ul class="ac-topics">
              <li>Cloud Computing Fundamentals</li>
              <li>AWS Student Builder Roadmap</li>
              <li>Campus Opportunities &amp; Labs</li>
            </ul>
            <div class="ac-meta">
              <span>SPEAKER: [VERIFY NAME]</span>
              <span>TURNOUT: [VERIFY COUNT]</span>
            </div>
          </article>
        </div>
      </div>
      {folio(10, "PAST EVENTS // CAMPUS SERIES")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 11 — SECTION DIVIDER 04: EVENT OVERVIEW
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-dark" id="page-11">
      <div class="div-split-grid">
        <div class="div-rail-cream">
          <div class="div-rail-top">
            <span class="div-badge-red">SECTION 04</span>
            <span class="mono-xs">FLAGSHIP CONFERENCE</span>
          </div>
          <div class="div-title-block">
            <div class="div-num-giant text-vermilion">04</div>
            <h2 class="div-h2-black div-h2-compact">EVENT<br/>OVERVIEW</h2>
            <p class="div-lead-dark">
              AWS Student Community Day Pune 2026 — one full day of keynotes, architecture deep-dives, hands-on demos &amp; community networking.
            </p>
          </div>
          <div class="div-rail-foot-dark">
            <span>27 DECEMBER 2026 // SEASONS 24, WAGHOLI</span>
          </div>
        </div>
        <div class="div-art-pane-dark">
          {svg_event_overview()}
        </div>
      </div>
      {folio(11, "SECTION 04 // EVENT OVERVIEW", dark=True)}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 12 — EVENT OVERVIEW 01: CONFERENCE DOSSIER & VENUE RADAR
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-beige" id="page-12">
      {topbar("[04] // EVENT OVERVIEW — 01", "CONFERENCE BRIEF & VENUE COORDINATES")}
      <div class="p12-grid">
        <div class="p12-left">
          <span class="eyebrow-tag">FLAGSHIP SUMMIT // PUNE BUILDERS EDITION</span>
          <h2 class="section-h2-sm">BUILT FOR STUDENT BUILDERS.</h2>
          <p class="lead-para">
            <strong>AWS Student Community Day Pune 2026</strong> is an in-person, student-led cloud conference organized by <strong>AWS Student Builder Group BSIOTR</strong> in collaboration with <strong>AWS User Group Pune</strong>. Engineered for <strong>300+ student developers</strong> scaling from localhost to global cloud intelligence.
          </p>

          <div class="dossier-table">
            <div><span>EVENT DATE</span><strong>27 DECEMBER 2026 (SUNDAY)</strong></div>
            <div><span>CONFERENCE HOURS</span><strong>08:00 AM – 05:00 PM IST</strong></div>
            <div><span>VENUE</span><strong>Seasons 24 Banquet &amp; Conventions, Wagholi, Pune 412207</strong></div>
            <div><span>CAPACITY</span><strong>300+ Student Builders &amp; Developers</strong></div>
            <div><span>TRANSIT ACCESS</span><strong>11 km PNQ Airport · 15 km Pune Station · 12m Ramwadi Metro</strong></div>
          </div>

          <div class="p12-venue-photos">
            {photo_slot("HALL 1 MAIN AUDITORIUM", "VENUE PHOTO 01")}
            {photo_slot("EXPO &amp; DINING LAWN", "VENUE PHOTO 02")}
          </div>
        </div>

        <div class="p12-right">
          <div class="map-frame-hdr">
            <span>TACTICAL VENUE RADAR // PUNE–NAGAR HWY</span>
            <span class="text-vermilion">[CONFIRMED]</span>
          </div>
          <div class="map-svg-box">
            {svg_venue_map()}
          </div>
          <div class="transit-strip-4">
            <div><span>AIRPORT</span><strong>11 KM (PNQ)</strong></div>
            <div><span>RAILWAY</span><strong>15 KM (PUNE)</strong></div>
            <div><span>METRO</span><strong>12M RAMWADI</strong></div>
            <div><span>PARKING</span><strong>ON-SITE 2W/4W</strong></div>
          </div>
          <div class="venue-notes-box">
            <strong>WHY SEASONS 24 WORKS FOR SPONSORS:</strong>
            <p>Unified Hall 1 auditorium + adjacent Reception &amp; Expo Lawn keeps all 300+ attendees circulating past sponsor booths during check-in, breakfast, tea breaks, and buffet lunch.</p>
          </div>
        </div>
      </div>
      {folio(12, "EVENT OVERVIEW // VENUE")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 13 — EVENT OVERVIEW 02: TECHNICAL DOMAINS & DELEGATE PERKS
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-cream" id="page-13">
      {topbar("[04] // EVENT OVERVIEW — 02", "TECHNICAL TRACKS & BUILDER PERKS")}
      <div class="p13-wrap">
        <div class="p13-top">
          <div>
            <span class="eyebrow-tag">CURRICULUM ARCHITECTURE</span>
            <h2 class="section-h2-sm">FIVE CORE TECHNICAL DOMAINS.</h2>
          </div>
          <span class="stat-badge-orange">ALL LEVELS · BEGINNER TO ADVANCED</span>
        </div>

        <div class="domains-ledger">
          <div class="dom-row">
            <span class="dom-idx">01</span>
            <strong>CLOUD ARCHITECTURE &amp; WELL-ARCHITECTED</strong>
            <p>Resilient systems, cloud economics, multi-region design &amp; core AWS infrastructure.</p>
          </div>
          <div class="dom-row">
            <span class="dom-idx">02</span>
            <strong>GENERATIVE AI &amp; AMAZON BEDROCK</strong>
            <p>Applied LLM systems, RAG pipelines, agentic workflows &amp; AI/ML engineering on AWS.</p>
          </div>
          <div class="dom-row">
            <span class="dom-idx">03</span>
            <strong>SERVERLESS &amp; EVENT-DRIVEN COMPUTE</strong>
            <p>Zero-idle microservices with AWS Lambda, EventBridge, DynamoDB &amp; modern APIs.</p>
          </div>
          <div class="dom-row">
            <span class="dom-idx">04</span>
            <strong>DEVOPS, CONTAINERS &amp; CLOUD NATIVE</strong>
            <p>Production Kubernetes, CI/CD automation, observability &amp; developer velocity.</p>
          </div>
          <div class="dom-row">
            <span class="dom-idx">05</span>
            <strong>CLOUD SECURITY &amp; ZERO TRUST GOVERNANCE</strong>
            <p>IAM boundaries, threat detection, runtime compliance &amp; secure-by-design blueprints.</p>
          </div>
        </div>

        <div class="format-mix-bar">
          <span>FORMAT ARCHITECTURE //</span>
          <div><strong>KEYNOTES</strong><small>Vision &amp; Cloud Scale</small></div>
          <div><strong>TECH DEEP-DIVES</strong><small>Live Architecture Demos</small></div>
          <div><strong>HANDS-ON LABS</strong><small>1–2 Build-Along Workshops</small></div>
          <div><strong>COMMUNITY PANEL</strong><small>Industry × Student Q&amp;A</small></div>
        </div>

        <div class="perks-section">
          <div class="perks-hdr">CONFIRMED BUILDER EXPERIENCE (AWSSCDPUNE2026.IN)</div>
          <div class="perks-grid-6">
            <div><strong>[01] INDUSTRY NETWORKING</strong><span>Connect with AWS speakers &amp; architects</span></div>
            <div><strong>[02] OFFICIAL CREDLY BADGE</strong><span>Verifiable badge via Meetup RSVP</span></div>
            <div><strong>[03] PARTICIPATION CERT</strong><span>Digital credential for LinkedIn/CV</span></div>
            <div><strong>[04] FULL HOSPITALITY</strong><span>Morning breakfast, chai &amp; buffet lunch</span></div>
            <div><strong>[05] AWS SWAG KITS</strong><span>Curated conference goodies &amp; stickers</span></div>
            <div><strong>[06] HANDS-ON WORKSHOPS</strong><span>1–2 live build-along technical labs</span></div>
          </div>
        </div>
      </div>
      {folio(13, "EVENT OVERVIEW // TECHNICAL DOMAINS")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 14 — EVENT OVERVIEW 03: SPEAKERS & KEYNOTE PROFILES (BROWSER LAYOUT)
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-beige" id="page-14">
      {topbar("[04] // EVENT OVERVIEW — 03", "FEATURED KEYNOTES & TECHNICAL SPEAKERS")}
      <div class="browser-split-page">
        {browser_sidebar(active=1)}
        <div class="browser-main-win">
          <div class="bmw-chrome">
            <div class="bc-dots"><i></i><i></i><i></i></div>
            <span class="bc-url">https://www.awsscdpune2026.in/#speakers</span>
            <span class="bc-pill">7+ SPEAKERS</span>
          </div>
          <div class="bmw-banner">EVENT SPEAKERS &amp; KEYNOTE LINEUP</div>
          <div class="bmw-content-spk">
            <div class="bmw-spk-top">
              <div class="bmw-podium-art">
                {svg_speakers_podium()}
              </div>
              <div class="bmw-spk-copy">
                <span class="eyebrow-tag">STATUS: LINEUP ANNOUNCEMENT UNDERWAY</span>
                <h3>INDUSTRY PRACTITIONERS &amp; AWS LEADERS.</h3>
                <p>
                  AWS SCD Pune 2026 brings <strong>7+ confirmed keynote leaders, AWS specialists, and cloud architects</strong> to Hall 1 at Seasons 24—sharing production case studies, live demos, and career insights with Pune's student builders.
                </p>
                <div class="spk-note-pill">[REPLACE DROP SLOTS BELOW ONCE SPEAKERS ARE PUBLICLY ANNOUNCED]</div>
              </div>
            </div>

            <div class="track-pills-strip">
              <span>TRACK MATRIX //</span>
              <i>ARCHITECTURE</i><i>GENAI &amp; BEDROCK</i><i>SERVERLESS</i><i>DEVOPS &amp; EKS</i><i>SECURITY</i><i>PANEL</i>
            </div>

            <div class="speaker-drop-grid">
              <div class="drop-card">
                <div class="drop-avatar">[PORTRAIT 01]</div>
                <div class="drop-info"><span>LINEUP DROP 01</span><strong>[KEYNOTE SPEAKER]</strong><small>Role · Organization / AWS</small></div>
              </div>
              <div class="drop-card">
                <div class="drop-avatar">[PORTRAIT 02]</div>
                <div class="drop-info"><span>LINEUP DROP 02</span><strong>[GENAI SPEAKER]</strong><small>Role · Organization / Track</small></div>
              </div>
              <div class="drop-card">
                <div class="drop-avatar">[PORTRAIT 03]</div>
                <div class="drop-info"><span>LINEUP DROP 03</span><strong>[SERVERLESS SPEAKER]</strong><small>Role · Organization / Track</small></div>
              </div>
              <div class="drop-card">
                <div class="drop-avatar">[PORTRAIT 04]</div>
                <div class="drop-info"><span>LINEUP DROP 04</span><strong>[DEVOPS / SEC SPEAKER]</strong><small>Role · Organization / Track</small></div>
              </div>
              <div class="drop-card">
                <div class="drop-avatar">[PORTRAIT 05]</div>
                <div class="drop-info"><span>LINEUP DROP 05</span><strong>[CLOUD ARCHITECT]</strong><small>Role · Organization / Track</small></div>
              </div>
              <div class="drop-card">
                <div class="drop-avatar">[PANEL]</div>
                <div class="drop-info"><span>COMMUNITY PANEL</span><strong>[4–5 INDUSTRY LEADERS]</strong><small>Moderator · AWS &amp; Pune UG</small></div>
              </div>
            </div>
          </div>
        </div>
      </div>
      {folio(14, "EVENT OVERVIEW // SPEAKERS")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 15 — EVENT OVERVIEW 04: AUDIENCE DEMOGRAPHICS (BROWSER LAYOUT)
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-beige" id="page-15">
      {topbar("[04] // EVENT OVERVIEW — 04", "AUDIENCE DEMOGRAPHICS & BUILDER PROFILE")}
      <div class="browser-split-page">
        {browser_sidebar(active=2)}
        <div class="browser-main-win">
          <div class="bmw-chrome">
            <div class="bc-dots"><i></i><i></i><i></i></div>
            <span class="bc-url">https://www.awsscdpune2026.in/#audience</span>
            <span class="bc-pill">300+ DELEGATES</span>
          </div>
          <div class="bmw-banner bmw-banner-orange">AUDIENCE DEMOGRAPHICS</div>
          <div class="bmw-content-aud">
            <div class="aud-copy-col">
              <p class="lead-para">
                The <strong>300+ expected delegates</strong> bring together a curated cross-section of Pune's technical talent—creating a high-signal environment for technical recruiting, developer tool adoption, and campus brand recall.
              </p>
              <div class="aud-focus-strip">
                <span>CORE DISCIPLINES //</span>
                <strong>CLOUD · GENAI · DEVOPS · SECURITY · FULL-STACK</strong>
              </div>
              <div class="aud-segments">
                <div class="aud-seg">
                  <span class="seg-tag">01 // PRIMARY COHORT</span>
                  <strong>UNDERGRADUATE &amp; POSTGRADUATE ENGINEERS</strong>
                  <p>CS, IT, AI/DS &amp; E&amp;TC students across Pune &amp; Wagholi engineering institutes actively building cloud projects.</p>
                </div>
                <div class="aud-seg">
                  <span class="seg-tag">02 // BUILDERS &amp; LEADS</span>
                  <strong>CAMPUS DEVELOPERS &amp; HACKATHON FINALISTS</strong>
                  <p>Peer mentors, AWS SBG members, and student club leads amplifying tech adoption across campuses.</p>
                </div>
                <div class="aud-seg">
                  <span class="seg-tag">03 // EARLY-CAREER &amp; PROS</span>
                  <strong>JUNIOR ENGINEERS &amp; CLOUD PRACTITIONERS</strong>
                  <p>Working developers exploring AWS, GenAI, Serverless &amp; DevOps alongside AWS User Group Pune.</p>
                </div>
              </div>
            </div>
            <div class="aud-art-col">
              <div class="aud-network-box">
                {svg_audience_network()}
              </div>
              <div class="aud-stat-strip">
                <div><strong>300+</strong><span>IN-PERSON SEATS</span></div>
                <div><strong>100%</strong><span>TICKETED VIA KONFHUB</span></div>
              </div>
            </div>
          </div>
        </div>
      </div>
      {folio(15, "EVENT OVERVIEW // AUDIENCE")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 16 — SECTION DIVIDER 05: EVENT FLOW
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-cream" id="page-16">
      <div class="div-split-grid">
        <div class="div-rail-dark">
          <div class="div-rail-top">
            <span class="div-badge-orange">SECTION 05</span>
            <span class="mono-xs text-cream">AGENDA ARCHITECTURE</span>
          </div>
          <div class="div-title-block">
            <div class="div-num-giant">05</div>
            <h2 class="div-h2-white">EVENT<br/>FLOW</h2>
            <p class="div-lead">
              A full-day, high-energy architectural schedule engineered from 08:00 AM check-in through closing felicitation.
            </p>
          </div>
          <div class="div-rail-foot">
            <span>27 DEC 2026 // 08:00 AM – 05:00 PM IST</span>
          </div>
        </div>
        <div class="div-art-pane">
          {svg_event_flow()}
        </div>
      </div>
      {folio(16, "SECTION 05 // EVENT FLOW")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 17 — EVENT FLOW: ARCHITECTURAL ROADMAP & TIMELINE
    # -------------------------------------------------------------------------
    schedule_rows = [
        ("08:00 – 09:00 AM", "Registration, Check-In &amp; Breakfast", "Reception &amp; Expo Lawn", "Sponsor booths live during morning coffee &amp; badge pickup"),
        ("09:00 – 09:45 AM", "Opening Ceremony &amp; Programme Kickoff", "Hall 1", "Welcome remarks &amp; introduction to AWS SBG BSIOTR vision"),
        ("09:45 – 10:00 AM", "Inaugural Address &amp; Guest Felicitation", "Hall 1", "Invited AWS &amp; institutional dignitaries · Partner recognition"),
        ("10:00 – 04:15 PM", "Keynotes, Technical Sessions, Community Panel &amp; Lunch", "Hall 1 &amp; Dining Lawn", "7+ talks (Cloud, GenAI, DevOps, Security) · Chai &amp; lunch booth traffic"),
        ("04:15 – 04:40 PM", "Closing Ceremony &amp; Commemorative Group Photos", "Hall 1", "Sponsor &amp; volunteer felicitation · Full-hall commemorative photo"),
        ("04:40 – 05:00 PM", "Swag Kit Distribution &amp; Event Wrap-Up", "Distribution Counters", "AWS swag pack distribution &amp; final networking"),
    ]
    tl_html = "".join(
        f"""
        <div class="tl-row">
          <div class="tl-time">{t}</div>
          <div class="tl-node"><span></span></div>
          <div class="tl-body">
            <div class="tl-title-line">
              <strong>{title}</strong>
              <span class="tl-loc">{loc}</span>
            </div>
            <div class="tl-sponsor-note">SPONSOR TOUCHPOINT // {note}</div>
          </div>
        </div>"""
        for t, title, loc, note in schedule_rows
    )
    pages_html.append(f"""
    <section class="page page-beige" id="page-17">
      {topbar("[05] // EVENT FLOW", "08:00 AM – 05:00 PM IST ROADMAP")}
      <div class="p17-wrap">
        <div class="p17-hdr">
          <div>
            <span class="eyebrow-tag">FLIGHT-BOARD CONFERENCE SCHEDULE</span>
            <h2 class="section-h2-sm">FULL-DAY TIMELINE &amp; SPONSOR VISIBILITY WINDOWS.</h2>
          </div>
          <span class="stat-badge-black">SEASONS 24 · HALL 1 &amp; EXPO LAWN</span>
        </div>

        <div class="timeline-board">
          {tl_html}
        </div>

        <div class="p17-footer-strip">
          <span><strong>NOTE:</strong> Detailed talk-by-talk speaker schedule unlocks on <strong>awsscdpune2026.in</strong> prior to event day.</span>
          <span class="text-vermilion">[SPONSOR KEYNOTE SLOTS INTEGRATED INTO MAIN STAGE]</span>
        </div>
      </div>
      {folio(17, "EVENT FLOW // AGENDA")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 18 — SECTION DIVIDER 06: SPONSORSHIP PACKAGES
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-dark" id="page-18">
      <div class="div-split-grid">
        <div class="div-rail-cream">
          <div class="div-rail-top">
            <span class="div-badge-black">SECTION 06</span>
            <span class="mono-xs">PARTNERSHIP TIERS</span>
          </div>
          <div class="div-title-block">
            <div class="div-num-giant text-vermilion">06</div>
            <h2 class="div-h2-black div-h2-tier">SPONSORSHIP<br/>TIERS</h2>
            <p class="div-lead-dark">
              Structured Platinum, Gold, and Silver sponsorship packages built for maximum brand visibility and measurable builder engagement.
            </p>
          </div>
          <div class="div-rail-foot-dark">
            <span>PRE-EVENT · ON-SITE · POST-EVENT DELIVERABLES</span>
          </div>
        </div>
        <div class="div-art-pane-dark">
          {svg_tiers_bridge()}
        </div>
      </div>
      {folio(18, "SECTION 06 // SPONSORSHIP PACKAGES", dark=True)}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 19 — SPONSORSHIP TIERS 01: PLATINUM SPONSOR PACKAGE
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-cream" id="page-19">
      {topbar("[06] // SPONSORSHIP TIERS — 01", "FLAGSHIP TITLE COLLABORATION")}
      <div class="p19-wrap">
        <div class="tier-hero-card">
          <div class="thc-top">
            <div>
              <span class="thc-kicker">TIER 01 // PREMIER PARTNER</span>
              <h2 class="thc-title">PLATINUM SPONSOR PACKAGE</h2>
            </div>
            <div class="thc-price-box">
              <div class="thc-price">₹50,000</div>
              <span class="thc-verify">[PROPOSED · VERIFY BEFORE PRINT]</span>
            </div>
          </div>

          <div class="thc-roi-bar">
            <span><strong>IDEAL FOR:</strong> Cloud platforms, developer tools &amp; recruiting technology leaders seeking flagship keynote visibility.</span>
            <span class="roi-pill">5 COMPLIMENTARY PASSES</span>
          </div>

          <div class="thc-cols">
            <div class="thc-col">
              <div class="tc-hdr"><span class="tc-num">01</span><strong>PRE-EVENT DELIVERABLES</strong></div>
              <ul>
                <li>Event promoted as <strong>&ldquo;In collaboration with [Sponsor Name]&rdquo;</strong> across official channels.</li>
                <li>Prominent logo placement on <strong>awsscdpune2026.in</strong> &amp; registration collaterals.</li>
                <li>Featured inclusion in press releases &amp; official social media announcements.</li>
                <li><strong>Full-page advertisement</strong> / partner feature in the official digital program.</li>
              </ul>
            </div>

            <div class="thc-col">
              <div class="tc-hdr"><span class="tc-num">02</span><strong>ON-SITE DELIVERABLES</strong></div>
              <ul>
                <li><strong>Prime-location exhibit booth</strong> in the Expo Lawn high-traffic corridor (setup by sponsor).</li>
                <li>Dedicated <strong>speaking / keynote spotlight slot</strong> on the Hall 1 main stage.</li>
                <li><strong>5 complimentary conference passes</strong> for leadership, speakers &amp; recruiters.</li>
                <li>Brand logo across <strong>stage signage &amp; attendee badges</strong>.</li>
                <li><strong>Exclusive sponsor recognition</strong> for the conference networking reception.</li>
              </ul>
            </div>

            <div class="thc-col">
              <div class="tc-hdr"><span class="tc-num">03</span><strong>POST-EVENT DELIVERABLES</strong></div>
              <ul>
                <li>Featured recognition in all post-event thank-you communications &amp; wrap-up posts.</li>
                <li>Access to curated event photo highlights featuring sponsor booth &amp; stage moments.</li>
                <li>Direct partnership channel with AWS SBG BSIOTR for follow-up campus hiring or workshops.</li>
              </ul>
            </div>
          </div>

          <div class="thc-footer-bar">
            <span>PLATINUM SUMMARY //</span>
            <strong>HEADLINE COLLABORATION · KEYNOTE SLOT · PRIME BOOTH · 5 PASSES · RECEPTION SPONSOR</strong>
          </div>
        </div>
      </div>
      {folio(19, "SPONSORSHIP TIERS // PLATINUM")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 20 — SPONSORSHIP TIERS 02: GOLD, SILVER & IN-KIND
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-beige" id="page-20">
      {topbar("[06] // SPONSORSHIP TIERS — 02", "GOLD · SILVER · IN-KIND PARTNERSHIPS")}
      <div class="p20-wrap">
        <div class="dual-tiers-grid">
          <!-- GOLD -->
          <div class="tier-panel tier-gold">
            <div class="tp-head">
              <div>
                <span class="tp-kicker">TIER 02 // STRATEGIC</span>
                <h3>GOLD SPONSOR</h3>
              </div>
              <div class="tp-price">
                <strong>₹30,000</strong>
                <span>[PROPOSED · VERIFY]</span>
              </div>
            </div>
            <div class="tp-sec">
              <span class="tp-sec-lbl">01 // PRE-EVENT</span>
              <ul>
                <li>Prominent logo on event website &amp; promotional creatives.</li>
                <li>Inclusion in press notes &amp; social announcements.</li>
                <li><strong>Half-page ad</strong> in official event program.</li>
              </ul>
            </div>
            <div class="tp-sec">
              <span class="tp-sec-lbl">02 // ON-SITE</span>
              <ul>
                <li><strong>Standard exhibit booth</strong> in strategic Expo Lawn zone.</li>
                <li><strong>3 complimentary event passes</strong> for team members.</li>
                <li>Logo printed on event signage &amp; attendee badges.</li>
              </ul>
            </div>
            <div class="tp-sec">
              <span class="tp-sec-lbl">03 // POST-EVENT</span>
              <ul>
                <li>Recognition in post-event wrap-up &amp; digital thank-you note.</li>
              </ul>
            </div>
            <div class="tp-foot">
              <span>GOLD SNAPSHOT</span>
              <strong>3 PASSES · BOOTH · HALF-PAGE AD · BADGE LOGO</strong>
            </div>
          </div>

          <!-- SILVER -->
          <div class="tier-panel tier-silver">
            <div class="tp-head tp-head-dark">
              <div>
                <span class="tp-kicker text-orange">TIER 03 // ECOSYSTEM</span>
                <h3>SILVER SPONSOR</h3>
              </div>
              <div class="tp-price">
                <strong>₹20,000</strong>
                <span>[PROPOSED · VERIFY]</span>
              </div>
            </div>
            <div class="tp-sec">
              <span class="tp-sec-lbl">01 // PRE-EVENT</span>
              <ul>
                <li>Brand logo listed on official event website &amp; promotional materials.</li>
                <li><strong>Quarter-page ad</strong> in official event program.</li>
              </ul>
            </div>
            <div class="tp-sec">
              <span class="tp-sec-lbl">02 // ON-SITE</span>
              <ul>
                <li><strong>3 complimentary event passes</strong> for team attendees.</li>
                <li>Logo featured on official on-site event signage.</li>
              </ul>
            </div>
            <div class="tp-sec">
              <span class="tp-sec-lbl">03 // POST-EVENT</span>
              <ul>
                <li>Recognition in post-event community communications.</li>
              </ul>
            </div>
            <div class="tp-foot">
              <span>SILVER SNAPSHOT</span>
              <strong>3 PASSES · QUARTER-PAGE AD · SIGNAGE LOGO</strong>
            </div>
          </div>
        </div>

        <div class="inkind-banner">
          <div>
            <span class="eyebrow-tag">CUSTOM &amp; IN-KIND COLLABORATION</span>
            <strong>SUPPORT THROUGH CLOUD CREDITS, SWAG KITS, HOSPITALITY OR COMMUNITY OUTREACH</strong>
            <p>Tailored co-sponsorship options available for developer tooling credits, attendee merchandise, photography, or refreshment support.</p>
          </div>
          <span class="inkind-cta">CUSTOM SCOPE // CONTACT TEAM</span>
        </div>
      </div>
      {folio(20, "SPONSORSHIP TIERS // GOLD & SILVER")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 21 — SPONSORSHIP TIERS 03: MATRIX & BRAND PLACEMENT MAP
    # -------------------------------------------------------------------------
    check_svg = '<svg viewBox="0 0 20 20" width="16" height="16"><rect width="20" height="20" fill="#FD0B03"/><path d="M5 10.5 L8.5 14 L15 6.5" fill="none" stroke="#FFFFFF" stroke-width="2.4"/></svg>'
    dash_svg = '<svg viewBox="0 0 20 20" width="16" height="16"><rect width="20" height="20" fill="#DCD4C2"/><line x1="5" y1="10" x2="15" y2="10" stroke="#524E46" stroke-width="2"/></svg>'

    matrix_rows = [
        ("Title Collaboration", "Promoted as &ldquo;In collaboration with [Sponsor]&rdquo;", dash_svg, dash_svg),
        ("Social &amp; Press Mentions", "Website + Press + Social Media", "Website + Press + Social Media", "Website Listing"),
        ("Event Program Ad", "Full Page", "Half Page", "Quarter Page"),
        ("Display Booth Space", "Premium Booth (Prime Location)", "Standard Booth (Strategic Location)", dash_svg),
        ("Speaking / Keynote Slot", check_svg, dash_svg, dash_svg),
        ("Complimentary Passes", "5 Passes", "3 Passes", "3 Passes"),
        ("On-Site Brand Placement", "Signage + Attendee Badge Logo", "Signage + Attendee Badge Logo", "Event Signage Logo"),
        ("Swag / Kit Inserts", "Included in Delegate Kit", "Optional Branded Insert", dash_svg),
        ("Special Entitlement", "Networking Reception Sponsor", "Priority Expo Placement", "Ecosystem Recognition"),
        ("Post-Event Recognition", check_svg, check_svg, check_svg),
    ]
    m_rows_html = "".join(
        f"""
        <tr>
          <td class="m-feat">{feat}</td>
          <td class="m-plat">{p}</td>
          <td>{g}</td>
          <td>{s}</td>
        </tr>"""
        for feat, p, g, s in matrix_rows
    )
    pages_html.append(f"""
    <section class="page page-cream" id="page-21">
      {topbar("[06] // SPONSORSHIP TIERS — 03", "COMPARISON MATRIX & BRAND PLACEMENT")}
      <div class="p21-wrap">
        <table class="sponsor-matrix">
          <thead>
            <tr>
              <th>DELIVERABLE / ENTITLEMENT</th>
              <th class="th-plat">PLATINUM · ₹50,000*</th>
              <th>GOLD · ₹30,000*</th>
              <th>SILVER · ₹20,000*</th>
            </tr>
          </thead>
          <tbody>
            {m_rows_html}
          </tbody>
        </table>

        <div class="placement-block">
          <div class="pb-hdr">
            <span>BRAND PLACEMENT SURFACE MAP // WHERE YOUR BRAND LIVES</span>
            <span class="mono-xs">*PROPOSED TIER PRICING — VERIFY PRIOR TO FINAL RELEASE</span>
          </div>
          <div class="placement-grid">
            <div class="pl-node"><span>01</span><strong>OFFICIAL WEBSITE</strong><small>awsscdpune2026.in Sponsor Matrix</small></div>
            <div class="pl-node"><span>02</span><strong>HALL 1 MAIN STAGE</strong><small>Stage backdrop &amp; keynote intro</small></div>
            <div class="pl-node"><span>03</span><strong>DELEGATE BADGES</strong><small>Worn by 300+ builders all day</small></div>
            <div class="pl-node"><span>04</span><strong>EXPO LAWN BOOTHS</strong><small>Check-in, tea &amp; lunch traffic hub</small></div>
            <div class="pl-node"><span>05</span><strong>EVENT SIGNAGE</strong><small>Standees, reception &amp; photo walls</small></div>
            <div class="pl-node"><span>06</span><strong>POST-EVENT COMMS</strong><small>Thank-you recaps &amp; digital outreach</small></div>
          </div>
        </div>
      </div>
      {folio(21, "SPONSORSHIP TIERS // MATRIX")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 22 — WHY SPONSOR US?
    # -------------------------------------------------------------------------
    pillars = [
        ("01", "visibility", "BRAND VISIBILITY", "Reach 300+ focused in-person student builders, speakers, and faculty at Seasons 24 alongside Pune's broader developer network."),
        ("02", "talent", "TALENT ACQUISITION", "Connect directly with cloud-curious engineering undergraduates, hackathon builders, and AWS-trained early-career talent."),
        ("03", "engagement", "DIRECT ENGAGEMENT", "Host interactive product demos, hands-on developer conversations, and live technical Q&amp;A at your dedicated Expo Lawn booth."),
        ("04", "networking", "EXECUTIVE NETWORKING", "Build relationships with AWS speakers, community heroes, AWS User Group Pune organizers, and peer engineering leaders."),
        ("05", "marketing", "FULL-CYCLE MARKETING", "Benefit from pre-event social amplification, live on-site stage and badge visibility, and post-event community recaps."),
        ("06", "csr", "COMMUNITY &amp; CSR IMPACT", "Invest in grassroots cloud literacy, GenAI readiness, and career-shaping technical upskilling across Pune's student ecosystem."),
    ]
    pillars_html = "".join(
        f"""
        <div class="why-cell">
          <div class="wc-top">
            <span class="wc-num">{num}</span>
            {svg_pillar_icon(icon)}
          </div>
          <h3>{title}</h3>
          <p>{desc}</p>
        </div>"""
        for num, icon, title, desc in pillars
    )
    pages_html.append(f"""
    <section class="page page-beige" id="page-22">
      {topbar("[07] // WHY SPONSOR US?", "STRATEGIC VALUE & SPONSOR ROI")}
      <div class="p22-wrap">
        <div class="p22-hero-row">
          <div class="p22-intro">
            <span class="eyebrow-tag">PARTNERSHIP VALUE PROPOSITION</span>
            <h2 class="section-h2-sm">SIX STRATEGIC REASONS TO PARTNER WITH AWS SCD PUNE 2026.</h2>
            <p class="lead-para">
              Sponsoring AWS Student Community Day Pune 2026 positions your brand at the center of Pune's rising engineering talent—combining live technical credibility with measurable hiring and community impact.
            </p>
          </div>
          <div class="p22-art">
            {svg_why_sponsor_hero()}
          </div>
        </div>

        <div class="why-grid-6">
          {pillars_html}
        </div>
      </div>
      {folio(22, "WHY SPONSOR US?")}
    </section>""")

    # -------------------------------------------------------------------------
    # PAGE 23 — CONTACT US & BACK COVER CTA
    # -------------------------------------------------------------------------
    pages_html.append(f"""
    <section class="page page-dark page-contact" id="page-23">
      {topbar("[08] // CONTACT US & PARTNERSHIP DESK", "READY TO COLLABORATE", dark=True)}
      <div class="p23-wrap">
        <div class="p23-hero">
          <div class="p23-cta-col">
            <span class="div-badge-orange">PARTNERSHIP CALL TO ACTION</span>
            <h2 class="p23-headline">
              LET'S BUILD<br/>
              PUNE'S <span class="text-orange">CLOUD</span><br/>
              GENERATION.
            </h2>
            <p class="p23-sub">
              Reserve your Platinum, Gold, Silver, or Custom partnership slot for <strong>27 December 2026</strong> at Seasons 24, Wagholi. Reach out directly to our organizing desk to customize deliverables.
            </p>

            <div class="verified-channels-box">
              <div><span>OFFICIAL EMAIL</span><strong>awssbgbsiotr@gmail.com</strong></div>
              <div><span>OFFICIAL WEBSITE</span><strong>https://www.awsscdpune2026.in/</strong></div>
              <div><span>LINKEDIN</span><strong>linkedin.com/company/aws-student-builder-group-at-bsiotr</strong></div>
              <div><span>INSTAGRAM &amp; MEETUP</span><strong>@awssbg.bsiotr · meetup.com/aws-sbg-at-jspm-bsiotr-pune</strong></div>
            </div>
          </div>

          <div class="p23-qr-col">
            <div class="qr-card">
              <div class="qr-svg">{qr_website}</div>
              <div class="qr-meta">
                <span>SCAN TO VISIT</span>
                <strong>AWSSCDPUNE2026.IN</strong>
              </div>
            </div>
            <div class="qr-card">
              <div class="qr-svg">{qr_email}</div>
              <div class="qr-meta">
                <span>SCAN TO EMAIL</span>
                <strong>SPONSORSHIP DESK</strong>
              </div>
            </div>
          </div>
        </div>

        <div class="team-contacts-section">
          <div class="tcs-hdr">
            <span>ORGANIZING TEAM CONTACTS // SPONSORSHIP &amp; PARTNERSHIPS</span>
            <span class="verify-chip-dark">[VERIFY NAMES &amp; PHONE NUMBERS BEFORE FINAL RELEASE]</span>
          </div>
          <div class="team-contacts-grid">
            <div class="tc-card">
              <span class="tc-role">ORGANIZER / LEAD 01</span>
              <strong>[VERIFY LEAD NAME]</strong>
              <span>+91 [XXXXX XXXXX]</span>
            </div>
            <div class="tc-card">
              <span class="tc-role">SPONSORSHIP LEAD 02</span>
              <strong>[VERIFY LEAD NAME]</strong>
              <span>+91 [XXXXX XXXXX]</span>
            </div>
            <div class="tc-card">
              <span class="tc-role">OPERATIONS LEAD 03</span>
              <strong>[VERIFY LEAD NAME]</strong>
              <span>+91 [XXXXX XXXXX]</span>
            </div>
            <div class="tc-card">
              <span class="tc-role">COMMUNITY LEAD 04</span>
              <strong>[VERIFY LEAD NAME]</strong>
              <span>+91 [XXXXX XXXXX]</span>
            </div>
          </div>
        </div>

        <div class="backcover-logos">
          <div class="bcl-left">
            <div class="bcl-badge"><img src="{sbg_logo}" alt="AWS SBG"/><span>AWS SBG BSIOTR</span></div>
            <div class="bcl-badge"><img src="{bsiotr_logo}" alt="JSPM BSIOTR"/><span>JSPM's BSIOTR</span></div>
            <div class="bcl-badge"><img src="{ug_pune_logo}" alt="AWS UG Pune"/><span>AWS User Group Pune</span></div>
          </div>
          <div class="bcl-right">
            <span>27 DECEMBER 2026 · SEASONS 24, WAGHOLI, PUNE</span>
          </div>
        </div>
      </div>
      {folio(23, "CONTACT US", dark=True)}
    </section>""")

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AWS Student Community Day Pune 2026 — Sponsorship Proposal (AWS SBG BSIOTR)</title>
  <!--
    EDITABLE DESIGN SOURCE — AWS SCD PUNE 2026 SPONSORSHIP BROCHURE (23 PAGES, 1:1 SQUARE)
    - Print size: 210mm x 210mm (Exact 1:1 square aspect ratio).
    - Color palette synced to www.awsscdpune2026.in:
        Cream/Beige: #DCD4C2 / #ECE6D8 | Black: #010101 | Vermilion: #FD0B03 | AWS Orange: #FF9900
    - Search for "[VERIFY" or "[PROPOSED" or "[PHOTO" to replace draft/placeholder fields with confirmed details.
    - Re-export PDF via: python brochure/build_brochure.py  (or Print -> Save as PDF with Background Graphics ON, Margins: None).
  -->
  <link rel="stylesheet" href="fonts.css" />
  <style>
    :root {{
      --black: #010101;
      --charcoal: #141414;
      --cream: #DCD4C2;
      --cream-light: #ECE6D8;
      --paper: #F5F1E8;
      --cream-dark: #CDC3AF;
      --vermilion: #FD0B03;
      --deep-red: #9F180F;
      --orange: #FF9900;
      --brown: #5C413C;
      --grey: #524E46;
      --muted: #8D897F;
      --font-display: 'Roboto Flex', 'Segoe UI', system-ui, sans-serif;
      --font-mono: 'Space Mono', 'Consolas', monospace;
    }}

    @page {{
      size: 210mm 210mm;
      margin: 0;
    }}

    *, *::before, *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    html, body {{
      background: #22201D;
      font-family: var(--font-display);
      color: var(--black);
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }}

    .deck-root {{
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 14px;
      padding: 16px 0;
    }}

    .page {{
      width: 210mm;
      height: 210mm;
      position: relative;
      overflow: hidden;
      background: var(--cream-light);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      page-break-after: always;
      break-after: page;
      box-shadow: 0 12px 36px rgba(0, 0, 0, 0.35);
    }}

    @media print {{
      html, body {{ background: none; }}
      .deck-root {{ display: block; padding: 0; gap: 0; }}
      .page {{ box-shadow: none; margin: 0; }}
    }}

    .page-cream {{ background: var(--cream-light); }}
    .page-beige {{ background: var(--cream); }}
    .page-dark {{ background: var(--black); color: var(--cream-light); }}
    .page-divider-split {{ background: var(--cream-light); }}

    .text-vermilion {{ color: var(--vermilion); }}
    .text-orange {{ color: var(--orange); }}
    .text-cream {{ color: var(--cream-light); }}
    .mono-xs {{ font-family: var(--font-mono); font-size: 7pt; letter-spacing: 0.08em; font-weight: 700; }}

    /* RUNNING TOPBAR & FOLIO */
    .page-topbar {{
      height: 11mm;
      padding: 0 11mm;
      border-bottom: 1.5px solid var(--black);
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-family: var(--font-mono);
      font-size: 7.2pt;
      font-weight: 700;
      letter-spacing: 0.06em;
      flex-shrink: 0;
      background: rgba(255,255,255,0.22);
    }}
    .topbar-dark {{
      border-bottom-color: rgba(220, 212, 194, 0.25);
      background: rgba(255, 255, 255, 0.03);
      color: var(--cream-light);
    }}
    .tb-left {{ display: flex; align-items: center; gap: 7px; }}
    .tb-logo {{ width: 15px; height: 15px; image-rendering: pixelated; }}
    .tb-right {{ color: var(--grey); }}
    .topbar-dark .tb-right {{ color: var(--orange); }}

    .page-folio {{
      height: 8.5mm;
      padding: 0 11mm;
      border-top: 1px solid rgba(1,1,1,0.25);
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-family: var(--font-mono);
      font-size: 6.5pt;
      font-weight: 700;
      letter-spacing: 0.07em;
      color: var(--grey);
      flex-shrink: 0;
    }}
    .folio-dark {{
      border-top-color: rgba(220, 212, 194, 0.22);
      color: var(--muted);
    }}
    .folio-num {{ color: var(--vermilion); }}
    .folio-dark .folio-num {{ color: var(--orange); }}

    /* SHARED TYPOGRAPHY */
    .eyebrow-tag {{
      display: inline-block;
      font-family: var(--font-mono);
      font-size: 7pt;
      font-weight: 700;
      color: var(--vermilion);
      letter-spacing: 0.08em;
      margin-bottom: 4px;
    }}
    .section-h2 {{
      font-size: 27pt;
      font-weight: 900;
      line-height: 0.94;
      letter-spacing: -0.035em;
      margin-bottom: 10px;
      text-transform: uppercase;
    }}
    .section-h2-sm {{
      font-size: 19pt;
      font-weight: 900;
      line-height: 0.98;
      letter-spacing: -0.03em;
      margin-bottom: 7px;
      text-transform: uppercase;
    }}
    .lead-para {{
      font-size: 8.8pt;
      line-height: 1.44;
      color: #26231F;
    }}
    .verify-chip {{
      font-family: var(--font-mono);
      font-size: 6.3pt;
      font-weight: 700;
      padding: 3px 7px;
      border: 1px solid var(--vermilion);
      color: var(--vermilion);
      background: #FFF6F5;
      letter-spacing: 0.04em;
    }}
    .verified-chip {{
      font-family: var(--font-mono);
      font-size: 6.3pt;
      font-weight: 700;
      padding: 3px 7px;
      border: 1px solid var(--black);
      color: var(--cream-light);
      background: var(--black);
      letter-spacing: 0.04em;
    }}
    .verify-chip-dark {{
      font-family: var(--font-mono);
      font-size: 6.2pt;
      font-weight: 700;
      padding: 2px 7px;
      border: 1px solid var(--orange);
      color: var(--orange);
    }}
    .mt-sm {{ margin-top: 8px; }}

    /* PHOTO PLACEHOLDERS */
    .photo-slot {{
      border: 1.5px dashed var(--black);
      background: var(--paper);
      padding: 10px;
      position: relative;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      gap: 3px;
      min-height: 82px;
    }}
    .photo-slot-tall {{ min-height: 132px; }}
    .slot-corner {{
      position: absolute;
      width: 10px;
      height: 10px;
      border: 2px solid var(--vermilion);
    }}
    .slot-tl {{ top: -1px; left: -1px; border-right: none; border-bottom: none; }}
    .slot-br {{ bottom: -1px; right: -1px; border-left: none; border-top: none; }}
    .slot-tag {{
      font-family: var(--font-mono);
      font-size: 6.3pt;
      font-weight: 700;
      background: var(--black);
      color: var(--orange);
      padding: 2px 6px;
    }}
    .slot-title {{ font-size: 8.2pt; font-weight: 800; letter-spacing: 0.02em; margin-top: 2px; }}
    .slot-hint {{ font-family: var(--font-mono); font-size: 6pt; color: var(--grey); }}

    /* PAGE 01: COVER */
    .cover-grid {{
      display: grid;
      grid-template-columns: 1.15fr 0.85fr;
      height: 100%;
    }}
    .cover-left {{
      background: var(--cream);
      border-right: 2.5px solid var(--black);
      padding: 11mm 10mm 9mm 11mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}
    .cover-top-strip {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1.5px solid var(--black);
      padding-bottom: 8px;
    }}
    .brand-lockup {{ display: flex; align-items: center; gap: 9px; }}
    .cover-sbg-icon {{ width: 28px; height: 28px; image-rendering: pixelated; }}
    .brand-org {{ font-family: var(--font-mono); font-size: 7.4pt; font-weight: 700; color: var(--black); }}
    .edition-pill {{
      font-family: var(--font-mono);
      font-size: 6.8pt;
      font-weight: 700;
      background: var(--black);
      color: var(--cream-light);
      padding: 4px 8px;
    }}
    .cover-kicker {{
      font-family: var(--font-mono);
      font-size: 8pt;
      font-weight: 700;
      color: var(--vermilion);
      letter-spacing: 0.06em;
      margin-bottom: 8px;
    }}
    .cover-headline {{
      font-size: 36pt;
      font-weight: 900;
      line-height: 0.89;
      letter-spacing: -0.04em;
      margin-bottom: 12px;
    }}
    .cover-sub {{
      font-size: 9.2pt;
      line-height: 1.45;
      color: var(--brown);
      max-width: 95%;
    }}
    .cover-meta-box {{
      background: var(--black);
      color: var(--cream-light);
      border: 2px solid var(--black);
      box-shadow: 4px 4px 0 var(--vermilion);
      padding: 9px 11px;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }}
    .cm-row {{ display: flex; gap: 8px; align-items: baseline; font-family: var(--font-mono); font-size: 7pt; }}
    .cm-lbl {{ color: var(--muted); min-width: 46px; font-weight: 700; }}
    .cm-val {{ font-weight: 700; letter-spacing: 0.02em; }}
    .cover-partners-bar {{
      display: grid;
      grid-template-columns: 1fr 1fr 0.72fr;
      gap: 8px;
      padding-top: 8px;
      border-top: 1.5px solid var(--black);
    }}
    .cp-lbl {{ display: block; font-family: var(--font-mono); font-size: 5.8pt; font-weight: 700; color: var(--grey); margin-bottom: 4px; }}
    .cp-logo-box {{
      background: var(--paper);
      border: 1px solid var(--black);
      height: 30px;
      padding: 3px 6px;
      display: flex;
      align-items: center;
      gap: 6px;
      font-family: var(--font-mono);
      font-size: 6.5pt;
      font-weight: 700;
    }}
    .cp-logo-box img {{ max-height: 22px; max-width: 28px; object-fit: contain; }}
    .cp-aws {{ justify-content: center; }}
    .cp-aws img {{ max-width: 44px; max-height: 22px; }}
    .cover-right {{ background: var(--black); height: 100%; overflow: hidden; }}

    /* PAGE 02: INDEX */
    .toc-layout {{
      flex: 1;
      padding: 9mm 11mm;
      display: grid;
      grid-template-columns: 1.25fr 0.75fr;
      gap: 16px;
      align-items: stretch;
    }}
    .toc-list {{ display: flex; flex-direction: column; gap: 6px; margin-top: 6px; }}
    .toc-row {{
      display: grid;
      grid-template-columns: 28px 1fr auto;
      gap: 10px;
      align-items: center;
      padding: 6.5px 8px;
      border: 1px solid var(--black);
      background: var(--paper);
    }}
    .toc-num {{
      font-family: var(--font-mono);
      font-size: 9pt;
      font-weight: 700;
      background: var(--black);
      color: var(--orange);
      text-align: center;
      padding: 4px 0;
    }}
    .toc-main strong {{ display: block; font-size: 8.6pt; font-weight: 800; letter-spacing: 0.01em; }}
    .toc-main span {{ display: block; font-size: 7.2pt; color: var(--grey); }}
    .toc-pg {{ font-family: var(--font-mono); font-size: 7.4pt; font-weight: 700; color: var(--vermilion); }}
    .toc-right {{ display: flex; flex-direction: column; justify-content: space-between; gap: 12px; }}

    .browser-card {{
      border: 2px solid var(--black);
      background: var(--paper);
      box-shadow: 4px 4px 0 var(--black);
    }}
    .browser-chrome {{
      background: var(--black);
      color: var(--cream-light);
      padding: 6px 9px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      font-family: var(--font-mono);
      font-size: 6.6pt;
    }}
    .bc-dots {{ display: flex; gap: 4px; }}
    .bc-dots i {{ display: block; width: 7px; height: 7px; border-radius: 50%; background: var(--cream); }}
    .bc-dots i:first-child {{ background: var(--vermilion); }}
    .bc-dots i:nth-child(2) {{ background: var(--orange); }}
    .bc-url {{ overflow: hidden; text-overflow: ellipsis; white-space: nowrap; opacity: 0.85; }}
    .bc-pill {{ background: var(--vermilion); color: #FFF; padding: 2px 6px; font-weight: 700; }}
    .browser-preview-body {{ padding: 11px; }}
    .bp-stat-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; margin-bottom: 10px; }}
    .bp-stat-grid div {{ background: var(--cream); border: 1px solid var(--black); padding: 6px 4px; text-align: center; }}
    .bp-stat-grid strong {{ display: block; font-family: var(--font-mono); font-size: 13pt; font-weight: 700; color: var(--vermilion); }}
    .bp-stat-grid span {{ font-family: var(--font-mono); font-size: 5.8pt; font-weight: 700; }}
    .bp-tagline {{ font-size: 11pt; font-weight: 900; line-height: 1.05; margin-bottom: 6px; }}
    .bp-meta {{ font-family: var(--font-mono); font-size: 6.5pt; color: var(--grey); }}

    /* SECTION DIVIDERS (03, 05, 07, 11, 16, 18) */
    .div-split-grid {{ flex: 1; display: grid; grid-template-columns: 0.88fr 1.12fr; height: 100%; overflow: hidden; }}
    .div-rail-dark {{
      background: var(--black);
      color: var(--cream-light);
      padding: 11mm 9mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border-right: 3px solid var(--vermilion);
    }}
    .div-rail-cream {{
      background: var(--cream);
      color: var(--black);
      padding: 11mm 9mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border-right: 3px solid var(--orange);
    }}
    .div-rail-top {{ display: flex; align-items: center; justify-content: space-between; }}
    .div-sbg-logo {{ width: 26px; height: 26px; image-rendering: pixelated; }}
    .div-badge-orange {{ font-family: var(--font-mono); font-size: 7.5pt; font-weight: 700; background: var(--orange); color: var(--black); padding: 4px 8px; }}
    .div-badge-red {{ font-family: var(--font-mono); font-size: 7.5pt; font-weight: 700; background: var(--vermilion); color: #FFF; padding: 4px 8px; }}
    .div-badge-black {{ font-family: var(--font-mono); font-size: 7.5pt; font-weight: 700; background: var(--black); color: var(--orange); padding: 4px 8px; }}
    .div-num-giant {{ font-family: var(--font-mono); font-size: 46pt; font-weight: 700; line-height: 0.9; color: var(--orange); margin-bottom: 8px; }}
    .div-h2-white {{ font-size: 38pt; font-weight: 900; line-height: 0.88; letter-spacing: -0.04em; color: var(--cream-light); margin-bottom: 12px; }}
    .div-h2-black {{ font-size: 38pt; font-weight: 900; line-height: 0.88; letter-spacing: -0.04em; color: var(--black); margin-bottom: 12px; }}
    .div-h2-compact {{ font-size: 29.5pt; line-height: 0.92; }}
    .div-h2-tier {{ font-size: 24.5pt; line-height: 0.92; }}
    .div-lead {{ font-size: 9pt; line-height: 1.48; color: var(--cream); }}
    .div-lead-dark {{ font-size: 9pt; line-height: 1.48; color: var(--brown); }}
    .div-rail-foot, .div-rail-foot-dark {{ font-family: var(--font-mono); font-size: 6.4pt; font-weight: 700; letter-spacing: 0.05em; opacity: 0.78; border-top: 1px dashed currentColor; padding-top: 7px; }}
    .div-art-pane {{ background: var(--cream-light); height: 100%; display: flex; align-items: center; justify-content: center; padding: 8mm; }}
    .div-art-pane svg {{ border: 1.5px solid var(--black); box-shadow: 5px 5px 0 var(--black); }}
    .div-art-pane-dark {{ background: var(--black); height: 100%; display: flex; align-items: center; justify-content: center; padding: 8mm; }}
    .div-art-pane-dark svg {{ border: 1.5px solid rgba(220, 212, 194, 0.35); }}

    /* PAGE 04: WHO ARE WE */
    .p04-grid {{ flex: 1; padding: 8mm 11mm; display: flex; flex-direction: column; justify-content: space-between; gap: 9px; }}
    .p04-pillars {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      border-top: 2px solid var(--black);
      border-bottom: 2px solid var(--black);
      background: var(--paper);
    }}
    .pillar-col {{ padding: 12px 11px; border-right: 1.5px solid var(--black); }}
    .pillar-col:last-child {{ border-right: none; }}
    .pillar-idx {{ display: block; font-family: var(--font-mono); font-size: 6.8pt; font-weight: 700; color: var(--vermilion); margin-bottom: 4px; }}
    .pillar-col h3 {{ font-size: 10.5pt; font-weight: 900; margin-bottom: 5px; }}
    .pillar-col p {{ font-size: 8.2pt; line-height: 1.45; color: var(--grey); }}
    .p04-ethos-strip {{
      background: var(--black);
      color: var(--cream-light);
      padding: 8px 12px;
      border-left: 4px solid var(--vermilion);
      display: flex;
      align-items: center;
      gap: 10px;
      font-family: var(--font-mono);
      font-size: 6.8pt;
    }}
    .p04-ethos-strip span {{ color: var(--orange); font-weight: 700; white-space: nowrap; }}
    .p04-bottom {{ display: grid; grid-template-columns: 1.12fr 0.88fr; gap: 12px; align-items: stretch; flex: 1; max-height: 48mm; }}
    .p04-art-box {{ display: flex; flex-direction: column; justify-content: space-between; gap: 7px; }}
    .p04-art-box svg {{ max-height: 120px; }}
    .logo-strip-box {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; }}
    .lsb-item {{
      background: var(--paper);
      border: 1px solid var(--black);
      padding: 5px 6px;
      display: flex;
      align-items: center;
      gap: 6px;
      font-family: var(--font-mono);
      font-size: 6.2pt;
      font-weight: 700;
    }}
    .lsb-item img {{ width: 20px; height: 20px; object-fit: contain; }}
    .p04-photo-box {{ display: flex; }}
    .p04-photo-box .photo-slot {{ width: 100%; height: 100%; }}

    /* PAGE 06: OUR REACH */
    .p06-wrap {{ flex: 1; padding: 7.5mm 11mm; display: flex; flex-direction: column; justify-content: space-between; gap: 8px; }}
    .browser-full {{ flex: 1; display: flex; flex-direction: column; }}
    .p06-dash-body {{ padding: 10px 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between; }}
    .p06-subhdr {{ display: flex; justify-content: space-between; align-items: center; font-family: var(--font-mono); font-size: 6.8pt; font-weight: 700; margin-bottom: 5px; }}
    .kpi-strip-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
    .kpi-block {{ background: var(--cream-light); border: 1.5px solid var(--black); padding: 9px 9px; }}
    .kpi-accent {{ background: var(--black); color: var(--cream-light); }}
    .kpi-val {{ font-family: var(--font-mono); font-size: 20pt; font-weight: 700; line-height: 1; color: var(--vermilion); margin-bottom: 4px; }}
    .kpi-accent .kpi-val {{ color: var(--orange); }}
    .kpi-lbl {{ font-family: var(--font-mono); font-size: 6.5pt; font-weight: 700; line-height: 1.25; }}
    .kpi-sub {{ font-size: 6.7pt; color: var(--grey); margin-top: 3px; }}
    .kpi-accent .kpi-sub {{ color: var(--cream); }}

    .reach-pipeline {{ display: grid; grid-template-columns: 1fr 14px 1fr 14px 1fr 14px 1fr; gap: 4px; align-items: center; }}
    .rp-node {{ background: var(--cream); border: 1px solid var(--black); padding: 7px 7px; }}
    .rp-node-accent {{ background: var(--black); color: var(--cream-light); }}
    .rp-node span {{ display: block; font-family: var(--font-mono); font-size: 5.5pt; font-weight: 700; color: var(--vermilion); }}
    .rp-node-accent span {{ color: var(--orange); }}
    .rp-node strong {{ display: block; font-size: 7.4pt; font-weight: 900; }}
    .rp-node small {{ font-size: 6.2pt; color: var(--grey); }}
    .rp-node-accent small {{ color: var(--cream); }}
    .rp-arrow {{ text-align: center; font-family: var(--font-mono); font-weight: 700; color: var(--vermilion); font-size: 10pt; }}

    .reach-channels-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }}
    .rc-card {{ background: #FFFFFF; border: 1px solid var(--black); padding: 8px 9px; }}
    .rc-top {{ display: flex; justify-content: space-between; font-family: var(--font-mono); font-size: 6.4pt; font-weight: 700; margin-bottom: 3px; }}
    .rc-tag {{ color: var(--vermilion); }}
    .rc-num {{ font-family: var(--font-mono); font-size: 13pt; font-weight: 700; color: var(--black); margin-bottom: 2px; }}
    .rc-handle {{ font-family: var(--font-mono); font-size: 5.8pt; color: var(--grey); margin-bottom: 5px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
    .rc-bar {{ height: 5px; background: var(--cream); border: 1px solid var(--black); }}
    .rc-bar i {{ display: block; height: 100%; }}
    .editorial-footnote {{ font-family: var(--font-mono); font-size: 6.4pt; color: var(--grey); border-left: 3px solid var(--orange); padding-left: 8px; line-height: 1.4; }}

    /* PAGE 08: PAST EVENTS 01 */
    .p08-grid {{ flex: 1; display: grid; grid-template-columns: 18mm 1fr; height: 100%; }}
    .vertical-title-rail {{
      background: var(--black);
      color: var(--orange);
      display: flex;
      align-items: center;
      justify-content: center;
      border-right: 2px solid var(--vermilion);
    }}
    .vertical-title-rail span {{
      writing-mode: vertical-rl;
      transform: rotate(180deg);
      font-family: var(--font-mono);
      font-size: 11pt;
      font-weight: 700;
      letter-spacing: 0.14em;
    }}
    .p08-content {{ padding: 8mm 10mm; display: flex; flex-direction: column; justify-content: space-between; gap: 9px; }}
    .p08-top-bar {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }}
    .stat-pill-dark {{ background: var(--black); color: var(--cream-light); padding: 6px 10px; text-align: right; font-family: var(--font-mono); flex-shrink: 0; border-left: 3px solid var(--vermilion); }}
    .stat-pill-dark span {{ display: block; font-size: 6pt; color: var(--orange); }}
    .stat-pill-dark strong {{ font-size: 9pt; }}
    .speaker-slots-row {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
    .spk-mini-slot {{ background: var(--paper); border: 1px solid var(--black); padding: 7px 6px; text-align: center; }}
    .spk-circle {{ width: 42px; height: 42px; border-radius: 50%; border: 1.5px dashed var(--black); background: var(--cream); margin: 0 auto 5px; display: flex; align-items: center; justify-content: center; font-family: var(--font-mono); font-size: 5.8pt; font-weight: 700; color: var(--vermilion); }}
    .spk-mini-slot strong {{ display: block; font-family: var(--font-mono); font-size: 6.2pt; }}
    .spk-mini-slot span {{ font-size: 6.5pt; color: var(--grey); }}
    .p08-body-split {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; align-items: stretch; flex: 1; }}
    .p08-text {{ display: flex; flex-direction: column; justify-content: space-between; gap: 8px; }}
    .p08-text p {{ font-size: 8.5pt; line-height: 1.45; }}
    .brutalist-list {{ list-style: none; display: flex; flex-direction: column; gap: 7px; }}
    .brutalist-list li {{ font-size: 8pt; line-height: 1.38; padding-left: 10px; border-left: 2.5px solid var(--vermilion); }}
    .p08-outcomes-box {{ background: var(--black); color: var(--cream-light); padding: 8px 10px; }}
    .po-lbl {{ display: block; font-family: var(--font-mono); font-size: 6pt; font-weight: 700; color: var(--orange); margin-bottom: 5px; }}
    .po-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }}
    .po-grid div {{ border-top: 1px dashed rgba(220,212,194,0.35); padding-top: 4px; }}
    .po-grid strong {{ display: block; font-family: var(--font-mono); font-size: 7pt; }}
    .po-grid span {{ font-size: 6.8pt; color: var(--cream); }}
    .p08-gallery {{ display: flex; flex-direction: column; gap: 8px; }}
    .p08-gallery .photo-slot {{ flex: 1; }}

    /* PAGE 09: PAST EVENTS 02 */
    .p09-grid {{ flex: 1; padding: 8mm 11mm; display: grid; grid-template-columns: 1.08fr 0.92fr; gap: 14px; align-items: stretch; }}
    .p09-left {{ display: flex; flex-direction: column; justify-content: space-between; }}
    .process-steps {{ display: flex; flex-direction: column; gap: 7px; margin: 6px 0; }}
    .ps-item {{ display: flex; gap: 10px; align-items: center; background: var(--paper); border: 1px solid var(--black); padding: 7px 9px; }}
    .ps-num {{ font-family: var(--font-mono); font-size: 11pt; font-weight: 700; background: var(--vermilion); color: #FFF; padding: 4px 7px; }}
    .ps-item strong {{ display: block; font-size: 8.4pt; font-weight: 900; }}
    .ps-item p {{ font-size: 7.6pt; color: var(--grey); }}
    .verify-stats-strip {{ display: grid; grid-template-columns: repeat(3, 1fr); background: var(--black); color: var(--cream-light); padding: 8px; gap: 6px; }}
    .verify-stats-strip div {{ border-right: 1px solid rgba(255,255,255,0.2); padding-right: 6px; }}
    .verify-stats-strip div:last-child {{ border-right: none; }}
    .verify-stats-strip span {{ display: block; font-family: var(--font-mono); font-size: 5.8pt; color: var(--orange); }}
    .verify-stats-strip strong {{ font-family: var(--font-mono); font-size: 10pt; }}
    .p09-right {{ display: flex; flex-direction: column; gap: 10px; }}
    .masked-arch-frame {{ flex: 1.2; display: flex; }}
    .masked-arch-frame .photo-slot {{ width: 100%; border-radius: 70px 70px 0 0; }}
    .masked-pill-frame {{ flex: 0.8; display: flex; }}
    .masked-pill-frame .photo-slot {{ width: 100%; border-radius: 18px; }}

    /* PAGE 10: PAST EVENTS 03 */
    .p10-wrap {{ flex: 1; padding: 8mm 11mm; display: flex; flex-direction: column; justify-content: space-between; gap: 10px; }}
    .p10-header {{ display: flex; justify-content: space-between; align-items: flex-end; gap: 10px; }}
    .p10-cols {{ flex: 1; display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }}
    .archive-col {{ background: var(--paper); border: 1.5px solid var(--black); padding: 9px; display: flex; flex-direction: column; justify-content: space-between; gap: 7px; }}
    .archive-col .photo-slot {{ min-height: 112px; }}
    .ac-top {{ display: flex; justify-content: space-between; font-family: var(--font-mono); font-size: 6.2pt; font-weight: 700; border-bottom: 1px solid var(--black); padding-bottom: 4px; }}
    .ac-top span {{ color: var(--vermilion); }}
    .archive-col h3 {{ font-size: 9.5pt; font-weight: 900; line-height: 1.1; }}
    .archive-col p {{ font-size: 7.7pt; line-height: 1.4; color: var(--grey); }}
    .ac-topics {{ list-style: none; display: flex; flex-direction: column; gap: 4px; padding: 6px 0; border-top: 1px dashed rgba(1,1,1,0.25); }}
    .ac-topics li {{ font-family: var(--font-mono); font-size: 6.3pt; padding-left: 8px; border-left: 2px solid var(--orange); color: var(--black); }}
    .ac-meta {{ background: var(--cream); border: 1px solid var(--black); padding: 5px 6px; font-family: var(--font-mono); font-size: 6pt; font-weight: 700; display: flex; flex-direction: column; gap: 2px; }}

    /* PAGE 12: EVENT OVERVIEW 01 */
    .p12-grid {{ flex: 1; padding: 8mm 11mm; display: grid; grid-template-columns: 1fr 1fr; gap: 14px; align-items: stretch; }}
    .p12-left {{ display: flex; flex-direction: column; justify-content: space-between; gap: 7px; }}
    .dossier-table {{ border: 1.5px solid var(--black); background: var(--paper); }}
    .dossier-table div {{ display: grid; grid-template-columns: 92px 1fr; gap: 8px; padding: 6px 8px; border-bottom: 1px solid rgba(1,1,1,0.18); font-size: 7.5pt; align-items: baseline; }}
    .dossier-table div:last-child {{ border-bottom: none; }}
    .dossier-table span {{ font-family: var(--font-mono); font-size: 6.3pt; font-weight: 700; color: var(--vermilion); }}
    .p12-venue-photos {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }}
    .p12-right {{ display: flex; flex-direction: column; justify-content: space-between; gap: 7px; }}
    .map-frame-hdr {{ background: var(--black); color: var(--cream-light); padding: 6px 9px; display: flex; justify-content: space-between; font-family: var(--font-mono); font-size: 6.5pt; font-weight: 700; }}
    .map-svg-box {{ display: flex; }}
    .transit-strip-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; }}
    .transit-strip-4 div {{ background: var(--black); color: var(--cream-light); padding: 5px 5px; text-align: center; font-family: var(--font-mono); }}
    .transit-strip-4 span {{ display: block; font-size: 5.2pt; color: var(--orange); }}
    .transit-strip-4 strong {{ font-size: 6.4pt; }}
    .venue-notes-box {{ background: var(--paper); border: 1.5px solid var(--black); border-left: 4px solid var(--orange); padding: 8px 10px; }}
    .venue-notes-box strong {{ display: block; font-family: var(--font-mono); font-size: 6.8pt; margin-bottom: 3px; }}
    .venue-notes-box p {{ font-size: 7.7pt; line-height: 1.38; color: var(--grey); }}

    /* PAGE 13: EVENT OVERVIEW 02 */
    .p13-wrap {{ flex: 1; padding: 8mm 11mm; display: flex; flex-direction: column; justify-content: space-between; gap: 8px; }}
    .p13-top {{ display: flex; justify-content: space-between; align-items: flex-end; }}
    .stat-badge-orange {{ font-family: var(--font-mono); font-size: 6.8pt; font-weight: 700; background: var(--orange); color: var(--black); padding: 4px 9px; border: 1px solid var(--black); }}
    .stat-badge-black {{ font-family: var(--font-mono); font-size: 6.8pt; font-weight: 700; background: var(--black); color: var(--orange); padding: 4px 9px; }}
    .domains-ledger {{ border-top: 2px solid var(--black); border-bottom: 2px solid var(--black); background: var(--paper); }}
    .dom-row {{ display: grid; grid-template-columns: 34px 205px 1fr; gap: 10px; align-items: center; padding: 10px 10px; border-bottom: 1px solid rgba(1,1,1,0.2); }}
    .dom-row:last-child {{ border-bottom: none; }}
    .dom-idx {{ font-family: var(--font-mono); font-size: 10.5pt; font-weight: 700; color: var(--vermilion); }}
    .dom-row strong {{ font-size: 8.4pt; font-weight: 900; }}
    .dom-row p {{ font-size: 8pt; color: var(--grey); line-height: 1.35; }}
    .format-mix-bar {{ display: grid; grid-template-columns: auto repeat(4, 1fr); gap: 7px; align-items: center; background: var(--cream); border: 1.5px solid var(--black); padding: 7px 10px; }}
    .format-mix-bar > span {{ font-family: var(--font-mono); font-size: 6.4pt; font-weight: 700; color: var(--vermilion); }}
    .format-mix-bar div {{ background: var(--paper); border: 1px solid var(--black); padding: 4px 6px; }}
    .format-mix-bar strong {{ display: block; font-family: var(--font-mono); font-size: 6.4pt; }}
    .format-mix-bar small {{ font-size: 6.4pt; color: var(--grey); }}
    .perks-section {{ background: var(--black); color: var(--cream-light); padding: 10px 11px; }}
    .perks-hdr {{ font-family: var(--font-mono); font-size: 7pt; font-weight: 700; color: var(--orange); margin-bottom: 7px; letter-spacing: 0.06em; }}
    .perks-grid-6 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 7px; }}
    .perks-grid-6 div {{ border: 1px solid rgba(220,212,194,0.26); padding: 6px 8px; }}
    .perks-grid-6 strong {{ display: block; font-family: var(--font-mono); font-size: 6.6pt; color: var(--cream-light); margin-bottom: 2px; }}
    .perks-grid-6 span {{ font-size: 7pt; color: var(--cream); opacity: 0.85; }}

    /* PAGES 14 & 15: BROWSER WINDOWS */
    .browser-split-page {{ flex: 1; padding: 8mm 10mm; display: grid; grid-template-columns: 44mm 1fr; gap: 12px; align-items: stretch; }}
    .browser-nav-rail {{ display: flex; flex-direction: column; justify-content: center; gap: 8px; }}
    .mb-win {{ border: 1.5px solid var(--grey); background: var(--paper); opacity: 0.7; }}
    .mb-win.is-active {{ border: 2px solid var(--black); box-shadow: 3px 3px 0 var(--vermilion); opacity: 1; }}
    .mb-bar {{ background: var(--grey); color: #FFF; padding: 4px 6px; display: flex; align-items: center; gap: 4px; font-family: var(--font-mono); font-size: 6pt; }}
    .mb-win.is-active .mb-bar {{ background: var(--black); }}
    .mb-bar span {{ width: 5px; height: 5px; border-radius: 50%; background: var(--cream); }}
    .mb-bar i {{ margin-left: auto; font-style: normal; color: var(--orange); }}
    .mb-body {{ padding: 8px 7px; }}
    .mb-body strong {{ display: block; font-size: 7.4pt; font-weight: 900; line-height: 1.15; margin-bottom: 2px; }}
    .mb-body small {{ font-family: var(--font-mono); font-size: 5.8pt; color: var(--grey); }}
    .rail-connector {{ height: 14px; border-left: 1.5px dashed var(--vermilion); margin-left: 20mm; }}

    .browser-main-win {{ border: 2px solid var(--black); background: var(--paper); box-shadow: 5px 5px 0 var(--black); display: flex; flex-direction: column; overflow: hidden; }}
    .bmw-chrome {{ background: var(--black); color: var(--cream-light); padding: 6px 10px; display: flex; align-items: center; justify-content: space-between; gap: 8px; font-family: var(--font-mono); font-size: 6.5pt; }}
    .bmw-banner {{ background: var(--vermilion); color: #FFF; font-family: var(--font-mono); font-size: 9pt; font-weight: 700; padding: 6px 12px; letter-spacing: 0.08em; border-bottom: 1.5px solid var(--black); }}
    .bmw-banner-orange {{ background: var(--orange); color: var(--black); }}
    .bmw-content-spk {{ flex: 1; padding: 10px 12px; display: flex; flex-direction: column; justify-content: space-between; gap: 8px; }}
    .bmw-spk-top {{ display: grid; grid-template-columns: 118px 1fr; gap: 12px; align-items: center; }}
    .bmw-podium-art {{ border: 1.5px solid var(--black); height: 130px; overflow: hidden; }}
    .bmw-spk-copy h3 {{ font-size: 13pt; font-weight: 900; margin-bottom: 5px; line-height: 1.05; }}
    .bmw-spk-copy p {{ font-size: 8.1pt; line-height: 1.42; color: var(--grey); margin-bottom: 6px; }}
    .spk-note-pill {{ font-family: var(--font-mono); font-size: 5.9pt; font-weight: 700; color: var(--vermilion); border: 1px dashed var(--vermilion); padding: 4px 7px; display: inline-block; }}
    .track-pills-strip {{ display: flex; align-items: center; gap: 5px; flex-wrap: wrap; background: var(--black); color: var(--cream-light); padding: 6px 9px; font-family: var(--font-mono); font-size: 6pt; font-weight: 700; }}
    .track-pills-strip span {{ color: var(--orange); margin-right: 4px; }}
    .track-pills-strip i {{ font-style: normal; background: var(--cream-light); color: var(--black); padding: 2px 5px; }}
    .speaker-drop-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }}
    .drop-card {{ background: var(--cream-light); border: 1px solid var(--black); padding: 7px 8px; display: flex; align-items: center; gap: 9px; }}
    .drop-avatar {{ width: 40px; height: 40px; border-radius: 50%; background: var(--black); color: var(--orange); font-family: var(--font-mono); font-size: 5.3pt; font-weight: 700; display: flex; align-items: center; justify-content: center; text-align: center; flex-shrink: 0; border: 1.5px solid var(--vermilion); }}
    .drop-info span {{ display: block; font-family: var(--font-mono); font-size: 5.6pt; font-weight: 700; color: var(--vermilion); }}
    .drop-info strong {{ display: block; font-size: 7.9pt; font-weight: 900; }}
    .drop-info small {{ font-size: 6.6pt; color: var(--grey); }}

    .bmw-content-aud {{ flex: 1; padding: 11px 12px; display: grid; grid-template-columns: 1.06fr 0.94fr; gap: 12px; align-items: stretch; }}
    .aud-copy-col {{ display: flex; flex-direction: column; justify-content: space-between; gap: 8px; }}
    .aud-focus-strip {{ background: var(--black); color: var(--cream-light); padding: 6px 9px; font-family: var(--font-mono); font-size: 6.2pt; display: flex; flex-direction: column; gap: 2px; border-left: 3px solid var(--orange); }}
    .aud-focus-strip span {{ color: var(--orange); font-weight: 700; }}
    .aud-segments {{ display: flex; flex-direction: column; gap: 7px; }}
    .aud-seg {{ background: var(--cream-light); border-left: 3px solid var(--black); padding: 7px 8px; }}
    .seg-tag {{ display: block; font-family: var(--font-mono); font-size: 6pt; font-weight: 700; color: var(--vermilion); }}
    .aud-seg strong {{ display: block; font-size: 8pt; font-weight: 900; margin: 2px 0; }}
    .aud-seg p {{ font-size: 7.4pt; line-height: 1.38; color: var(--grey); }}
    .aud-art-col {{ display: flex; flex-direction: column; justify-content: space-between; gap: 8px; }}
    .aud-network-box {{ flex: 1; border: 1.5px solid var(--black); background: var(--cream-light); display: flex; align-items: center; overflow: hidden; }}
    .aud-stat-strip {{ display: grid; grid-template-columns: 1fr 1fr; gap: 7px; }}
    .aud-stat-strip div {{ background: var(--black); color: var(--cream-light); padding: 7px 8px; text-align: center; }}
    .aud-stat-strip strong {{ display: block; font-family: var(--font-mono); font-size: 13pt; color: var(--orange); }}
    .aud-stat-strip span {{ font-family: var(--font-mono); font-size: 5.8pt; }}

    /* PAGE 17: EVENT FLOW */
    .p17-wrap {{ flex: 1; padding: 8mm 11mm; display: flex; flex-direction: column; justify-content: space-between; gap: 9px; }}
    .p17-hdr {{ display: flex; justify-content: space-between; align-items: flex-end; gap: 10px; }}
    .timeline-board {{ flex: 1; display: flex; flex-direction: column; justify-content: space-between; border: 2px solid var(--black); background: var(--paper); padding: 8px 12px; }}
    .tl-row {{ display: grid; grid-template-columns: 98px 18px 1fr; gap: 10px; align-items: center; padding: 7px 0; border-bottom: 1px dashed rgba(1,1,1,0.25); }}
    .tl-row:last-child {{ border-bottom: none; }}
    .tl-time {{ font-family: var(--font-mono); font-size: 7.5pt; font-weight: 700; color: var(--black); background: var(--cream); border: 1px solid var(--black); padding: 4px 6px; text-align: center; }}
    .tl-node {{ display: flex; justify-content: center; }}
    .tl-node span {{ width: 10px; height: 10px; background: var(--vermilion); border: 2px solid var(--black); display: block; }}
    .tl-title-line {{ display: flex; justify-content: space-between; align-items: baseline; gap: 8px; margin-bottom: 2px; }}
    .tl-title-line strong {{ font-size: 9pt; font-weight: 900; }}
    .tl-loc {{ font-family: var(--font-mono); font-size: 6.4pt; font-weight: 700; color: var(--grey); }}
    .tl-sponsor-note {{ font-family: var(--font-mono); font-size: 6.3pt; color: var(--deep-red); font-weight: 700; }}
    .p17-footer-strip {{ display: flex; justify-content: space-between; font-family: var(--font-mono); font-size: 6.6pt; background: var(--cream-light); border: 1px solid var(--black); padding: 6px 9px; }}

    /* PAGE 19: PLATINUM TIER */
    .p19-wrap {{ flex: 1; padding: 8mm 11mm; display: flex; }}
    .tier-hero-card {{ flex: 1; border: 2px solid var(--black); background: var(--paper); box-shadow: 5px 5px 0 var(--black); display: flex; flex-direction: column; justify-content: space-between; }}
    .thc-top {{ background: var(--black); color: var(--cream-light); padding: 11px 14px; display: flex; justify-content: space-between; align-items: center; border-bottom: 3px solid var(--vermilion); }}
    .thc-kicker {{ font-family: var(--font-mono); font-size: 7pt; color: var(--orange); font-weight: 700; display: block; margin-bottom: 3px; }}
    .thc-title {{ font-size: 18pt; font-weight: 900; letter-spacing: -0.02em; }}
    .thc-price-box {{ text-align: right; }}
    .thc-price {{ font-family: var(--font-mono); font-size: 23pt; font-weight: 700; color: var(--orange); line-height: 1; }}
    .thc-verify {{ font-family: var(--font-mono); font-size: 5.8pt; color: var(--cream); }}
    .thc-roi-bar {{ background: var(--cream); border-bottom: 1.5px solid var(--black); padding: 7px 14px; display: flex; justify-content: space-between; align-items: center; font-size: 8pt; gap: 10px; }}
    .roi-pill {{ font-family: var(--font-mono); font-size: 6.5pt; font-weight: 700; background: var(--vermilion); color: #FFF; padding: 3px 8px; white-space: nowrap; }}
    .thc-cols {{ flex: 1; display: grid; grid-template-columns: repeat(3, 1fr); }}
    .thc-col {{ padding: 13px 13px; border-right: 1.5px solid var(--black); display: flex; flex-direction: column; gap: 10px; }}
    .thc-col:last-child {{ border-right: none; }}
    .tc-hdr {{ display: flex; align-items: center; gap: 7px; border-bottom: 1.5px solid var(--black); padding-bottom: 6px; }}
    .tc-num {{ font-family: var(--font-mono); font-size: 9pt; font-weight: 700; background: var(--black); color: var(--orange); padding: 2px 6px; }}
    .tc-hdr strong {{ font-family: var(--font-mono); font-size: 7.2pt; }}
    .thc-col ul {{ list-style: none; display: flex; flex-direction: column; gap: 10px; }}
    .thc-col li {{ font-size: 8.4pt; line-height: 1.48; padding-left: 10px; border-left: 2.5px solid var(--vermilion); }}
    .thc-footer-bar {{ background: var(--black); color: var(--cream-light); padding: 8px 14px; font-family: var(--font-mono); font-size: 6.6pt; display: flex; justify-content: space-between; align-items: center; gap: 8px; border-top: 2px solid var(--vermilion); }}
    .thc-footer-bar span {{ color: var(--orange); font-weight: 700; }}

    /* PAGE 20: GOLD & SILVER */
    .p20-wrap {{ flex: 1; padding: 8mm 11mm; display: flex; flex-direction: column; justify-content: space-between; gap: 10px; }}
    .dual-tiers-grid {{ flex: 1; display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
    .tier-panel {{ border: 2px solid var(--black); background: var(--paper); box-shadow: 4px 4px 0 var(--black); display: flex; flex-direction: column; }}
    .tp-head {{ background: var(--orange); color: var(--black); padding: 9px 11px; display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid var(--black); }}
    .tp-head-dark {{ background: var(--black); color: var(--cream-light); }}
    .tp-kicker {{ display: block; font-family: var(--font-mono); font-size: 6.2pt; font-weight: 700; }}
    .tp-head h3 {{ font-size: 13pt; font-weight: 900; }}
    .tp-price {{ text-align: right; font-family: var(--font-mono); }}
    .tp-price strong {{ display: block; font-size: 16pt; line-height: 1; }}
    .tp-price span {{ font-size: 5.5pt; opacity: 0.85; }}
    .tp-sec {{ padding: 10px 11px; border-bottom: 1px dashed rgba(1,1,1,0.25); }}
    .tp-sec:last-of-type {{ border-bottom: none; }}
    .tp-sec-lbl {{ display: block; font-family: var(--font-mono); font-size: 6.5pt; font-weight: 700; color: var(--vermilion); margin-bottom: 5px; }}
    .tp-sec ul {{ list-style: none; display: flex; flex-direction: column; gap: 5px; }}
    .tp-sec li {{ font-size: 8.1pt; line-height: 1.42; padding-left: 8px; border-left: 2px solid var(--black); }}
    .tp-foot {{ margin-top: auto; background: var(--cream); border-top: 1.5px solid var(--black); padding: 7px 11px; font-family: var(--font-mono); font-size: 6pt; display: flex; flex-direction: column; gap: 2px; }}
    .tp-foot span {{ color: var(--vermilion); font-weight: 700; }}
    .inkind-banner {{ background: var(--black); color: var(--cream-light); border: 2px solid var(--black); padding: 9px 12px; display: flex; justify-content: space-between; align-items: center; gap: 12px; }}
    .inkind-banner strong {{ display: block; font-size: 8.5pt; color: var(--orange); margin-bottom: 2px; }}
    .inkind-banner p {{ font-size: 7.5pt; color: var(--cream); }}
    .inkind-cta {{ font-family: var(--font-mono); font-size: 6.6pt; font-weight: 700; background: var(--vermilion); color: #FFF; padding: 6px 9px; white-space: nowrap; }}

    /* PAGE 21: COMPARISON MATRIX */
    .p21-wrap {{ flex: 1; padding: 7.5mm 11mm; display: flex; flex-direction: column; justify-content: space-between; gap: 9px; }}
    .sponsor-matrix {{ width: 100%; border-collapse: collapse; border: 2px solid var(--black); background: var(--paper); font-size: 7.7pt; }}
    .sponsor-matrix th {{ background: var(--black); color: var(--cream-light); font-family: var(--font-mono); font-size: 6.8pt; padding: 8px 8px; text-align: center; border: 1px solid var(--black); }}
    .sponsor-matrix th:first-child {{ text-align: left; width: 25%; }}
    .sponsor-matrix th.th-plat {{ background: var(--vermilion); color: #FFF; }}
    .sponsor-matrix td {{ padding: 7.5px 8px; border: 1px solid rgba(1,1,1,0.28); text-align: center; vertical-align: middle; line-height: 1.25; }}
    .sponsor-matrix td.m-feat {{ text-align: left; font-family: var(--font-mono); font-size: 6.8pt; font-weight: 700; background: var(--cream); }}
    .sponsor-matrix td.m-plat {{ background: #FFF8F6; font-weight: 700; }}
    .placement-block {{ border: 1.5px solid var(--black); background: var(--cream); padding: 9px 10px; }}
    .pb-hdr {{ display: flex; justify-content: space-between; align-items: center; font-family: var(--font-mono); font-size: 6.8pt; font-weight: 700; margin-bottom: 7px; }}
    .placement-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; }}
    .pl-node {{ background: var(--paper); border: 1px solid var(--black); padding: 6px 7px; }}
    .pl-node span {{ font-family: var(--font-mono); font-size: 6.5pt; font-weight: 700; color: var(--vermilion); margin-right: 5px; }}
    .pl-node strong {{ font-size: 7.4pt; font-weight: 900; }}
    .pl-node small {{ display: block; font-size: 6.5pt; color: var(--grey); margin-top: 1px; }}

    /* PAGE 22: WHY SPONSOR US */
    .p22-wrap {{ flex: 1; padding: 8mm 11mm; display: flex; flex-direction: column; justify-content: space-between; gap: 10px; }}
    .p22-hero-row {{ display: grid; grid-template-columns: 1.25fr 0.75fr; gap: 14px; align-items: center; }}
    .p22-art {{ height: 145px; display: flex; }}
    .why-grid-6 {{ flex: 1; display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: 1fr 1fr; border: 2px solid var(--black); background: var(--paper); }}
    .why-cell {{ padding: 13px 13px; border-right: 1.5px solid var(--black); border-bottom: 1.5px solid var(--black); display: flex; flex-direction: column; justify-content: flex-start; gap: 9px; }}
    .why-cell:nth-child(3n) {{ border-right: none; }}
    .why-cell:nth-child(n+4) {{ border-bottom: none; }}
    .wc-top {{ display: flex; justify-content: space-between; align-items: center; padding-bottom: 6px; border-bottom: 1px dashed rgba(1,1,1,0.22); }}
    .wc-num {{ font-family: var(--font-mono); font-size: 12pt; font-weight: 700; color: var(--vermilion); }}
    .why-cell h3 {{ font-size: 9.6pt; font-weight: 900; }}
    .why-cell p {{ font-size: 8.1pt; line-height: 1.44; color: var(--grey); }}

    /* PAGE 23: CONTACT US */
    .p23-wrap {{ flex: 1; padding: 8mm 11mm; display: flex; flex-direction: column; justify-content: space-between; gap: 10px; }}
    .p23-hero {{ display: grid; grid-template-columns: 1.22fr 0.78fr; gap: 14px; align-items: center; }}
    .p23-headline {{ font-size: 30pt; font-weight: 900; line-height: 0.92; letter-spacing: -0.04em; margin: 8px 0 8px; color: var(--cream-light); }}
    .p23-sub {{ font-size: 8.6pt; line-height: 1.45; color: var(--cream); margin-bottom: 9px; }}
    .verified-channels-box {{ border: 1px solid rgba(220,212,194,0.35); background: #121212; padding: 7px 10px; display: flex; flex-direction: column; gap: 4px; }}
    .verified-channels-box div {{ display: flex; justify-content: space-between; gap: 8px; font-family: var(--font-mono); font-size: 6.4pt; border-bottom: 1px dashed rgba(255,255,255,0.14); padding-bottom: 3px; }}
    .verified-channels-box div:last-child {{ border-bottom: none; padding-bottom: 0; }}
    .verified-channels-box span {{ color: var(--orange); font-weight: 700; }}
    .verified-channels-box strong {{ color: var(--cream-light); text-align: right; }}
    .p23-qr-col {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; align-items: center; }}
    .qr-card {{ background: var(--cream-light); color: var(--black); border: 2px solid var(--orange); padding: 9px; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; gap: 7px; }}
    .qr-svg {{ width: 100%; aspect-ratio: 1 / 1; padding: 3px; background: var(--cream-light); }}
    .qr-meta span {{ display: block; font-family: var(--font-mono); font-size: 5.8pt; color: var(--vermilion); font-weight: 700; }}
    .qr-meta strong {{ font-family: var(--font-mono); font-size: 6.8pt; }}
    .team-contacts-section {{ border: 1.5px solid rgba(220,212,194,0.38); padding: 8px 10px; background: #101010; }}
    .tcs-hdr {{ display: flex; justify-content: space-between; align-items: center; font-family: var(--font-mono); font-size: 6.5pt; font-weight: 700; margin-bottom: 7px; color: var(--cream-light); }}
    .team-contacts-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
    .tc-card {{ border: 1px solid rgba(220,212,194,0.28); padding: 7px 8px; background: #181715; }}
    .tc-role {{ display: block; font-family: var(--font-mono); font-size: 5.7pt; color: var(--orange); margin-bottom: 3px; }}
    .tc-card strong {{ display: block; font-size: 7.8pt; color: var(--cream-light); margin-bottom: 2px; }}
    .tc-card span:last-child {{ font-family: var(--font-mono); font-size: 6.4pt; color: var(--cream); }}
    .backcover-logos {{ display: flex; justify-content: space-between; align-items: center; border-top: 1.5px solid var(--vermilion); padding-top: 7px; }}
    .bcl-left {{ display: flex; gap: 8px; }}
    .bcl-badge {{ background: var(--cream-light); color: var(--black); padding: 3px 8px; display: flex; align-items: center; gap: 6px; font-family: var(--font-mono); font-size: 6.4pt; font-weight: 700; }}
    .bcl-badge img {{ width: 18px; height: 18px; object-fit: contain; }}
    .bcl-right {{ font-family: var(--font-mono); font-size: 6.5pt; color: var(--muted); }}
  </style>
</head>
<body>
  <main class="deck-root">
    {''.join(pages_html)}
  </main>
</body>
</html>
"""
    return full_html


def find_browser() -> str:
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    raise FileNotFoundError("No Chromium browser (Edge/Chrome) found for headless PDF generation.")


def main() -> None:
    html_path = BASE_DIR / "sponsorship-brochure.html"
    pdf_out_public = ROOT_DIR / "public" / "assets" / "sponsorship-deck.pdf"
    pdf_out_public.parent.mkdir(parents=True, exist_ok=True)

    html = build_html()
    html_path.write_text(html, encoding="utf-8")
    print(f"Wrote editable source: {html_path}")

    browser = find_browser()
    file_url = html_path.resolve().as_uri()
    cmd = [
        browser,
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_out_public}",
        "--virtual-time-budget=6000",
        file_url,
    ]
    print("Rendering PDF via:", browser)
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if res.returncode != 0:
        print("STDERR:", res.stderr)
        sys.exit(res.returncode)

    if not pdf_out_public.exists() or pdf_out_public.stat().st_size == 0:
        print("Error: output PDF missing or empty")
        sys.exit(1)

    print(f"Generated PDF: {pdf_out_public} ({pdf_out_public.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
