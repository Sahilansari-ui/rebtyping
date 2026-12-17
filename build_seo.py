import os
import html
from datetime import datetime, timezone

BASE_URL = "https://sahilansari-ui.github.io/rebtyping"
RESUME_URL = "https://sahilansari-ui.github.io/resumebiodata/"
RESIZER_URL = "https://sahilansari-ui.github.io/sarkariphotoresizer/"
NOTEPRESS_URL = "https://sahilansari-ui.github.io/notepress/"
BRAND_NAME = "Reb ToolBox"
TELEGRAM_CHANNEL_URL = "https://t.me/rebtoolbox_in"

AD_CODE = """
<script async fetchpriority="high" data-cfasync="false" src="https://bauval.org/21/92cb693e2ae158b574c618b404f75177"></script>
<div id="container-92cb693e2ae158b574c618b404f75177"></div>
"""

# 18 Typing Test Topics + 12 Exam Calculator Topics = 30 SEO Pages
TOPICS = [
    ("ssc-cgl-dest-typing-test-online-free", "SSC CGL DEST Typing Test 2027 (15 Min Free)", "SSC CGL DEST", "15 Min • 2000 Keystrokes", "27-35 WPM • Error % Check", "Practice official-style SSC CGL Data Entry Speed Test with instant Net WPM and error percentage."),
    ("ssc-chsl-typing-test-35-wpm-online", "SSC CHSL 35 WPM Typing Test Online 2027", "SSC CHSL", "15 Min • 35 WPM Target", "Live Word Highlighting", "Build exam-ready 35 WPM speed for SSC CHSL LDC & JSA skill test completely free."),
    ("rrb-ntpc-typing-test-backspace-lock", "RRB NTPC Typing Test 2027 (Backspace Lock)", "RRB NTPC", "10 Min • 30 WPM Target", "Strict Backspace Disabled", "Practice Railway NTPC typing with real exam Backspace Lock mode so mistakes stay under 5%."),
    ("high-court-clerk-typing-test-online-free", "High Court & Judicial Clerk Typing Test 2027", "HIGH COURT", "10 Min • 35 WPM Legal", "Backspace Lock Option", "Prepare for Allahabad, Delhi, Patna & State High Court clerical typing tests free."),
    ("up-police-computer-operator-typing-test", "UP Police Computer Operator Typing Test 2027", "UP POLICE", "15 Min • 30-35 WPM", "Instant Accuracy Report", "Practice English typing speed for UP Police Computer Operator and ASI Clerk skill tests."),
    ("delhi-police-hcm-typing-test-online", "Delhi Police HCM Typing Test Free 2027", "DELHI POLICE 2027", "10 Min • 30+ WPM", "Net Speed & Mistakes", "Check exact Net WPM and accuracy for Delhi Police Head Constable Ministerial typing test."),
    ("1-minute-english-typing-speed-test-free", "1 Minute Quick Typing Speed Test Free 2027", "1-MIN SPEED", "60 Seconds Instant Test", "WPM + Accuracy Score", "Check your live English typing speed in 60 seconds with zero login on phone or PC."),
    ("5-minute-typing-test-wpm-accuracy", "5 Minute Typing Test with Error % 2027", "5-MIN TEST", "5 Min Practice Mode", "Gross & Net WPM Formula", "Ideal 5-minute daily warmup typing test for SSC, Banking and office data entry jobs."),
    ("10-minute-exam-typing-test-online-free", "10 Minute Sarkari Exam Typing Test 2027", "10-MIN EXAM", "10 Min Exam Timer", "Optional Backspace Lock", "Full 10-minute stamina typing test built for RRB NTPC, Court and State Clerk exams."),
    ("15-minute-ssc-typing-practice-online", "15 Minute SSC Typing Endurance Test 2027", "15-MIN SSC", "15 Min Full Simulation", "Zero Popup Clean UI", "Build 15-minute non-stop typing stamina and track exact keystrokes for SSC skill exams."),
    ("data-entry-number-typing-speed-test", "Data Entry & Number Pad Typing Drill 2027", "DATA ENTRY", "Digits, Dates & Codes", "Office & GST Practice", "Improve speed on invoice numbers, weights, dates and alphanumeric codes for office jobs."),
    ("typing-test-without-backspace-practice", "No-Backspace Strict Typing Practice 2027", "BACKSPACE LOCK", "Delete Key Disabled", "Mobile & PC Supported", "Break the backspace habit and boost accuracy for strict government typing exams."),
    ("crpf-bsf-cisf-hcm-typing-test-online", "CRPF, BSF & CISF HCM Typing Test 2027", "DEFENCE HCM", "10 Min • 35 WPM Target", "Error % Calculator", "Practice Paramilitary Head Constable Ministerial English typing test with exact error limit."),
    ("dsssb-ldc-junior-assistant-typing-test", "DSSSB LDC & Junior Assistant Typing Test 2027", "DSSSB CLERK", "10 Min • 35 WPM Goal", "Clean Distraction-Free UI", "Practice DSSSB clerical skill test passages and measure exact Net WPM automatically."),
    ("bihar-ssc-inter-level-typing-test-free", "Bihar SSC Inter Level Typing Test Free 2027", "BIHAR SSC", "10 Min • 30-35 WPM", "Instant Pass/Fail Check", "Daily English typing test for BSSC Inter Level and Beltron DEO exam aspirants."),
    ("court-legal-paragraph-typing-practice", "Legal & Court Order Typing Practice 2027", "LEGAL TYPING", "Court Style Vocabulary", "High Accuracy Focus", "Practice real judicial and administrative terminology to clear court typing tests easily."),
    ("office-job-english-typing-test-30-wpm", "Office & Back-Office 30 WPM Typing Test 2027", "OFFICE JOB", "30-40 WPM Job Check", "Resume Speed Verification", "Test and improve your English typing speed before office executive and DEO interviews."),
    ("mobile-otg-keyboard-typing-test-online", "Mobile OTG Keyboard Typing Test Free 2027", "MOBILE OTG", "Phone Chrome Friendly", "Fast Auto-Scroll Passage", "Practice SSC and RRB typing on Android phone using an OTG keyboard — zero app needed."),
    ("sarkari-form-age-calculator-cutoff-date", "Sarkari Form Age Calculator 2027 (Cut-Off Date)", "AGE CALCULATOR", "Exact Years, Months, Days", "18-27 / 30 Eligibility Check", "Calculate exact age as on official SSC, UPSC, Police or Railway notification cut-off date."),
    ("ssc-cgl-chsl-age-limit-calculator-2026-2027", "SSC CGL & CHSL Age Limit Calculator 2027", "SSC AGE CHECK", "01 Aug / 01 Jan Presets", "Instant Eligibility Status", "Verify if your Date of Birth fits SSC 18-27, 18-30 or 18-32 age criteria accurately."),
    ("rrb-railway-age-eligibility-calculator", "Railway RRB NTPC & Group D Age Calculator 2027", "RRB AGE CHECK", "Exact Day-by-Day Age", "Zero Confusion Result", "Check your exact age in years, months and days before filling Railway recruitment forms."),
    ("up-police-agniveer-age-calculator-online", "Police & Agniveer Age Limit Calculator 2027", "DEFENCE AGE", "Min & Max Limit Checker", "100% Free Offline Tool", "Verify exact DOB eligibility for UP Police, Delhi Police, NDA, CDS and Agniveer forms."),
    ("ssc-negative-marking-score-calculator", "SSC Negative Marking Score Calculator 2027", "SSC MARKS", "+2 Right / -0.50 Wrong", "Raw Score & Accuracy %", "Enter right and wrong answers from your SSC answer key to get exact raw marks instantly."),
    ("neet-ug-marks-negative-marking-calculator", "NEET UG Score & Negative Marking Calculator 2027", "NEET SCORE", "+4 Right / -1 Wrong (720)", "Instant Percentage & Acc.", "Calculate your exact NEET UG raw score out of 720 marks right after matching the answer key."),
    ("upsc-prelims-negative-marking-calculator", "UPSC Prelims 1/3 Negative Marking Calculator 2027", "UPSC SCORE", "+2 Right / -0.67 Wrong", "GS Paper 1 Score Check", "Calculate exact UPSC CSE & NDA 1/3rd negative marking marks in 5 seconds."),
    ("banking-ibps-rrb-score-calculator-online", "IBPS, SBI & RRB 0.25 Negative Marking Tool 2027", "BANK / RRB", "+1 Right / -0.25 Wrong", "Attempt Accuracy Meter", "Check exact sectional and overall raw marks for IBPS PO, SBI Clerk and RRB exams."),
    ("10th-12th-marks-percentage-calculator", "10th & 12th Marks Percentage Calculator 2027", "MARKS TO %", "Exact 2-Decimal %", "Division Auto-Check", "Calculate exact board exam marks percentage accurately for college and Sarkari forms."),
    ("cbse-cgpa-to-percentage-calculator-9-5", "CGPA to Percentage Calculator 2027 (x 9.5 / 10)", "CGPA TO %", "CBSE, AICTE & Univ Modes", "Exact Form-Ready Value", "Convert your 10-point CGPA into exact percentage for job resumes and govt applications."),
    ("graduation-marks-percentage-converter", "Graduation & Diploma Marks % Calculator 2027", "GRADUATION %", "Semester Total Support", "Zero Rounding Error", "Find exact aggregate percentage for B.A, B.Sc, B.Com, B.Tech and Diploma online forms."),
    ("all-in-one-sarkari-exam-calculator-hub", "All-in-One Sarkari Exam Calculator Hub 2027", "EXAM TOOLS", "Age + Negative + CGPA", "100% Private Browser Tool", "Free student toolkit combining exact cut-off age, negative marking and marks % calculators."),
]

