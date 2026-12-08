"""
UI helpers: page CSS and HTML builders for the Streamlit app.
All functions return HTML strings (no Streamlit calls), so they are easy to test.
"""

MODEL_ACCURACY = "91.5%"

CATEGORY_ORDER = ["plastic", "paper", "cardboard", "glass", "metal", "organic"]


def clean(html: str) -> str:
    """Remove indentation and blank lines so Markdown does not turn HTML into code blocks."""
    return "\n".join(line.strip() for line in html.splitlines() if line.strip())


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
  --eco-dark: #0F3D2E;
  --eco-green: #1B7F4B;
  --eco-lime: #B6E388;
  --eco-bg: #F4F7F2;
  --eco-card: #FFFFFF;
  --eco-text: #1E2B24;
  --eco-muted: #5F6F66;
  --eco-line: #E3EAE5;
}

.stApp { background: var(--eco-bg); font-family: 'Plus Jakarta Sans', system-ui, sans-serif; }
.stApp p, .stApp li, .stApp label { font-family: 'Plus Jakarta Sans', system-ui, sans-serif; }
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
header[data-testid="stHeader"] { background: transparent; height: 0; }
.block-container { padding-top: 1.6rem !important; padding-bottom: 2rem !important; max-width: 1180px; }

/* ---------- hero ---------- */
.eco-hero {
  position: relative; overflow: hidden;
  background: radial-gradient(circle at 85% 20%, rgba(182,227,136,0.35) 0, transparent 40%),
              linear-gradient(135deg, #0F3D2E 0%, #17603F 55%, #1B7F4B 100%);
  border-radius: 28px; padding: 44px 48px 38px; color: #fff; margin-bottom: 22px;
  box-shadow: 0 20px 40px -24px rgba(15,61,46,0.7);
}
.eco-hero::after {
  content: "♻"; position: absolute; right: 36px; bottom: -40px; font-size: 220px;
  color: rgba(255,255,255,0.06); line-height: 1;
}
.eco-pill {
  display: inline-block; background: rgba(255,255,255,0.12); border: 1px solid rgba(255,255,255,0.25);
  padding: 6px 14px; border-radius: 999px; font-size: 13px; font-weight: 600; letter-spacing: .3px;
}
.eco-hero-title { font-size: 46px; font-weight: 800; line-height: 1.08; margin: 18px 0 12px; letter-spacing: -1px; }
.eco-hero-title span { color: var(--eco-lime); }
.eco-hero-sub { font-size: 17px; opacity: .88; max-width: 640px; line-height: 1.6; margin: 0; }
.eco-stats { display: flex; gap: 14px; flex-wrap: wrap; margin-top: 26px; position: relative; z-index: 1; }
.eco-stat {
  background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.18); border-radius: 16px;
  padding: 12px 18px; min-width: 150px;
}
.eco-stat b { display: block; font-size: 22px; font-weight: 800; }
.eco-stat small { font-size: 12.5px; opacity: .8; }

/* ---------- category chips ---------- */
.eco-chips { display: flex; gap: 10px; flex-wrap: wrap; margin: 4px 0 26px; }
.eco-chip {
  display: flex; align-items: center; gap: 8px; background: var(--eco-card); border: 1px solid var(--eco-line);
  border-radius: 999px; padding: 8px 16px 8px 8px; font-weight: 600; font-size: 14px; color: var(--eco-text);
}
.eco-chip i {
  font-style: normal; width: 30px; height: 30px; border-radius: 50%; display: grid; place-items: center;
  font-size: 16px;
}

/* ---------- section titles ---------- */
.eco-step { display: flex; align-items: center; gap: 10px; margin: 0 0 12px; }
.eco-step-num {
  width: 30px; height: 30px; border-radius: 10px; background: var(--eco-green); color: #fff;
  display: grid; place-items: center; font-weight: 800; font-size: 14px;
}
.eco-step-title { font-size: 19px; font-weight: 800; color: var(--eco-text); }

