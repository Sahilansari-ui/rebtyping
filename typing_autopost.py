import html
import io
import json
import os
import sys
import textwrap
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from PIL import Image, ImageDraw, ImageFont, ImageOps

BASE_URL = "https://sahilansari-ui.github.io/rebtyping"
RESUME_URL = "https://sahilansari-ui.github.io/resumebiodata/"
BRAND_NAME = "Reb ToolBox"
MAX_POSTS_PER_DAY = 2

# 30 Topics x 9 Hooks = 270 Unique Posts (135 Days Zero-Repeat at 2/day)
TOPICS = [
    ("ssc-cgl-dest-typing-test-online-free", "SSC CGL DEST Typing Test", "SSC CGL DEST", "15 Min • 2000 Keys", "Exact Error % Check"),
    ("sarkari-form-age-calculator-cutoff-date", "Sarkari Form Age Calculator", "AGE CALCULATOR", "Exact Yrs, Months, Days", "Cut-Off Eligibility"),
    ("rrb-ntpc-typing-test-backspace-lock", "RRB NTPC Backspace Lock Test", "RRB NTPC", "10 Min • 30 WPM Goal", "Backspace Disabled"),
    ("ssc-negative-marking-score-calculator", "SSC Negative Marking Calculator", "SSC MARKS", "+2 Right / -0.5 Wrong", "Instant Raw Score"),
    ("ssc-chsl-typing-test-35-wpm-online", "SSC CHSL 35 WPM Typing Test", "SSC CHSL", "15 Min • 35 WPM", "Live Word Highlight"),
    ("neet-ug-marks-negative-marking-calculator", "NEET UG 720 Score Calculator", "NEET SCORE", "+4 Right / -1 Wrong", "Accuracy & % Check"),
    ("high-court-clerk-typing-test-online-free", "High Court Clerk Typing Test", "HIGH COURT", "10 Min • 35 WPM Legal", "Backspace Lock Mode"),
    ("cbse-cgpa-to-percentage-calculator-9-5", "CGPA to Percentage Converter", "CGPA TO %", "x 9.5 & x 10 Formula", "Exact Form Value"),
    ("up-police-computer-operator-typing-test", "UP Police Typing Skill Test", "UP POLICE", "15 Min • 30-35 WPM", "Instant Scorecard"),
    ("upsc-prelims-negative-marking-calculator", "UPSC 1/3 Negative Marking Tool", "UPSC SCORE", "+2 Right / -0.67 Wrong", "GS Paper 1 Marks"),
    ("1-minute-english-typing-speed-test-free", "1 Minute Speed Check Online", "1-MIN SPEED", "60 Seconds Warmup", "Net & Gross WPM"),
    ("ssc-cgl-chsl-age-limit-calculator-2026", "SSC Age Limit Checker 2026-27", "SSC AGE CHECK", "01 Aug / 01 Jan Presets", "18-27 / 30 Check"),
    ("delhi-police-hcm-typing-test-online", "Delhi Police HCM Typing Test", "DELHI POLICE", "10 Min • 30+ WPM", "Zero Popup Clean UI"),
    ("banking-ibps-rrb-score-calculator-online", "IBPS & RRB 0.25 Score Tool", "BANK / RRB", "+1 Right / -0.25 Wrong", "Attempt Accuracy %"),
    ("typing-test-without-backspace-practice", "No-Backspace Typing Challenge", "BACKSPACE LOCK", "Delete Key Locked", "Build True Accuracy"),
    ("10th-12th-marks-percentage-calculator", "10th & 12th Marks % Calculator", "MARKS TO %", "Exact 2-Decimal %", "Division Auto-Check"),
    ("10-minute-exam-typing-test-online-free", "10 Minute Exam Typing Test", "10-MIN EXAM", "Full Stamina Timer", "RRB & Court Ready"),
    ("rrb-railway-age-eligibility-calculator", "Railway RRB Age Calculator", "RRB AGE CHECK", "Exact Cut-Off Age", "No Calculation Mistake"),
    ("data-entry-number-typing-speed-test", "Data Entry & Numbers Drill", "DATA ENTRY", "Digits, GST & Dates", "Office Job Practice"),
    ("up-police-agniveer-age-calculator-online", "Police & Agniveer Age Checker", "DEFENCE AGE", "Min & Max Limit Tool", "100% Private Browser"),
    ("15-minute-ssc-typing-practice-online", "15 Minute SSC Endurance Test", "15-MIN SSC", "Full DEST Simulation", "Tracks Keystrokes"),
    ("graduation-marks-percentage-converter", "Graduation Marks % Calculator", "GRADUATION %", "Aggregate Form Value", "Zero Rounding Error"),
    ("crpf-bsf-cisf-hcm-typing-test-online", "CRPF & BSF HCM Typing Test", "DEFENCE HCM", "10 Min • 35 WPM", "Pass/Fail Verdict"),
    ("5-minute-typing-test-wpm-accuracy", "5 Minute Daily Typing Warmup", "5-MIN TEST", "Net WPM + Error %", "No Login Required"),
    ("dsssb-ldc-junior-assistant-typing-test", "DSSSB LDC Clerk Typing Test", "DSSSB CLERK", "10 Min • 35 WPM", "Clean Light UI"),
    ("bihar-ssc-inter-level-typing-test-free", "Bihar SSC Typing Skill Test", "BIHAR SSC", "10 Min • 30-35 WPM", "Free Online Practice"),
    ("court-legal-paragraph-typing-practice", "Court Legal Paragraph Practice", "LEGAL TYPING", "Judicial Vocabulary", "High Accuracy Focus"),
    ("office-job-english-typing-test-30-wpm", "Office Job 30 WPM Speed Test", "OFFICE JOB", "30-40 WPM Check", "Interview Prep Tool"),
    ("mobile-otg-keyboard-typing-test-online", "Mobile OTG Keyboard Typing", "MOBILE OTG", "Phone Chrome Ready", "Auto-Scroll Text"),
    ("all-in-one-sarkari-exam-calculator-hub", "Sarkari Exam Calculator Hub", "EXAM TOOLS", "Age + Negative + CGPA", "100% Free Forever"),
]