CSS = """
*{box-sizing:border-box;margin:0;padding:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
body{background:#f8fafc;color:#0f172a;line-height:1.65;padding:18px}
.wrap{max-width:780px;margin:0 auto}
.topbar{display:flex;justify-content:space-between;align-items:center;padding:12px 0 20px;border-bottom:1px solid #e2e8f0;gap:12px;flex-wrap:wrap}
.brand{font-weight:800;font-size:18px;color:#0284c7;text-decoration:none}
.navs{display:flex;gap:14px;flex-wrap:wrap}
.navlink{color:#475569;text-decoration:none;font-size:13.5px;font-weight:600}
.navlink:hover{color:#0284c7}
.hero{background:linear-gradient(145deg,#ffffff,#f0f9ff);border:1px solid #bae6fd;border-radius:20px;padding:30px 22px;margin:22px 0;text-align:center;box-shadow:0 10px 30px rgba(2,132,199,0.06)}
.badge{display:inline-block;background:#e0f2fe;color:#0369a1;border:1px solid #7dd3fc;font-size:12px;font-weight:800;padding:5px 14px;border-radius:99px;letter-spacing:.5px;margin-bottom:12px}
h1{font-size:28px;color:#0f172a;line-height:1.25;margin-bottom:12px}
.sub{color:#475569;font-size:15px;margin-bottom:22px}
.cta{display:inline-block;background:#0284c7;color:#ffffff;font-weight:800;font-size:16px;padding:14px 28px;border-radius:12px;text-decoration:none;box-shadow:0 8px 20px rgba(2,132,199,0.24)}
.tgbtn{display:inline-block;margin-top:12px;background:#0f172a;color:#ffffff;font-weight:700;font-size:13.5px;padding:10px 20px;border-radius:10px;text-decoration:none}
.adbox{margin:20px 0;padding:12px;background:#ffffff;border:1px solid #e2e8f0;border-radius:14px;text-align:center}
.specs{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:20px 0}
.card{background:#ffffff;border:1px solid #e2e8f0;border-radius:14px;padding:16px}
.card h3{font-size:12px;color:#64748b;text-transform:uppercase;margin-bottom:6px;letter-spacing:.5px}
.card p{font-size:16px;font-weight:700;color:#0f172a}
.box{background:#ffffff;border:1px solid #e2e8f0;border-radius:16px;padding:22px;margin:18px 0}
.box h2{font-size:19px;color:#0f172a;margin-bottom:12px}
.box ol{padding-left:20px;color:#334155}
.box li{margin-bottom:8px}
.promo{background:linear-gradient(135deg,#eef2ff,#ffffff);border:1px solid #c7d2fe;border-radius:16px;padding:20px;margin:22px 0;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:14px}
.promo h3{color:#3730a3;font-size:16px;margin-bottom:4px}
.promo p{color:#334155;font-size:14px}
.promo a{background:#4f46e5;color:#ffffff;font-weight:700;padding:10px 18px;border-radius:10px;text-decoration:none;font-size:13.5px;white-space:nowrap}
.rel{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.rel a{display:block;background:#f8fafc;border:1px solid #e2e8f0;color:#0284c7;padding:12px;border-radius:10px;text-decoration:none;font-size:13.5px;font-weight:600}
footer{text-align:center;color:#64748b;font-size:12px;padding:24px 0;line-height:1.6}
@media(max-width:600px){.specs,.rel{grid-template-columns:1fr}h1{font-size:23px}}
"""