/* ---------- streamlit widgets ---------- */
[data-testid="stVerticalBlockBorderWrapper"] {
  background: var(--eco-card); border-radius: 22px !important; border: 1px solid var(--eco-line) !important;
  box-shadow: 0 10px 30px -22px rgba(15,61,46,0.45);
}
[data-testid="stFileUploaderDropzone"] {
  background: #F7FBF5; border: 2px dashed #9CCB9F; border-radius: 18px; padding: 26px 18px;
}
[data-testid="stFileUploaderDropzone"]:hover { border-color: var(--eco-green); background: #EFF7EC; }
.stTabs [data-baseweb="tab-list"] { gap: 6px; background: #EEF3EC; padding: 5px; border-radius: 14px; }
.stTabs [data-baseweb="tab"] { border-radius: 10px; padding: 8px 18px; font-weight: 700; height: auto; }
.stTabs [aria-selected="true"] { background: #fff; box-shadow: 0 2px 8px rgba(0,0,0,0.06); }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display: none; }
[data-testid="stImage"] img { border-radius: 18px; }
.stButton > button {
  background: var(--eco-green); color: #fff; border: 0; border-radius: 12px; font-weight: 700; padding: 10px 18px;
}

/* ---------- cards ---------- */
.eco-card {
  background: var(--eco-card); border: 1px solid var(--eco-line); border-radius: 22px; padding: 22px 24px;
  box-shadow: 0 10px 30px -22px rgba(15,61,46,0.45); color: var(--eco-text);
}
.eco-card h4 { margin: 0 0 14px; font-size: 17px; font-weight: 800; color: var(--eco-text); padding: 0; }
.eco-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 16px; }

/* empty state */
.eco-empty { text-align: center; padding: 34px 26px; }
.eco-empty-icon {
  width: 86px; height: 86px; margin: 0 auto 16px; border-radius: 26px; background: #EAF5E6;
  display: grid; place-items: center; font-size: 42px;
}
.eco-empty-title { font-size: 21px; font-weight: 800; margin-bottom: 6px; }
.eco-empty-sub { color: var(--eco-muted); font-size: 15px; margin-bottom: 22px; }
.eco-how { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; text-align: left; }
.eco-how div { background: #F6FAF4; border-radius: 16px; padding: 14px; font-size: 13.5px; color: var(--eco-muted); }
.eco-how b { display: block; color: var(--eco-text); font-size: 14.5px; margin: 6px 0 2px; }

/* result */
.eco-result {
  display: flex; gap: 24px; align-items: center; background: var(--eco-card);
  border: 1px solid var(--eco-line); border-top: 6px solid var(--c); border-radius: 22px; padding: 24px 26px;
  box-shadow: 0 14px 34px -24px rgba(15,61,46,0.55);
}
.eco-ring { width: 124px; height: 124px; min-width: 124px; border-radius: 50%; display: grid; place-items: center; }
.eco-ring-inner {
  width: 98px; height: 98px; border-radius: 50%; background: #fff; display: flex; flex-direction: column;
  align-items: center; justify-content: center;
}
.eco-ring-inner b { font-size: 25px; font-weight: 800; color: var(--eco-text); line-height: 1; }
.eco-ring-inner small { font-size: 11px; color: var(--eco-muted); margin-top: 4px; text-transform: uppercase; letter-spacing: .6px; }
.eco-kicker { font-size: 12.5px; font-weight: 700; color: var(--eco-muted); text-transform: uppercase; letter-spacing: 1px; }
.eco-result-title { font-size: 38px; font-weight: 800; color: var(--eco-text); line-height: 1.15; margin: 4px 0 12px; }
.eco-badges { display: flex; gap: 8px; flex-wrap: wrap; }
.eco-badge {
  background: #F1F5F2; border-radius: 999px; padding: 7px 13px; font-size: 13.5px; font-weight: 600; color: var(--eco-text);
}
.eco-badge.ok { background: #E3F4E1; color: #1F6B32; }

.eco-warn {
  margin-top: 14px; background: #FFF6E0; border: 1px solid #F5D58A; color: #7A5300; border-radius: 16px;
  padding: 12px 16px; font-size: 14.5px; font-weight: 500;
}

.eco-steps { list-style: none; padding: 0; margin: 0; counter-reset: s; }
.eco-steps li {
  counter-increment: s; position: relative; padding: 0 0 12px 38px; font-size: 14.5px; line-height: 1.5; color: var(--eco-text);
}
.eco-steps li::before {
  content: counter(s); position: absolute; left: 0; top: -1px; width: 26px; height: 26px; border-radius: 8px;
  background: #E3F4E1; color: #1F6B32; font-weight: 800; font-size: 13px; display: grid; place-items: center;
}
.eco-avoid { list-style: none; padding: 0; margin: 0; }
.eco-avoid li { position: relative; padding: 0 0 12px 34px; font-size: 14.5px; line-height: 1.5; color: var(--eco-text); }
.eco-avoid li::before {
  content: "✕"; position: absolute; left: 0; top: -1px; width: 24px; height: 24px; border-radius: 8px;
  background: #FDE8E6; color: #B3261E; font-weight: 800; font-size: 12px; display: grid; place-items: center;
}
.eco-fact {
  margin-top: 16px; display: flex; gap: 14px; align-items: center; background: linear-gradient(135deg, #0F3D2E, #1B7F4B);
  color: #fff; border-radius: 20px; padding: 18px 22px; font-size: 15px; line-height: 1.5;
}
.eco-fact span { font-size: 28px; }

/* probability bars */
.eco-bars { margin-top: 16px; }
.eco-bar-row { display: grid; grid-template-columns: 120px 1fr 62px; gap: 12px; align-items: center; margin-bottom: 10px; }
.eco-bar-label { font-weight: 600; font-size: 14px; color: var(--eco-text); }
.eco-bar-track { background: #EDF2EE; height: 12px; border-radius: 999px; overflow: hidden; }
.eco-bar-fill { height: 100%; border-radius: 999px; background: #B9CBBE; }
.eco-bar-val { text-align: right; font-weight: 700; font-size: 13.5px; color: var(--eco-muted); }
.eco-bar-row.top .eco-bar-val { color: var(--eco-text); }

/* footer */
.eco-footer {
  margin-top: 34px; padding: 22px 4px 4px; border-top: 1px solid var(--eco-line); display: flex;
  justify-content: space-between; flex-wrap: wrap; gap: 10px; color: var(--eco-muted); font-size: 13.5px;
}
.eco-footer b { color: var(--eco-text); }

@media (max-width: 800px) {
  .eco-hero { padding: 30px 24px; }
  .eco-hero-title { font-size: 32px; }
  .eco-grid, .eco-how { grid-template-columns: 1fr; }
  .eco-result { flex-direction: column; text-align: center; }
  .eco-badges { justify-content: center; }
  .eco-bar-row { grid-template-columns: 90px 1fr 54px; }
}
</style>
"""


def hero_html() -> str:
    return clean(f"""
    <div class="eco-hero">
      <div class="eco-pill">♻️ AI-powered recycling assistant</div>
      <div class="eco-hero-title">Snap it. Sort it.<br><span>Recycle it right.</span></div>
      <p class="eco-hero-sub">Upload or capture a photo of a waste item. Our deep learning model identifies
      the type of waste and tells you exactly how to recycle or dispose of it.</p>
      <div class="eco-stats">
        <div class="eco-stat"><b>6</b><small>waste categories</small></div>
        <div class="eco-stat"><b>{MODEL_ACCURACY}</b><small>test accuracy</small></div>
        <div class="eco-stat"><b>MobileNetV2</b><small>CNN transfer learning</small></div>
      </div>
    </div>
    """)


def chips_html(guide: dict) -> str:
    chips = []
    for key in CATEGORY_ORDER:
        g = guide[key]
        chips.append(
            f'<div class="eco-chip"><i style="background:{g["color"]}22">{g["icon"]}</i>{g["display_name"]}</div>'
        )
    return clean('<div class="eco-chips">' + "".join(chips) + "</div>")


def step_title_html(num: int, title: str) -> str:
    return clean(f"""
    <div class="eco-step"><div class="eco-step-num">{num}</div><div class="eco-step-title">{title}</div></div>
    """)


def empty_state_html() -> str:
    return clean("""
    <div class="eco-card eco-empty">
      <div class="eco-empty-icon">🔍</div>
      <div class="eco-empty-title">Your result will appear here</div>
      <div class="eco-empty-sub">Add a photo on the left to get started.</div>
      <div class="eco-how">
        <div>📷<b>1. Add a photo</b>Upload an image or use your camera.</div>
        <div>🧠<b>2. AI analyses it</b>A CNN recognises the waste type.</div>
        <div>♻️<b>3. Get guidance</b>See the right bin and how to recycle.</div>
      </div>
    </div>
    """)


def result_html(guide_entry: dict, confidence: float, low_threshold: float) -> str:
    g = guide_entry
    pct = confidence * 100
    deg = confidence * 360
    recyclable = ('<span class="eco-badge ok">✅ Recyclable</span>' if g["recyclable"]
                  else '<span class="eco-badge">❌ Not recyclable</span>')
    warn = ""
    if confidence < low_threshold:
        warn = ('<div class="eco-warn">⚠️ The model is not very sure about this one. '
                'Try a clearer photo with a plain background and only one item in view.</div>')
    return clean(f"""
    <div class="eco-result" style="--c:{g['color']}">
      <div class="eco-ring" style="background: conic-gradient({g['color']} {deg:.1f}deg, #E7EEE9 0deg);">
        <div class="eco-ring-inner"><b>{pct:.1f}%</b><small>confidence</small></div>
      </div>
      <div>
        <div class="eco-kicker">Detected waste type</div>
        <div class="eco-result-title">{g['icon']} {g['display_name']}</div>
        <div class="eco-badges">
          <span class="eco-badge">🗑️ {g['bin']}</span>
          {recyclable}
        </div>
      </div>
    </div>
    {warn}
    """)


def person_html() -> str:
    return clean("""
    <div class="eco-result" style="--c:#7C5CFA">
      <div class="eco-ring" style="background:#EFEAFE;"><div class="eco-ring-inner" style="font-size:52px">🙋</div></div>
      <div>
        <div class="eco-kicker">No waste detected</div>
        <div class="eco-result-title">That looks like a person!</div>
        <div style="color:#5F6F66;font-size:15px;line-height:1.55">
        People are not recyclable 😄 Please take a photo of a single waste item
        (a bottle, can, paper, box, glass jar or food scrap).</div>
      </div>
    </div>
    """)


def unknown_html(best_guess_entry: dict, confidence: float) -> str:
    g = best_guess_entry
    return clean(f"""
    <div class="eco-result" style="--c:#9AA5A0">
      <div class="eco-ring" style="background: conic-gradient(#9AA5A0 {confidence * 360:.1f}deg, #E7EEE9 0deg);">
        <div class="eco-ring-inner"><b>{confidence * 100:.1f}%</b><small>best guess</small></div>
      </div>
      <div>
        <div class="eco-kicker">Not recognised</div>
        <div class="eco-result-title">🤔 Not sure this is waste</div>
        <div style="color:#5F6F66;font-size:15px;line-height:1.55">
        The model only knows 6 waste types and none of them matched well
        (closest: <b>{g['icon']} {g['display_name']}</b>). Try a clear photo of one waste item
        on a plain background.</div>
      </div>
    </div>
    """)


def guidance_html(guide_entry: dict) -> str:
    g = guide_entry
    steps = "".join(f"<li>{s}</li>" for s in g["steps"])
    avoid = "".join(f"<li>{s}</li>" for s in g["avoid"])
    return clean(f"""
    <div class="eco-grid">
      <div class="eco-card"><h4>♻️ What to do</h4><ul class="eco-steps">{steps}</ul></div>
      <div class="eco-card"><h4>🚫 Avoid</h4><ul class="eco-avoid">{avoid}</ul></div>
    </div>
    <div class="eco-fact"><span>💡</span><div><b>Did you know?</b> {g['fact']}</div></div>
    """)


def bars_html(classes, probs, guide: dict) -> str:
    order = sorted(range(len(classes)), key=lambda i: -probs[i])
    rows = []
    for rank, i in enumerate(order):
        c = classes[i]
        p = float(probs[i]) * 100
        g = guide.get(c, {})
        color = g.get("color", "#1B7F4B") if rank == 0 else "#B9CBBE"
        label = f'{g.get("icon", "")} {g.get("display_name", c)}'
        rows.append(
            f'<div class="eco-bar-row{" top" if rank == 0 else ""}">'
            f'<div class="eco-bar-label">{label}</div>'
            f'<div class="eco-bar-track"><div class="eco-bar-fill" style="width:{max(p, 0.5):.1f}%;background:{color}"></div></div>'
            f'<div class="eco-bar-val">{p:.1f}%</div></div>'
        )
    return clean('<div class="eco-card eco-bars"><h4>📊 Model confidence for each category</h4>'
                 + "".join(rows) + "</div>")


def footer_html() -> str:
    return clean("""
    <div class="eco-footer">
      <div><b>Intelligent Waste Recognition &amp; Recycling Guidance System</b><br>
      Deep Learning project · CNN + MobileNetV2 · Python, TensorFlow, Streamlit</div>
      <div style="text-align:right"><b>Team</b><br>Manosh Paul (241-115-106) · Shuvro Das (241-115-135)</div>
    </div>
    """)