HOOKS = [
    ("Free {topic} — Official Exam Style", "Practice {topic} in clean light UI with exact WPM, error % and instant results."),
    ("Check {topic} in 10 Seconds Free", "Zero login, zero clutter, 100% browser private — try {topic} right now."),
    ("Best Free {topic} (No Paid Lock)", "Stop using slow ad-heavy sites — get fast, accurate {topic} on phone or PC."),
    ("Daily Practice: {topic} Online", "10 minutes daily builds exam confidence — start your free {topic} today."),
    ("Exact Formula {topic} Tool Free", "Built specially for Indian SSC, RRB, Court & NEET aspirants — try {topic}."),
    ("Phone & PC Ready {topic} Free", "Clean distraction-free design with instant scorecards for {topic}."),
    ("Exam-Ready {topic} — Zero Fees", "Real exam timer, backspace lock & instant calculations inside {topic}."),
    ("Smart Student Tool: {topic}", "Save time and avoid silly form or exam mistakes with free {topic}."),
    ("Clear Your Goal with {topic}", "Track real progress daily with zero signups using {topic} by Reb ToolBox."),
]

AI_SCENES = [
    "bright clean minimalist study desk with mechanical keyboard, sleek laptop, notebook, coffee mug and warm morning sunlight through window, crisp vertical editorial workspace photo",
    "focused Indian college student practicing typing on a white laptop at a bright sunlit study table with neat notes and small indoor plant, clean modern vertical lifestyle photography",
    "bright aesthetic overhead flatlay of modern white keyboard, study timer, clean graph notebook, blue pen and pastel desk mat in natural daylight, sharp vertical photo",
    "bright sunlit modern study room desk with clean monitor showing tidy workspace, glasses and motivational clean vibe, airy minimal vertical lifestyle photography",
]