def main():
    os.makedirs("pages", exist_ok=True)
    today_iso = datetime.now(timezone.utc).date().isoformat()
    urls = [f"{BASE_URL}/"]

    tg_html = f'<br><a class="tgbtn" href="{html.escape(TELEGRAM_CHANNEL_URL)}" target="_blank" rel="noopener">Join {BRAND_NAME} Telegram (Daily Free Exam Tools) &rarr;</a>'
    ad_html = f'<div class="adbox"><div style="font-size:10px;text-transform:uppercase;letter-spacing:1px;color:#94a3b8;margin-bottom:6px;">Sponsored</div>{AD_CODE}</div>'

    for i, (slug, title, badge, spec1, spec2, desc_line) in enumerate(TOPICS):
        page_url = f"{BASE_URL}/pages/{slug}.html"
        urls.append(page_url)
        is_calc = any(k in slug for k in ("age", "negative", "score", "marks", "cgpa", "calculator"))

        related_links = []
        for offset in (1, 2, 3, 4):
            r_slug, r_title = TOPICS[(i + offset) % len(TOPICS)][:2]
            related_links.append(f'<a href="{r_slug}.html">{html.escape(r_title)} &rarr;</a>')

        cta_label = "Open Free Exam Calculators Now &rarr;" if is_calc else "Start Free Exam Typing Test Now &rarr;"
        step_title = f"How to Use {html.escape(badge)} Tool" if is_calc else f"How to Clear {html.escape(badge)} Skill Test"

        if is_calc:
            steps_html = """
        <li>Tap <strong>Open Free Exam Calculators Now</strong> above and switch to the <strong>Age &amp; Score Calculators</strong> tab.</li>
        <li>Pick your exam preset (SSC, NEET, UPSC, RRB/Banking, or official cut-off date) in 1 click.</li>
        <li>Enter your DOB, right/wrong answers, or marks to see instant exact results.</li>
        <li>100% browser-based &mdash; zero login, zero tracking, and zero data saved anywhere.</li>
            """
        else:
            steps_html = f"""
        <li>Tap <strong>Start Free Exam Typing Test Now</strong> above and choose your exam preset (<strong>{html.escape(badge)}</strong>).</li>
        <li>Turn ON <strong>Backspace Lock</strong> if practicing for RRB NTPC, High Court, or strict clerical skill tests.</li>
        <li>Start typing inside the input box &mdash; timer, live Net WPM, accuracy and error % start automatically.</li>
        <li>Review your instant Qualified / Keep Practicing scorecard and practice 10 minutes daily.</li>
            """

        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)} — {BRAND_NAME}</title>
  <meta name="description" content="{html.escape(desc_line)} {html.escape(spec1)}, {html.escape(spec2)}. 100% Free browser tool by {BRAND_NAME}.">
  <link rel="canonical" href="{page_url}">
  <meta property="og:title" content="{html.escape(title)} — Free Online Tool">
  <meta property="og:description" content="{html.escape(desc_line)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{page_url}">
  <style>{CSS}</style>
