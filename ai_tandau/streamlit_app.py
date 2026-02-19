import streamlit as st
import requests
import math

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Tandau · Grant Matcher",
    page_icon="🎓",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  /* Import font */
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;900&display=swap');

  html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

  /* Background */
  .stApp { background: linear-gradient(135deg, #0a0f1e 0%, #0d1a3a 60%, #091428 100%); }

  /* Hide default Streamlit chrome */
  #MainMenu, footer, header { visibility: hidden; }

  /* ── Hero banner ── */
  .hero {
    text-align: center;
    padding: 2.5rem 1rem 1.5rem;
  }
  .hero-badge {
    display: inline-block;
    background: rgba(0,163,255,0.12);
    border: 1px solid rgba(0,163,255,0.35);
    color: #00a3ff;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 0.3rem 0.9rem;
    border-radius: 99px;
    margin-bottom: 0.9rem;
  }
  .hero h1 {
    font-size: 3rem;
    font-weight: 900;
    color: #ffffff;
    line-height: 1.1;
    margin: 0 0 0.4rem;
  }
  .hero h1 span { color: #00a3ff; }
  .hero p {
    color: #8ca0bc;
    font-size: 1.05rem;
    margin: 0;
  }

  /* ── Card ── */
  .card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 2rem;
    margin-bottom: 1.5rem;
    backdrop-filter: blur(12px);
  }
  .card-title {
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #00a3ff;
    margin-bottom: 1.2rem;
  }

  /* ── Slider label ── */
  .slider-row {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 0.3rem;
  }
  .slider-label { color: #c8d8ec; font-size: 0.95rem; font-weight: 600; }
  .slider-value {
    font-size: 2rem;
    font-weight: 900;
    color: #ffffff;
  }
  .threshold-note {
    font-size: 0.78rem;
    color: #556a84;
    margin-top: 0.3rem;
  }
  .threshold-note span { color: #f0b429; font-weight: 600; }

  /* ── Toggle pill ── */
  .toggle-card {
    display: flex;
    align-items: center;
    gap: 1rem;
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 1rem 1.2rem;
    margin-top: 1.2rem;
  }
  .toggle-icon { font-size: 1.6rem; }
  .toggle-text h4 { color: #e2eaf4; font-size: 0.95rem; font-weight: 600; margin: 0; }
  .toggle-text p  { color: #556a84; font-size: 0.78rem; margin: 0.2rem 0 0; }

  /* ── Result card ── */
  .result-card {
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
  }
  .result-card.high   { background: linear-gradient(135deg,#003d20 0%,#00200f 100%); border: 1px solid #00c853; }
  .result-card.medium { background: linear-gradient(135deg,#3d2d00 0%,#201600 100%); border: 1px solid #f0b429; }
  .result-card.low    { background: linear-gradient(135deg,#3d0000 0%,#200000 100%); border: 1px solid #ff3d3d; }

  .result-label { font-size: 0.72rem; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 0.5rem; }
  .result-card.high   .result-label { color: #00c853; }
  .result-card.medium .result-label { color: #f0b429; }
  .result-card.low    .result-label { color: #ff3d3d; }

  .result-pct {
    font-size: 5rem;
    font-weight: 900;
    line-height: 1;
    color: #ffffff;
    margin-bottom: 0.2rem;
  }
  .result-sub { font-size: 0.85rem; color: #8ca0bc; }

  /* ── Progress bar ── */
  .prog-wrap { margin: 1.4rem 0 0.3rem; }
  .prog-bg {
    background: rgba(255,255,255,0.07);
    border-radius: 99px;
    height: 10px;
    overflow: hidden;
  }
  .prog-fill {
    height: 100%;
    border-radius: 99px;
    transition: width 0.6s ease;
  }
  .prog-fill.high   { background: linear-gradient(90deg,#00c853,#69f0ae); }
  .prog-fill.medium { background: linear-gradient(90deg,#f0b429,#ffe57f); }
  .prog-fill.low    { background: linear-gradient(90deg,#ff3d3d,#ff8a80); }
  .prog-labels { display:flex; justify-content:space-between; margin-top:0.35rem; }
  .prog-labels span { font-size:0.7rem; color:#556a84; }

  /* ── Insight pills ── */
  .insights { display:flex; gap:0.7rem; flex-wrap:wrap; margin-top:1.2rem; justify-content:center; }
  .pill {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 99px;
    padding: 0.35rem 0.85rem;
    font-size: 0.78rem;
    color: #c8d8ec;
  }
  .pill.accent { border-color: rgba(0,163,255,0.4); color: #00a3ff; background: rgba(0,163,255,0.08); }

  /* ── Verdict banner ── */
  .verdict {
    background: rgba(255,255,255,0.03);
    border-left: 3px solid #00a3ff;
    border-radius: 0 12px 12px 0;
    padding: 0.9rem 1.2rem;
    font-size: 0.9rem;
    color: #c8d8ec;
    line-height: 1.5;
    margin-top: 1rem;
  }

  /* ── CTA button ── */
  .stButton > button {
    width: 100%;
    padding: 0.85rem;
    background: linear-gradient(90deg, #0062cc, #00a3ff);
    color: white;
    font-weight: 700;
    font-size: 1rem;
    border: none;
    border-radius: 12px;
    cursor: pointer;
    letter-spacing: 0.03em;
    transition: opacity 0.2s;
  }
  .stButton > button:hover { opacity: 0.88; }

  /* ── Footer ── */
  .footer {
    text-align:center;
    padding: 2rem 0 1rem;
    color: #2d3f56;
    font-size: 0.75rem;
  }
</style>
""", unsafe_allow_html=True)

# ── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-badge">🇰🇿 Kazakhstan · 2026</div>
  <h1>AI <span>Tandau</span></h1>
  <p>Instant grant eligibility for Kazakh students — powered by AI</p>
</div>
""", unsafe_allow_html=True)

# ── Input Card ────────────────────────────────────────────────────────────────
st.markdown('<div class="card"><div class="card-title">📋 Student Profile</div>', unsafe_allow_html=True)

unt_score = st.slider(
    "UNT Score",
    min_value=0, max_value=140, value=110, step=1,
    help="Unified National Test score (0–140)"
)

# Colour the live score display
score_color = "#00c853" if unt_score >= 115 else ("#f0b429" if unt_score >= 90 else "#ff3d3d")
st.markdown(f"""
<div class="slider-row">
  <span class="slider-label">Current score</span>
  <span class="slider-value" style="color:{score_color}">{unt_score}</span>
</div>
<div class="threshold-note">
  State grant threshold: <span>115</span> &nbsp;·&nbsp;
  {'✅ Above threshold' if unt_score >= 115 else f'⚠️ {115 - unt_score} pts below threshold'}
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="toggle-card">', unsafe_allow_html=True)
col1, col2 = st.columns([1, 8])
with col1:
    st.markdown('<div class="toggle-icon">🏡</div>', unsafe_allow_html=True)
with col2:
    is_rural = st.checkbox(
        "Rural area applicant",
        value=False,
        help="Students from rural areas qualify for the 30% state quota bonus"
    )
    st.markdown('<p style="color:#556a84;font-size:0.78rem;margin:0">Activates the 30% Rural Quota — guaranteed by Kazakhstan state policy</p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── Check Button ──────────────────────────────────────────────────────────────
check = st.button("⚡ Check Grant Eligibility")

# ── Result ────────────────────────────────────────────────────────────────────
if check:
    with st.spinner("Calculating..."):
        try:
            resp = requests.post(
                "http://localhost:8080/api/v1/grant-check",
                json={"untScore": unt_score, "rural": is_rural},
                timeout=5
            )
            resp.raise_for_status()
            data = resp.json()
            prob = data["grantProbabilityPercent"]
        except Exception as e:
            st.error(f"Could not reach the API: {e}")
            st.stop()

    # Determine tier
    if prob >= 75:
        tier, emoji, verdict_text = "high", "🟢", "Strong profile! This student has an excellent chance of receiving a state grant."
    elif prob >= 45:
        tier, emoji, verdict_text = "medium", "🟡", "Decent profile. Improving UNT score or confirming rural status could push eligibility higher."
    else:
        tier, emoji, verdict_text = "low", "🔴", "Low probability at this score. Focus on boosting UNT performance — every point counts."

    # Result card
    st.markdown(f"""
    <div class="result-card {tier}">
      <div class="result-label">{emoji} Grant Probability</div>
      <div class="result-pct">{prob:.1f}<span style="font-size:2rem">%</span></div>
      <div class="result-sub">Based on UNT {unt_score} · {'Rural quota active' if is_rural else 'City applicant'}</div>
      <div class="prog-wrap">
        <div class="prog-bg">
          <div class="prog-fill {tier}" style="width:{min(prob,100)}%"></div>
        </div>
        <div class="prog-labels"><span>0%</span><span>50%</span><span>100%</span></div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Insight pills
    pills = []
    if unt_score >= 115:
        pills.append(("accent", f"✓ Threshold met (+{unt_score-115} pts)"))
    else:
        pills.append(("", f"✗ {115-unt_score} pts to threshold"))
    if is_rural:
        pills.append(("accent", "✓ Rural +30% bonus"))
    if prob >= 100:
        pills.append(("accent", "🏆 Maximum eligibility"))

    pill_html = "".join(f'<span class="pill {cls}">{txt}</span>' for cls, txt in pills)
    st.markdown(f'<div class="insights">{pill_html}</div>', unsafe_allow_html=True)

    # Verdict
    st.markdown(f'<div class="verdict">💡 {verdict_text}</div>', unsafe_allow_html=True)

    # What-if section
    st.markdown('<div class="card" style="margin-top:1.5rem"><div class="card-title">🔭 What-If Scenarios</div>', unsafe_allow_html=True)

    scenarios = [
        ("Score 115 (threshold)", 115, is_rural),
        ("Score 120 + Rural quota", 120, True),
        ("Score 130 + Rural quota", 130, True),
    ]

    cols = st.columns(3)
    for i, (label, s, r) in enumerate(scenarios):
        try:
            r2 = requests.post(
                "http://localhost:8080/api/v1/grant-check",
                json={"untScore": s, "rural": r},
                timeout=5
            )
            p2 = r2.json()["grantProbabilityPercent"]
        except:
            p2 = None

        with cols[i]:
            delta_str = ""
            if p2 is not None and p2 != prob:
                delta = p2 - prob
                delta_str = f"{'▲' if delta > 0 else '▼'} {abs(delta):.1f}%"
            clr = "#00c853" if (p2 or 0) >= 75 else ("#f0b429" if (p2 or 0) >= 45 else "#ff3d3d")
            st.markdown(f"""
            <div style="background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.08);
                        border-radius:14px;padding:1rem;text-align:center;">
              <div style="font-size:0.7rem;color:#556a84;margin-bottom:0.4rem">{label}</div>
              <div style="font-size:1.8rem;font-weight:900;color:{clr}">{f'{p2:.1f}%' if p2 else 'N/A'}</div>
              <div style="font-size:0.75rem;color:#556a84">{delta_str}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
  AI Tandau · Built for the 2026 Astana Hub AI Startup Battle<br>
  Solving choice paralysis for 1.3M+ job seekers &amp; students in Kazakhstan
</div>
""", unsafe_allow_html=True)