TG_OPENERS = [
    "⌨️ <b>SSC / RRB / Court Typing Test Ab Bilkul Free!</b>",
    "🧮 <b>Sarkari Form Age &amp; Negative Marking Exact Check Karo!</b>",
    "🔥 <b>Real Exam Backspace Lock Mode + Instant WPM!</b>",
    "🎯 <b>Roz 10 Minute Practice = 35+ WPM Pakka!</b>",
    "✨ <b>Zero Login • Zero App • Phone &amp; PC Ready!</b>",
]

LIGHT_THEMES = [
    ("#f0f9ff", "#0284c7", "#0c4a6e", "#ffffff"),
    ("#ecfdf5", "#059669", "#064e3b", "#ffffff"),
    ("#eef2ff", "#4f46e5", "#312e81", "#ffffff"),
    ("#fffbeb", "#d97706", "#78350f", "#ffffff"),
]

def load_font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)

def fetch_ai_background(scene_prompt, seed):
    url = (
        "https://image.pollinations.ai/prompt/"
        + urllib.parse.quote(scene_prompt)
        + f"?width=1000&height=1500&seed={seed}&nologo=true"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; RebToolBox/2.0)"})
    try:
        with urllib.request.urlopen(req, timeout=28) as resp:
            raw = resp.read()
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        if im.width >= 400 and im.height >= 400:
            resample = getattr(Image, "Resampling", Image).LANCZOS
            return ImageOps.fit(im, (1000, 1500), method=resample)
    except Exception as e:
        print(f"AI image fallback triggered (safe): {e}")
    return None