</head>
<body>
  <div class="wrap">
    <div class="topbar">
      <a class="brand" href="../index.html">rebtyping &bull; {BRAND_NAME}</a>
      <div class="navs">
        <a class="navlink" href="{RESUME_URL}">Resume Maker</a>
        <a class="navlink" href="{RESIZER_URL}">Photo Resizer</a>
        <a class="navlink" href="{NOTEPRESS_URL}">NotePress PDF</a>
      </div>
    </div>

    <div class="hero">
      <div class="badge">{html.escape(badge)} &bull; 100% FREE</div>
      <h1>{html.escape(title)}</h1>
      <p class="sub">{html.escape(desc_line)} Zero Login &bull; Zero Ads Clutter &bull; 100% Private Browser Tool.</p>
      <a class="cta" href="../index.html">{cta_label}</a>
      {tg_html}
    </div>

    {ad_html}

    <div class="specs">
      <div class="card">
        <h3>Exam Standard / Mode</h3>
        <p>{html.escape(spec1)}</p>
      </div>
      <div class="card">
        <h3>Key Feature</h3>
        <p>{html.escape(spec2)}</p>
      </div>
    </div>

    <div class="box">
      <h2>{step_title}</h2>
      <ol>{steps_html}</ol>
    </div>

    <div class="promo">
      <div>
        <h3>Free Zero-Watermark Resume Ya Shaadi Biodata Banana Hai?</h3>
        <p>Phone se 2 minute mein clean A4 Job Resume ya Marriage Biodata PDF banao — bina login aur bina fees!</p>
      </div>
      <a href="{RESUME_URL}">Try RebResume Free &rarr;</a>
    </div>

    <div class="box">
      <h2>More Free Typing Tests &amp; Exam Calculators</h2>
      <div class="rel">
        {''.join(related_links)}
      </div>
    </div>

    <footer>
      &copy; 2026-2027 {BRAND_NAME} &bull; rebtyping Free Practice Utility<br>
      100% Client-Side Browser Tool: Zero file uploads and zero server data storage. Independent educational practice tool &mdash; not affiliated with SSC, RRB, NTA, UPSC, High Courts, or any government body.
    </footer>
  </div>
  <script src="https://sahilansari-ui.github.io/share-widget.js" defer></script>
</body>
</html>
"""
        with open(os.path.join("pages", f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(page_html)

    sm_entries = []
    for idx, u in enumerate(urls):
        prio = "1.0" if idx == 0 else "0.8"
        sm_entries.append(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{today_iso}</lastmod>\n    <priority>{prio}</priority>\n  </url>")

    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(sm_entries) + "\n</urlset>\n")

    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")

    print(f"Built {len(TOPICS)} rebtyping SEO pages + sitemap.xml + robots.txt.")

if __name__ == "__main__":
    main()