def render_ai_lifestyle(bg, badge, headline, spec1, spec2):
    overlay = Image.new("RGBA", (1000, 1500), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(0, 230):
        alpha = int(155 * (1 - y / 230))
        od.line([(0, y), (1000, y)], fill=(15, 23, 42, alpha))
    for y in range(640, 1500):
        alpha = int(235 * min(1.0, (y - 640) / 440))
        od.line([(0, y), (1000, y)], fill=(15, 23, 42, alpha))

    img = Image.alpha_composite(bg.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(img)

    f_badge = load_font(28, bold=True)
    f_title = load_font(62, bold=True)
    f_sub = load_font(34, bold=False)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rounded_rectangle([58, 56, 475, 120], radius=32, fill="#ffffff")
    draw.text((88, 72), badge, fill="#0369a1", font=f_badge)
    draw.rounded_rectangle([685, 56, 942, 120], radius=32, fill="#0284c7")
    draw.text((718, 72), BRAND_NAME, fill="#ffffff", font=f_badge)

    draw.rounded_rectangle([58, 785, 650, 847], radius=16, fill="#38bdf8")
    draw.text((84, 800), spec1[:28].upper(), fill="#082f49", font=f_badge)

    lines = textwrap.wrap(headline, width=20)[:3]
    y = 875
    for line in lines:
        draw.text((58, y), line, fill="#ffffff", font=f_title)
        y += 80

    draw.text((58, max(1130, y + 18)), f"{spec2} • 100% Free & Offline", fill="#e2e8f0", font=f_sub)
    draw.rounded_rectangle([58, 1255, 942, 1365], radius=24, fill="#ffffff")
    draw.text((195, 1290), "OPEN rebtyping FREE ->", fill="#0c4a6e", font=f_cta)
    draw.text((220, 1405), "sahilansari-ui.github.io/rebtyping", fill="#cbd5e1", font=f_url)
    return img

def render_comparison_card(badge, headline, spec1, spec2):
    img = Image.new("RGB", (1000, 1500), "#f8fafc")
    draw = ImageDraw.Draw(img)

    f_badge = load_font(28, bold=True)
    f_title = load_font(54, bold=True)
    f_lbl = load_font(30, bold=True)
    f_txt = load_font(28, bold=False)
    f_big = load_font(38, bold=True)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rectangle([0, 0, 1000, 340], fill="#ffffff")
    draw.line([(0, 340), (1000, 340)], fill="#e2e8f0", width=3)
    draw.rounded_rectangle([55, 45, 460, 105], radius=30, fill="#e0f2fe", outline="#0284c7", width=2)
    draw.text((82, 60), badge, fill="#0369a1", font=f_badge)
    draw.text((715, 60), BRAND_NAME, fill="#475569", font=f_badge)

    lines = textwrap.wrap(headline, width=23)[:3]
    y = 130
    for line in lines:
        draw.text((55, y), line, fill="#0f172a", font=f_title)
        y += 66

    draw.rounded_rectangle([55, 385, 480, 960], radius=26, fill="#fff1f2", outline="#fda4af", width=4)
    draw.rounded_rectangle([85, 415, 415, 475], radius=14, fill="#e11d48")
    draw.text((108, 429), "OLD TEST SITES", fill="#ffffff", font=f_lbl)
    draw.rounded_rectangle([85, 515, 450, 720], radius=16, fill="#ffffff", outline="#fecdd3", width=2)
    draw.text((110, 560), "Cluttered UI &", fill="#9f1239", font=f_lbl)
    draw.text((110, 610), "Wrong WPM Rule", fill="#e11d48", font=f_lbl)
    draw.text((110, 665), "No Backspace Lock", fill="#be123c", font=f_txt)
    draw.text((88, 775), "x  Forced Login", fill="#9f1239", font=f_txt)
    draw.text((88, 825), "x  Paid Exam Mode", fill="#9f1239", font=f_txt)
    draw.text((88, 875), "x  Lag on Mobile", fill="#9f1239", font=f_txt)

    draw.rounded_rectangle([520, 385, 945, 960], radius=26, fill="#ffffff", outline="#0284c7", width=5)
    draw.rounded_rectangle([550, 415, 895, 475], radius=14, fill="#0284c7")
    draw.text((578, 429), "rebtyping FREE", fill="#ffffff", font=f_lbl)
    draw.rounded_rectangle([550, 515, 915, 720], radius=16, fill="#f0f9ff", outline="#38bdf8", width=3)
    draw.text((575, 560), "EXAM ACCURATE", fill="#0c4a6e", font=f_lbl)
    draw.text((575, 615), spec1[:24], fill="#0369a1", font=f_txt)
    draw.text((575, 665), spec2[:24], fill="#0369a1", font=f_txt)
    draw.text((552, 775), "✓  Backspace Lock", fill="#047857", font=f_txt)
    draw.text((552, 825), "✓  Age & Score Tools", fill="#047857", font=f_txt)
    draw.text((552, 875), "✓  100% Free Forever", fill="#047857", font=f_txt)

    draw.rounded_rectangle([55, 1005, 945, 1170], radius=24, fill="#f0f9ff", outline="#0284c7", width=3)
    draw.text((88, 1030), "Typing Test + Age & Negative Marking", fill="#0c4a6e", font=f_big)
    draw.text((88, 1098), "SSC • RRB NTPC • High Court • NEET • UPSC Ready", fill="#0369a1", font=f_txt)

    draw.rounded_rectangle([55, 1215, 945, 1335], radius=24, fill="#0284c7")
    draw.text((195, 1254), "START FREE PRACTICE ->", fill="#ffffff", font=f_cta)
    draw.text((220, 1385), "sahilansari-ui.github.io/rebtyping", fill="#475569", font=f_url)
    return img

def render_clean_sky_card(badge, headline, spec1, spec2):
    img = Image.new("RGB", (1000, 1500), "#f0f9ff")
    draw = ImageDraw.Draw(img)

    draw.rounded_rectangle([38, 38, 962, 1462], radius=34, fill="#ffffff", outline="#0284c7", width=5)
    draw.rounded_rectangle([56, 56, 944, 1444], radius=26, outline="#bae6fd", width=3)

    f_badge = load_font(28, bold=True)
    f_title = load_font(62, bold=True)
    f_big = load_font(42, bold=True)
    f_sub = load_font(34, bold=False)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rounded_rectangle([95, 98, 510, 160], radius=30, fill="#e0f2fe", outline="#0284c7", width=2)
    draw.text((125, 113), badge, fill="#0369a1", font=f_badge)
    draw.text((690, 113), BRAND_NAME, fill="#64748b", font=f_badge)

    lines = textwrap.wrap(headline, width=18)[:4]
    y = 225
    for line in lines:
        draw.text((95, y), line, fill="#0f172a", font=f_title)
        y += 82

    cy = max(610, y + 35)
    draw.rounded_rectangle([95, cy, 905, cy + 225], radius=24, fill="#f0f9ff", outline="#38bdf8", width=3)
    draw.text((135, cy + 30), "OFFICIAL EXAM PRESET:", fill="#0369a1", font=f_badge)
    draw.text((135, cy + 80), spec1[:30], fill="#0c4a6e", font=f_big)
    draw.text((135, cy + 150), f"{spec2} • Instant Scorecard", fill="#0284c7", font=f_badge)

    bullets = [
        "✓  Live Net WPM, Accuracy & Error %",
        "✓  Optional Backspace Lock (RRB/Court)",
        "✓  Includes Age, Negative Marks & CGPA",
    ]
    by = cy + 275
    for b in bullets:
        draw.text((105, by), b, fill="#1e293b", font=f_sub)
        by += 68

    draw.rounded_rectangle([95, 1215, 905, 1330], radius=24, fill="#0284c7")
    draw.text((220, 1252), "TRY FREE TOOL NOW ->", fill="#ffffff", font=f_cta)
    draw.text((220, 1378), "sahilansari-ui.github.io/rebtyping", fill="#64748b", font=f_url)
    return img

def render_pastel_editorial(seq, badge, headline, spec1, spec2):
    bg_col, accent_col, dark_col, card_col = LIGHT_THEMES[seq % len(LIGHT_THEMES)]
    img = Image.new("RGB", (1000, 1500), bg_col)
    draw = ImageDraw.Draw(img)

    f_badge = load_font(30, bold=True)
    f_title = load_font(62, bold=True)
    f_big = load_font(42, bold=True)
    f_sub = load_font(34, bold=False)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rounded_rectangle([42, 42, 958, 1458], radius=38, fill=card_col, outline=accent_col, width=5)
    draw.rounded_rectangle([85, 92, 520, 160], radius=34, fill=bg_col, outline=accent_col, width=2)
    draw.text((115, 109), badge, fill=dark_col, font=f_badge)
    draw.text((685, 109), BRAND_NAME, fill="#475569", font=f_badge)

    lines = textwrap.wrap(headline, width=18)[:4]
    y = 225
    for line in lines:
        draw.text((85, y), line, fill="#0f172a", font=f_title)
        y += 82

    cy = max(610, y + 35)
    draw.rounded_rectangle([85, cy, 915, cy + 215], radius=24, fill=bg_col, outline=accent_col, width=3)
    draw.text((120, cy + 32), spec1[:32], fill=dark_col, font=f_big)
    draw.text((120, cy + 115), f"{spec2} • 100% Free", fill="#334155", font=f_sub)

    bullets = [
        "✓  Works on PC & Phone OTG Keyboard",
        "✓  Zero Login • Zero Watermark • Fast UI",
        "✓  100% Browser Private — No Data Saved",
    ]
    by = cy + 265
    for b in bullets:
        draw.text((95, by), b, fill="#1e293b", font=f_sub)
        by += 70

    draw.rounded_rectangle([85, 1215, 915, 1330], radius=24, fill=accent_col)
    draw.text((205, 1252), "OPEN rebtyping ->", fill="#ffffff", font=f_cta)
    draw.text((220, 1380), "sahilansari-ui.github.io/rebtyping", fill="#64748b", font=f_url)
    return img

def build_post():
    os.makedirs("pins", exist_ok=True)
    ist_now = datetime.now(timezone.utc) + timedelta(hours=5, minutes=30)
    today = ist_now.date()
    today_str = today.isoformat()

    old = {}
    if os.path.exists("last_post.json"):
        try:
            with open("last_post.json", "r", encoding="utf-8") as f:
                old = json.load(f)
        except Exception:
            old = {}

    prev_seq = int(old.get("seq", -1))
    prev_date = str(old.get("post_date", ""))
    posts_today = int(old.get("posts_today", 0)) if prev_date == today_str else 0

    if posts_today >= MAX_POSTS_PER_DAY:
        old["skip_publish"] = True
        with open("last_post.json", "w", encoding="utf-8") as f:
            json.dump(old, f, ensure_ascii=False, indent=2)
        print(f"Daily limit ({MAX_POSTS_PER_DAY}) already reached for {today_str}. Skipping to prevent spam.")
        return

    total_combos = len(TOPICS) * len(HOOKS)
    seq = (prev_seq + 1) % total_combos
    new_posts_today = posts_today + 1

    slug, topic_name, badge, spec1, spec2 = TOPICS[seq % len(TOPICS)]
    hook_title_tmpl, hook_desc_tmpl = HOOKS[(seq // len(TOPICS)) % len(HOOKS)]

    headline = hook_title_tmpl.format(topic=topic_name)
    hook_desc = hook_desc_tmpl.format(topic=topic_name)

    d_str = today.strftime("%Y%m%d")
    filename = f"auto_{d_str}_s{seq}.jpg"
    out_path = os.path.join("pins", filename)

    style_idx = seq % 4
    img = None
    if style_idx == 0:
        scene = AI_SCENES[(seq // 4) % len(AI_SCENES)]
        bg = fetch_ai_background(scene, seed=9100 + seq * 41)
        if bg is not None:
            img = render_ai_lifestyle(bg, badge, headline, spec1, spec2)
    if img is None:
        if style_idx == 1:
            img = render_comparison_card(badge, headline, spec1, spec2)
        elif style_idx == 2:
            img = render_clean_sky_card(badge, headline, spec1, spec2)
        else:
            img = render_pastel_editorial(seq, badge, headline, spec1, spec2)

    img.save(out_path, "JPEG", quality=88, optimize=True)

    cutoff = today - timedelta(days=5)
    for fname in os.listdir("pins"):
        if fname.startswith("auto_") and fname.endswith(".jpg") and fname != filename:
            parts = fname.split("_")
            if len(parts) >= 2 and len(parts[1]) == 8 and parts[1].isdigit():
                try:
                    fdate = datetime.strptime(parts[1], "%Y%m%d").date()
                    if fdate < cutoff:
                        os.remove(os.path.join("pins", fname))
                except ValueError:
                    pass

    page_url = f"{BASE_URL}/pages/{slug}.html"
    pin_link = f"{page_url}?utm_source=pinterest&utm_medium=auto&post={d_str}_s{seq}"
    img_url = f"{BASE_URL}/pins/{filename}"

    opener = TG_OPENERS[seq % len(TG_OPENERS)]
    tg_caption = (
        f"{opener}\n\n"
        f"📌 <b>{html.escape(headline)}</b>\n\n"
        f"✨ {html.escape(hook_desc)}\n\n"
        f"⚡ <b>Mode:</b> {html.escape(spec1)}\n"
        f"🎯 <b>Feature:</b> {html.escape(spec2)}\n"
        f"🔒 100% Free • Zero Login • Works on Phone &amp; PC\n\n"
        f"👇 <b>Neeche button dabakar abhi test / calculator kholo!</b>"
    )

    pin_desc = (
        f"{headline}. {hook_desc} {spec1} | {spec2}. "
        f"100% Free SSC, RRB NTPC & High Court Typing Test + Age, Negative Marking & CGPA Calculators by {BRAND_NAME}. "
        f"#SSCTypingTest #RRBNTPCTyping #TypingSpeedTest #AgeCalculator #SarkariExam #RebToolBox"
    )

    meta = {
        "site": "rebtyping",
        "seq": seq,
        "post_date": today_str,
        "posts_today": new_posts_today,
        "skip_publish": False,
        "generated_at": ist_now.isoformat(),
        "title": headline[:100],
        "description": pin_desc[:500],
        "link": pin_link,
        "page_url": page_url,
        "image_url": img_url,
        "image_path": out_path,
        "alt_text": f"{headline} - {BRAND_NAME} Free Typing Test & Calculators"[:500],
        "telegram_caption": tg_caption[:1000],
    }
    with open("last_post.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    print(f"Built unique rebtyping post #{seq + 1} (today {new_posts_today}/{MAX_POSTS_PER_DAY}, style {style_idx}): {out_path}")

def send_telegram_photo(token, chat_id, meta):
    boundary = "----rebtypingBoundary98765"
    reply_markup = json.dumps({
        "inline_keyboard": [
            [{"text": "⌨️ Open rebtyping & Calculators Free", "url": meta["page_url"]}],
            [{"text": "💼 Free Resume & Shaadi Biodata Maker", "url": RESUME_URL}],
        ]
    })

    fields = {
        "chat_id": chat_id,
        "caption": meta["telegram_caption"],
        "parse_mode": "HTML",
        "reply_markup": reply_markup,
    }

    parts = []
    for k, v in fields.items():
        parts.append(f"--{boundary}\r\n".encode("utf-8"))
        parts.append(f'Content-Disposition: form-data; name="{k}"\r\n\r\n'.encode("utf-8"))
        parts.append(f"{v}\r\n".encode("utf-8"))

    with open(meta["image_path"], "rb") as img_f:
        img_bytes = img_f.read()

    parts.append(f"--{boundary}\r\n".encode("utf-8"))
    parts.append(b'Content-Disposition: form-data; name="photo"; filename="post.jpg"\r\n')
    parts.append(b"Content-Type: image/jpeg\r\n\r\n")
    parts.append(img_bytes)
    parts.append(f"\r\n--{boundary}--\r\n".encode("utf-8"))

    body = b"".join(parts)
    url = f"https://api.telegram.org/bot{token}/sendPhoto"
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print("Telegram Photo+Buttons sent:", resp.status)
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="ignore")
        print(f"TELEGRAM ERROR {e.code}: {err_body}")
        raise

def wait_for_image_live(img_url, max_wait=90):
    print(f"Waiting for GitHub Pages to serve: {img_url}")
    deadline = time.time() + max_wait
    while time.time() < deadline:
        try:
            req = urllib.request.Request(img_url, method="HEAD", headers={"User-Agent": "RebToolBox/2.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                if resp.status == 200:
                    print("Image is LIVE on GitHub Pages (200 OK)!")
                    return True
        except Exception:
            pass
        time.sleep(5)
    print("Warning: wait timed out, proceeding with webhook.")
    return False

def send_make_webhook(webhook_url, meta):
    payload = json.dumps({
        "site": meta["site"],
        "title": meta["title"],
        "description": meta["description"],
        "link": meta["link"],
        "image_url": meta["image_url"],
        "alt_text": meta["alt_text"],
    }).encode("utf-8")
    req = urllib.request.Request(
        webhook_url,
        data=payload,
        headers={"Content-Type": "application/json", "User-Agent": "RebToolBox/2.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            print("Make.com Webhook triggered:", resp.status)
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="ignore")
        print(f"MAKE WEBHOOK ERROR {e.code}: {err_body}")
        raise

def publish_post():
    with open("last_post.json", "r", encoding="utf-8") as f:
        meta = json.load(f)

    if meta.get("skip_publish"):
        print("Publish skipped cleanly (daily limit reached).")
        return

    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    webhook_url = os.environ.get("MAKE_WEBHOOK_URL", "").strip()

    if not token or not chat_id:
        print("ERROR: TELEGRAM_BOT_TOKEN ya TELEGRAM_CHAT_ID missing hai.")
        sys.exit(1)

    send_telegram_photo(token, chat_id, meta)

    if webhook_url:
        wait_for_image_live(meta["image_url"])
        send_make_webhook(webhook_url, meta)
    else:
        print("ERROR: MAKE_WEBHOOK_URL secret missing hai.")
        sys.exit(1)

if __name__ == "__main__":
    if "--build" in sys.argv:
        build_post()
    elif "--publish" in sys.argv:
        publish_post()
    else:
        build_post()
        publish_post()
