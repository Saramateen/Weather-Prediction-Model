import pickle
import random
import time
import warnings
import streamlit as st

warnings.filterwarnings("ignore")

st.set_page_config(
    page_title="Weather Predictor",
    page_icon="◐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------------------------------------------------------
# Model Loader
# -----------------------------------------------------------------------------
@st.cache_resource
def load_model():
    try:
        with open("wp.pkl", "rb") as file:
            return pickle.load(file)
    except FileNotFoundError:
        return None


wp = load_model()

# -----------------------------------------------------------------------------
# Session State & Inference
# -----------------------------------------------------------------------------
DEFAULTS = {
    "ppt": 0.0,
    "maxt": 26.0,
    "mint": 15.0,
    "wind": 9.0,
    "prediction": "standby",
    "probabilities": None,
    "error_msg": None,
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v


def run_forecast(ppt, maxt, mint, wind):
    st.session_state.error_msg = None
    if mint > maxt:
        st.session_state.error_msg = (
            "Thermal conflict: Minimum temperature cannot exceed Maximum temperature."
        )
        return
    if wp is None:
        st.session_state.error_msg = (
            "Model file 'wp.pkl' was not found in the application directory."
        )
        return

    try:
        features = [[ppt, maxt, mint, wind]]
        pred = str(wp.predict(features)[0]).strip().lower()
        st.session_state.prediction = pred

        if hasattr(wp, "predict_proba") and hasattr(wp, "classes_"):
            probs = wp.predict_proba(features)[0]
            st.session_state.probabilities = sorted(
                [(str(cls).strip().lower(), float(p)) for cls, p in zip(wp.classes_, probs)],
                key=lambda item: item[1],
                reverse=True,
            )
        else:
            st.session_state.probabilities = None
    except Exception as exc:
        st.session_state.error_msg = f"Inference error: {exc}"


def apply_preset(ppt, maxt, mint, wind):
    st.session_state.ppt = float(ppt)
    st.session_state.maxt = float(maxt)
    st.session_state.mint = float(mint)
    st.session_state.wind = float(wind)
    run_forecast(float(ppt), float(maxt), float(mint), float(wind))


# -----------------------------------------------------------------------------
# Curated Atmospheric Palettes (60-30-10 Discipline)
# -----------------------------------------------------------------------------
PALETTES = {
    "standby": {
        "name": "Atmospheric Ready",
        "eyebrow": "STANDBY · LOGISTIC REGRESSION ENGINE",
        "summary": "Configure atmospheric parameters or select a calibrated scenario to synthesize a live forecast.",
        "page_bg": "radial-gradient(circle at 18% 12%, #1E3A5F 0%, transparent 48%), radial-gradient(circle at 86% 85%, #3B2657 0%, transparent 45%), #090E1A",
        "hero_bg": "linear-gradient(135deg, #12233E 0%, #1C2E52 52%, #2B2447 100%)",
        "accent": "#60A5FA",
        "accent_soft": "rgba(96, 165, 250, 0.18)",
        "cta_bg": "linear-gradient(135deg, #60A5FA 0%, #818CF8 100%)",
        "cta_text": "#07101F",
    },
    "sun": {
        "name": "Clear Skies",
        "eyebrow": "SOLAR · HIGH VISIBILITY",
        "summary": "Unobstructed sunlight with dry atmospheric clarity and warm thermal stability.",
        "page_bg": "radial-gradient(circle at 80% 10%, rgba(245, 158, 11, 0.28) 0%, transparent 45%), radial-gradient(circle at 12% 88%, rgba(37, 99, 235, 0.30) 0%, transparent 50%), #0B1324",
        "hero_bg": "linear-gradient(135deg, #163A70 0%, #2563A6 46%, #D97736 100%)",
        "accent": "#FBBF24",
        "accent_soft": "rgba(251, 191, 36, 0.18)",
        "cta_bg": "linear-gradient(135deg, #FDE047 0%, #F59E0B 100%)",
        "cta_text": "#1C1202",
    },
    "rain": {
        "name": "Active Rainfall",
        "eyebrow": "PRECIPITATION · WET SYSTEM",
        "summary": "Sustained moisture convergence across the atmospheric column with active surface rainfall.",
        "page_bg": "radial-gradient(circle at 78% 12%, rgba(14, 165, 233, 0.26) 0%, transparent 46%), radial-gradient(circle at 15% 85%, rgba(59, 130, 246, 0.24) 0%, transparent 48%), #070E1A",
        "hero_bg": "linear-gradient(135deg, #0C1B33 0%, #13315C 52%, #1D4E78 100%)",
        "accent": "#38BDF8",
        "accent_soft": "rgba(56, 189, 248, 0.18)",
        "cta_bg": "linear-gradient(135deg, #38BDF8 0%, #2563EB 100%)",
        "cta_text": "#031326",
    },
    "drizzle": {
        "name": "Light Drizzle",
        "eyebrow": "MIST · INTERMITTENT SHOWERS",
        "summary": "Fine airborne droplets and cool coastal air creating damp, tranquil surface conditions.",
        "page_bg": "radial-gradient(circle at 80% 14%, rgba(45, 212, 191, 0.22) 0%, transparent 45%), radial-gradient(circle at 14% 85%, rgba(14, 116, 144, 0.25) 0%, transparent 48%), #081217",
        "hero_bg": "linear-gradient(135deg, #0D2B33 0%, #164854 54%, #246873 100%)",
        "accent": "#2DD4BF",
        "accent_soft": "rgba(45, 212, 191, 0.18)",
        "cta_bg": "linear-gradient(135deg, #5EEAD4 0%, #0EA5E9 100%)",
        "cta_text": "#041A1C",
    },
    "snow": {
        "name": "Alpine Snowfall",
        "eyebrow": "CRYOSPHERE · SUB-ZERO",
        "summary": "Freezing thermal profile combined with active precipitation producing steady snow accumulation.",
        "page_bg": "radial-gradient(circle at 82% 14%, rgba(165, 243, 252, 0.22) 0%, transparent 45%), radial-gradient(circle at 14% 84%, rgba(139, 92, 246, 0.25) 0%, transparent 50%), #0A1020",
        "hero_bg": "linear-gradient(135deg, #132242 0%, #1E3A6D 50%, #3F3B7A 100%)",
        "accent": "#A5F3FC",
        "accent_soft": "rgba(165, 243, 252, 0.18)",
        "cta_bg": "linear-gradient(135deg, #BAE6FD 0%, #C4B5FD 100%)",
        "cta_text": "#0B1226",
    },
    "fog": {
        "name": "Coastal Fog",
        "eyebrow": "CONDENSATION · LOW VISIBILITY",
        "summary": "Dense low-altitude vapor layer diffusing ambient light across a calm thermal gradient.",
        "page_bg": "radial-gradient(circle at 76% 16%, rgba(244, 114, 182, 0.18) 0%, transparent 45%), radial-gradient(circle at 16% 84%, rgba(129, 140, 248, 0.22) 0%, transparent 48%), #100F1B",
        "hero_bg": "linear-gradient(135deg, #1E1C33 0%, #342B4F 52%, #52395C 100%)",
        "accent": "#F4A2C5",
        "accent_soft": "rgba(244, 162, 197, 0.18)",
        "cta_bg": "linear-gradient(135deg, #F9A8D4 0%, #A78BFA 100%)",
        "cta_text": "#1B0E24",
    },
}


def resolve_theme_key(raw_pred):
    if raw_pred in PALETTES:
        return raw_pred
    if "sun" in raw_pred or "clear" in raw_pred:
        return "sun"
    if "rain" in raw_pred:
        return "rain"
    if "snow" in raw_pred:
        return "snow"
    if "drizzle" in raw_pred:
        return "drizzle"
    return "fog"


active_key = resolve_theme_key(st.session_state.prediction)
pal = PALETTES[active_key]

# -----------------------------------------------------------------------------
# Volumetric Weather Motion Layer (Contained in Hero Stage)
# -----------------------------------------------------------------------------
def render_stage_motion(key):
    rng = random.Random(2026)

    if key == "sun":
        motes = []
        for _ in range(14):
            left = rng.randint(15, 92)
            top = rng.randint(12, 85)
            size = rng.randint(3, 7)
            dur = rng.uniform(3.5, 6.5)
            delay = rng.uniform(0.0, 3.0)
            motes.append(
                f'<span class="sun-mote" style="left:{left}%;top:{top}%;width:{size}px;height:{size}px;'
                f'animation-duration:{dur:.2f}s;animation-delay:{delay:.2f}s;"></span>'
            )
        return (
            '<div class="sun-rays"></div>'
            '<div class="sun-halo"></div>'
            '<div class="sun-disc"></div>'
            + "".join(motes)
        )

    if key in ("rain", "drizzle"):
        count = 44 if key == "rain" else 24
        drops = []
        for i in range(count):
            left = rng.randint(-5, 105)
            far = i % 3 == 0
            h = (rng.randint(14, 24) if far else rng.randint(32, 54)) if key == "rain" else rng.randint(10, 20)
            dur = (rng.uniform(1.05, 1.55) if far else rng.uniform(0.55, 0.90)) if key == "rain" else rng.uniform(1.15, 1.85)
            delay = rng.uniform(0.0, 1.6)
            op = 0.25 if far else 0.72
            drops.append(
                f'<span class="rain-streak" style="left:{left}%;height:{h}px;opacity:{op};'
                f'animation-duration:{dur:.2f}s;animation-delay:{delay:.2f}s;"></span>'
            )
        return '<div class="rain-sheen"></div>' + "".join(drops)

    if key == "snow":
        flakes = []
        for i in range(38):
            left = rng.randint(2, 98)
            depth = i % 3
            size = [3, 6, 10][depth]
            blur = [0, 1, 2][depth]
            dur = [6.2, 4.6, 3.5][depth] + rng.uniform(0.0, 1.4)
            delay = rng.uniform(0.0, 4.5)
            flakes.append(
                f'<span class="snow-crystal" style="left:{left}%;width:{size}px;height:{size}px;'
                f'filter:blur({blur}px);animation-duration:{dur:.2f}s;animation-delay:{delay:.2f}s;"></span>'
            )
        return '<div class="aurora-ribbon"></div>' + "".join(flakes)

    if key == "fog":
        return (
            '<div class="fog-bank f1"></div>'
            '<div class="fog-bank f2"></div>'
            '<div class="fog-bank f3"></div>'
        )

    # Standby Horizon Arc
    return (
        '<div class="standby-arc a1"></div>'
        '<div class="standby-arc a2"></div>'
        '<div class="standby-glow"></div>'
    )


# -----------------------------------------------------------------------------
# Uniform Stroke SVG Icon Set (1.75px stroke)
# -----------------------------------------------------------------------------
ICON_THERMO = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M14 14.76V3.5a2.5 2.5 0 0 0-5 0v11.26a4.5 4.5 0 1 0 5 0z"/></svg>'
)
ICON_DROP = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M12 2.69l5.66 5.66a8 8 0 1 1-11.31 0z"/></svg>'
)
ICON_WIND = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M17.7 7.7a2.5 2.5 0 1 1 1.8 4.3H2"/><path d="M9.6 4.6A2 2 0 1 1 11 8H2"/>'
    '<path d="M12.6 19.4A2 2 0 1 0 14 16H2"/></svg>'
)


def beaufort_label(kmh):
    if kmh < 5:
        return "Calm Air"
    if kmh < 20:
        return "Light Breeze"
    if kmh < 39:
        return "Moderate Breeze"
    if kmh < 62:
        return "Strong Breeze"
    if kmh < 89:
        return "Gale Force"
    return "Storm Force"


def precip_label(mm):
    if mm == 0:
        return "Dry Conditions"
    if mm < 2.5:
        return "Light Trace"
    if mm < 10:
        return "Moderate Fall"
    if mm < 35:
        return "Heavy Rainfall"
    return "Intense Downpour"


def thermal_bar_bounds(mint, maxt, lo=-30.0, hi=60.0):
    span = hi - lo
    left_pct = max(0.0, min(100.0, ((mint - lo) / span) * 100.0))
    right_pct = max(0.0, min(100.0, ((maxt - lo) / span) * 100.0))
    width_pct = max(5.0, right_pct - left_pct)
    if left_pct + width_pct > 100.0:
        left_pct = 100.0 - width_pct
    return left_pct, width_pct


# -----------------------------------------------------------------------------
# Master Editorial Stylesheet
# -----------------------------------------------------------------------------
st.markdown(
    f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {{
    --surface: rgba(15, 22, 38, 0.56);
    --surface-hover: rgba(24, 34, 56, 0.72);
    --border-hairline: rgba(255, 255, 255, 0.11);
    --border-bright: rgba(255, 255, 255, 0.22);
    --text-1: #F8FAFC;
    --text-2: #A6B4C8;
    --text-3: #708099;
    --accent: {pal["accent"]};
    --accent-soft: {pal["accent_soft"]};
}}

html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {{
    background: {pal["page_bg"]} !important;
    background-attachment: fixed !important;
    color: var(--text-1) !important;
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
    font-variant-numeric: tabular-nums;
}}

[data-testid="stHeader"] {{
    background: transparent !important;
}}

.block-container {{
    max-width: 1240px !important;
    padding-top: 1.75rem !important;
    padding-bottom: 2.5rem !important;
}}

/* Editorial Masthead */
.topbar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 1.15rem;
    margin-bottom: 1.5rem;
    border-bottom: 1px solid var(--border-hairline);
    flex-wrap: wrap;
    gap: 1rem;
}}
.brand-wrap {{
    display: flex;
    align-items: baseline;
    gap: 0.9rem;
}}
.wordmark {{
    font-size: 1.2rem;
    font-weight: 800;
    letter-spacing: 0.14em;
    color: var(--text-1);
    margin: 0;
}}
.tagline {{
    font-family: 'Instrument Serif', Georgia, serif;
    font-style: italic;
    font-size: 1.18rem;
    color: var(--text-2);
    margin: 0;
}}
.engine-chip {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.08em;
    color: var(--text-2);
    background: var(--surface);
    border: 1px solid var(--border-hairline);
    backdrop-filter: blur(16px);
    padding: 0.38rem 0.85rem;
    border-radius: 999px;
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
}}
.live-dot {{
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--accent);
    box-shadow: 0 0 10px var(--accent);
    animation: breathe 2.4s ease-in-out infinite;
}}
@keyframes breathe {{
    0%, 100% {{ opacity: 1; transform: scale(1); }}
    50% {{ opacity: 0.45; transform: scale(0.85); }}
}}

/* Control Deck Surface */
div[data-testid="stVerticalBlockBorderWrapper"] {{
    background: var(--surface) !important;
    backdrop-filter: blur(26px) !important;
    -webkit-backdrop-filter: blur(26px) !important;
    border: 1px solid var(--border-hairline) !important;
    border-radius: 22px !important;
    padding: 1.45rem 1.5rem !important;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.28) !important;
}}

.section-kicker {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--text-3);
    margin: 0 0 0.75rem 0;
}}

/* Sliders */
div[data-testid="stSlider"] {{
    padding-bottom: 0.35rem;
}}
div[data-testid="stSlider"] label p {{
    color: #DCE5F2 !important;
    font-size: 0.86rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em;
}}
div[data-testid="stSlider"] [data-baseweb="slider"] div[role="slider"] {{
    background: #FFFFFF !important;
    border: 2px solid var(--accent) !important;
    box-shadow: 0 0 0 4px var(--accent-soft) !important;
}}

/* Preset Pills & Primary CTA */
div.stButton > button {{
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid var(--border-hairline) !important;
    border-radius: 12px !important;
    color: #DCE5F2 !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    padding: 0.48rem 0.55rem !important;
    transition: all 0.22s cubic-bezier(0.22, 1, 0.36, 1) !important;
}}
div.stButton > button:hover {{
    background: rgba(255, 255, 255, 0.12) !important;
    border-color: var(--border-bright) !important;
    color: #FFFFFF !important;
    transform: translateY(-1px);
}}
div.stButton > button[kind="primary"] {{
    background: {pal["cta_bg"]} !important;
    color: {pal["cta_text"]} !important;
    border: none !important;
    border-radius: 14px !important;
    font-size: 0.9rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.02em !important;
    padding: 0.78rem 1.15rem !important;
    margin-top: 0.65rem !important;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.28) !important;
}}
div.stButton > button[kind="primary"]:hover {{
    filter: brightness(1.06);
    transform: translateY(-2px);
    box-shadow: 0 14px 34px rgba(0, 0, 0, 0.36) !important;
}}

/* Inline Conflict Callout */
.inline-alert {{
    background: rgba(239, 68, 68, 0.14);
    border: 1px solid rgba(248, 113, 113, 0.4);
    color: #FECACA;
    border-radius: 14px;
    padding: 0.85rem 1.05rem;
    font-size: 0.86rem;
    font-weight: 500;
    margin-bottom: 1rem;
}}

/* Hero Atmospheric Stage */
.hero-stage {{
    position: relative;
    height: 300px;
    border-radius: 24px;
    background: {pal["hero_bg"]};
    border: 1px solid var(--border-bright);
    overflow: hidden;
    padding: 1.75rem 2rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.34), inset 0 1px 0 rgba(255, 255, 255, 0.18);
}}
.hero-stage::after {{
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(to top, rgba(7, 11, 22, 0.52) 0%, rgba(7, 11, 22, 0.08) 55%, transparent 100%);
    pointer-events: none;
    z-index: 2;
}}
.hero-top {{
    position: relative;
    z-index: 5;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;
}}
.hero-eyebrow {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    padding: 0.36rem 0.78rem;
    border-radius: 999px;
    background: rgba(7, 11, 22, 0.38);
    border: 1px solid rgba(255, 255, 255, 0.18);
    color: #F1F5F9;
    backdrop-filter: blur(10px);
}}
.hero-conf {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    color: #F8FAFC;
    background: rgba(7, 11, 22, 0.45);
    border: 1px solid rgba(255, 255, 255, 0.16);
    padding: 0.34rem 0.76rem;
    border-radius: 999px;
    backdrop-filter: blur(10px);
}}
.hero-bottom {{
    position: relative;
    z-index: 5;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 1.5rem;
}}
.hero-title {{
    font-size: 2.95rem;
    font-weight: 800;
    letter-spacing: -0.035em;
    line-height: 1.02;
    color: #FFFFFF;
    margin: 0;
    text-shadow: 0 4px 20px rgba(0, 0, 0, 0.25);
}}
.hero-desc {{
    font-size: 0.92rem;
    line-height: 1.48;
    color: rgba(241, 245, 249, 0.86);
    margin: 0.55rem 0 0 0;
    max-width: 440px;
}}
.hero-temp-block {{
    text-align: right;
    flex-shrink: 0;
}}
.hero-temp-main {{
    font-size: 3.7rem;
    font-weight: 700;
    letter-spacing: -0.04em;
    line-height: 0.95;
    color: #FFFFFF;
    margin: 0;
}}
.hero-temp-hl {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    color: rgba(241, 245, 249, 0.82);
    margin: 0.45rem 0 0 0;
}}

/* ---------------- VOLUMETRIC WEATHER ANIMATIONS ---------------- */
/* 1. SUN */
.sun-rays {{
    position: absolute;
    right: -75px;
    top: -65px;
    width: 320px;
    height: 320px;
    border-radius: 50%;
    background: repeating-conic-gradient(
        from 0deg,
        rgba(255, 232, 163, 0.16) 0deg 10deg,
        transparent 10deg 26deg
    );
    mask-image: radial-gradient(circle, black 18%, transparent 72%);
    -webkit-mask-image: radial-gradient(circle, black 18%, transparent 72%);
    animation: spin-slow 48s linear infinite;
    z-index: 1;
}}
.sun-halo {{
    position: absolute;
    right: 22px;
    top: 30px;
    width: 150px;
    height: 150px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(254, 240, 138, 0.52) 0%, rgba(251, 146, 60, 0.16) 52%, transparent 75%);
    animation: solar-pulse 5s ease-in-out infinite alternate;
    z-index: 1;
}}
.sun-disc {{
    position: absolute;
    right: 60px;
    top: 68px;
    width: 74px;
    height: 74px;
    border-radius: 50%;
    background: radial-gradient(circle at 35% 35%, #FFFBEB 0%, #FDE047 60%, #F59E0B 100%);
    box-shadow: 0 0 42px rgba(253, 224, 71, 0.65);
    z-index: 1;
}}
.sun-mote {{
    position: absolute;
    border-radius: 50%;
    background: rgba(255, 250, 220, 0.65);
    box-shadow: 0 0 8px rgba(255, 240, 180, 0.8);
    animation: float-mote ease-in-out infinite alternate;
    z-index: 1;
}}
@keyframes spin-slow {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
@keyframes solar-pulse {{ from {{ transform: scale(0.94); opacity: 0.82; }} to {{ transform: scale(1.1); opacity: 1; }} }}
@keyframes float-mote {{ from {{ transform: translateY(0px); opacity: 0.2; }} to {{ transform: translateY(-18px); opacity: 0.8; }} }}

/* 2. RAIN & DRIZZLE */
.rain-sheen {{
    position: absolute;
    inset: 0;
    background: radial-gradient(ellipse at 70% 0%, rgba(56, 189, 248, 0.24) 0%, transparent 62%);
    z-index: 1;
}}
.rain-streak {{
    position: absolute;
    top: -60px;
    width: 1.5px;
    border-radius: 99px;
    background: linear-gradient(to bottom, transparent, rgba(224, 242, 254, 0.9));
    transform: rotate(13deg);
    animation: rain-fall linear infinite;
    z-index: 1;
}}
@keyframes rain-fall {{
    0% {{ transform: translate(0, -60px) rotate(13deg); }}
    100% {{ transform: translate(-72px, 370px) rotate(13deg); }}
}}

/* 3. SNOW & AURORA */
.aurora-ribbon {{
    position: absolute;
    top: -55px;
    left: -15%;
    width: 130%;
    height: 150px;
    background: linear-gradient(90deg, transparent, rgba(165, 243, 252, 0.28), rgba(196, 181, 253, 0.28), transparent);
    filter: blur(34px);
    transform: rotate(-4deg);
    animation: aurora-sway 9s ease-in-out infinite alternate;
    z-index: 1;
}}
@keyframes aurora-sway {{
    0% {{ transform: translateX(-4%) rotate(-4deg) scaleY(0.9); opacity: 0.55; }}
    100% {{ transform: translateX(4%) rotate(-2deg) scaleY(1.15); opacity: 0.9; }}
}}
.snow-crystal {{
    position: absolute;
    top: -20px;
    border-radius: 50%;
    background: radial-gradient(circle, #FFFFFF 0%, rgba(224, 242, 254, 0.2) 78%);
    animation: snow-drift linear infinite;
    z-index: 1;
}}
@keyframes snow-drift {{
    0% {{ transform: translate(0px, -20px); opacity: 0; }}
    15% {{ opacity: 0.92; }}
    50% {{ transform: translate(20px, 160px); opacity: 0.8; }}
    100% {{ transform: translate(-14px, 340px); opacity: 0; }}
}}

/* 4. FOG BANKS */
.fog-bank {{
    position: absolute;
    left: -45%;
    width: 190%;
    border-radius: 50%;
    filter: blur(34px);
    animation: fog-roll ease-in-out infinite alternate;
    z-index: 1;
}}
.f1 {{ top: 14%; height: 115px; background: rgba(244, 162, 197, 0.20); animation-duration: 9s; }}
.f2 {{ top: 44%; height: 130px; background: rgba(203, 213, 225, 0.18); animation-duration: 13s; animation-direction: alternate-reverse; }}
.f3 {{ top: 70%; height: 110px; background: rgba(167, 139, 250, 0.18); animation-duration: 11s; }}
@keyframes fog-roll {{
    from {{ transform: translateX(-8%); opacity: 0.55; }}
    to {{ transform: translateX(8%); opacity: 0.92; }}
}}

/* 5. STANDBY HORIZON */
.standby-arc {{
    position: absolute;
    right: -40px;
    top: 50%;
    transform: translateY(-50%);
    border-radius: 50%;
    border: 1px solid rgba(255, 255, 255, 0.1);
    z-index: 1;
}}
.a1 {{ width: 220px; height: 220px; right: 20px; border-style: dashed; animation: spin-slow 40s linear infinite; }}
.a2 {{ width: 320px; height: 320px; right: -30px; border-color: rgba(255, 255, 255, 0.06); }}
.standby-glow {{
    position: absolute;
    right: 40px;
    top: 40px;
    width: 180px;
    height: 180px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(96, 165, 250, 0.34) 0%, transparent 70%);
    filter: blur(18px);
    animation: solar-pulse 6s ease-in-out infinite alternate;
    z-index: 1;
}}

/* Bento Telemetry Strip */
.bento-strip {{
    display: grid;
    grid-template-columns: 1.35fr 1fr 1fr;
    gap: 0.9rem;
    margin-top: 0.95rem;
}}
.metric-tile {{
    background: var(--surface);
    backdrop-filter: blur(22px);
    border: 1px solid var(--border-hairline);
    border-radius: 18px;
    padding: 1.1rem 1.2rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}}
.tile-head {{
    display: flex;
    align-items: center;
    gap: 0.45rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.67rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--text-3);
    margin-bottom: 0.55rem;
}}
.tile-head svg {{
    color: var(--accent);
}}
.tile-val {{
    font-size: 1.45rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--text-1);
    line-height: 1.15;
}}
.tile-meta {{
    font-size: 0.78rem;
    color: var(--text-2);
    margin-top: 0.3rem;
}}

/* Apple-Weather Style Thermal Spectrum Bar */
.thermal-track {{
    position: relative;
    width: 100%;
    height: 7px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.1);
    margin: 0.65rem 0 0.45rem 0;
    overflow: hidden;
}}
.thermal-fill {{
    position: absolute;
    top: 0;
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #38BDF8 0%, #34D399 45%, #FBBF24 78%, #FB7185 100%);
    box-shadow: 0 0 12px rgba(251, 191, 36, 0.35);
}}
.thermal-scale {{
    display: flex;
    justify-content: space-between;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    color: var(--text-3);
}}

/* Probability Matrix Card */
.prob-card {{
    background: var(--surface);
    backdrop-filter: blur(22px);
    border: 1px solid var(--border-hairline);
    border-radius: 18px;
    padding: 1.2rem 1.35rem;
    margin-top: 0.95rem;
}}
.prob-list {{
    display: flex;
    flex-direction: column;
    gap: 0.68rem;
}}
.prob-item {{
    display: grid;
    grid-template-columns: 74px 1fr 48px;
    align-items: center;
    gap: 0.85rem;
}}
.prob-name {{
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--text-2);
    text-transform: capitalize;
}}
.prob-name.top {{
    color: var(--text-1);
}}
.prob-bar-bg {{
    height: 8px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.08);
    overflow: hidden;
}}
.prob-bar-fg {{
    height: 100%;
    border-radius: 999px;
    transition: width 0.7s cubic-bezier(0.22, 1, 0.36, 1);
}}
.prob-num {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.76rem;
    text-align: right;
    color: var(--text-2);
}}
.prob-num.top {{
    color: var(--text-1);
    font-weight: 600;
}}
</style>""",
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Top Editorial Masthead
# -----------------------------------------------------------------------------
engine_text = "MODEL READY · wp.pkl" if wp is not None else "MODEL MISSING · wp.pkl"
st.markdown(
    f'<div class="topbar">'
    f'<div class="brand-wrap">'
    f'<p class="wordmark">WEATHER PREDICTOR</p>'
    f'<p class="tagline">Atmospheric Classification Studio</p>'
    f'</div>'
    f'<div class="engine-chip"><span class="live-dot"></span>{engine_text}</div>'
    f'</div>',
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Asymmetric Split Bento Layout
# -----------------------------------------------------------------------------
left_col, right_col = st.columns([1.0, 1.55], gap="large")

with left_col:
    with st.container(border=True):
        st.markdown('<p class="section-kicker">01 · Calibrated Scenarios</p>', unsafe_allow_html=True)
        c1, c2 = st.columns(2, gap="small")
        c1.button("Golden Sun", use_container_width=True, on_click=apply_preset, args=(0.0, 28.0, 14.0, 8.5))
        c2.button("Pacific Rain", use_container_width=True, on_click=apply_preset, args=(22.0, 14.5, 9.0, 24.0))
        c3, c4 = st.columns(2, gap="small")
        c3.button("Alpine Snow", use_container_width=True, on_click=apply_preset, args=(18.0, -3.5, -11.0, 20.0))
        c4.button("Cool Calm", use_container_width=True, on_click=apply_preset, args=(0.0, 2.0, 0.5, 0.0))

        st.markdown('<p class="section-kicker" style="margin-top:1.25rem;">02 · Thermal Profile</p>', unsafe_allow_html=True)
        maxt = st.slider("Maximum Temperature (°C)", -30.0, 60.0, step=0.5, key="maxt")
        mint = st.slider("Minimum Temperature (°C)", -30.0, 60.0, step=0.5, key="mint")

        st.markdown('<p class="section-kicker" style="margin-top:1.1rem;">03 · Atmospheric Force</p>', unsafe_allow_html=True)
        ppt = st.slider("Precipitation (mm)", 0.0, 100.0, step=0.1, key="ppt")
        wind = st.slider("Wind Velocity (km/h)", 0.0, 150.0, step=0.5, key="wind")

        if st.button("Synthesize Forecast", type="primary", use_container_width=True):
            with st.spinner("Evaluating atmospheric vectors..."):
                time.sleep(0.35)
                run_forecast(ppt, maxt, mint, wind)
            st.rerun()

with right_col:
    if st.session_state.error_msg:
        st.markdown(f'<div class="inline-alert">{st.session_state.error_msg}</div>', unsafe_allow_html=True)

    # Hero Atmospheric Viewport
    mean_temp = (st.session_state.maxt + st.session_state.mint) / 2.0
    conf_display = (
        f"CONFIDENCE {st.session_state.probabilities[0][1] * 100:.1f}%"
        if st.session_state.probabilities
        else "4-FEATURE MODEL"
    )
    motion_html = render_stage_motion(active_key)

    st.markdown(
        f'<div class="hero-stage">'
        f'{motion_html}'
        f'<div class="hero-top">'
        f'<span class="hero-eyebrow">{pal["eyebrow"]}</span>'
        f'<span class="hero-conf">{conf_display}</span>'
        f'</div>'
        f'<div class="hero-bottom">'
        f'<div>'
        f'<h1 class="hero-title">{pal["name"]}</h1>'
        f'<p class="hero-desc">{pal["summary"]}</p>'
        f'</div>'
        f'<div class="hero-temp-block">'
        f'<p class="hero-temp-main">{mean_temp:.0f}°</p>'
        f'<p class="hero-temp-hl">H {st.session_state.maxt:.1f}° · L {st.session_state.mint:.1f}°</p>'
        f'</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # Row 2: Bento Telemetry Strip
    bar_left, bar_width = thermal_bar_bounds(
        min(st.session_state.mint, st.session_state.maxt),
        max(st.session_state.mint, st.session_state.maxt),
    )
    spread = max(0.0, st.session_state.maxt - st.session_state.mint)

    st.markdown(
        f'<div class="bento-strip">'
        f'<div class="metric-tile">'
        f'<div class="tile-head">{ICON_THERMO}<span>Thermal Spectrum</span></div>'
        f'<div class="tile-val">{spread:.1f}°C <span style="font-size:0.85rem;font-weight:500;color:var(--text-2);">span</span></div>'
        f'<div class="thermal-track"><div class="thermal-fill" style="left:{bar_left:.1f}%;width:{bar_width:.1f}%;"></div></div>'
        f'<div class="thermal-scale"><span>-30°</span><span>{st.session_state.mint:.0f}° – {st.session_state.maxt:.0f}°</span><span>60°</span></div>'
        f'</div>'
        f'<div class="metric-tile">'
        f'<div class="tile-head">{ICON_DROP}<span>Precipitation</span></div>'
        f'<div class="tile-val">{st.session_state.ppt:.1f} <span style="font-size:0.85rem;font-weight:500;color:var(--text-2);">mm</span></div>'
        f'<div class="tile-meta">{precip_label(st.session_state.ppt)}</div>'
        f'</div>'
        f'<div class="metric-tile">'
        f'<div class="tile-head">{ICON_WIND}<span>Wind Force</span></div>'
        f'<div class="tile-val">{st.session_state.wind:.1f} <span style="font-size:0.85rem;font-weight:500;color:var(--text-2);">km/h</span></div>'
        f'<div class="tile-meta">{beaufort_label(st.session_state.wind)}</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # Row 3: Class Probability Intelligence
    if st.session_state.probabilities:
        rows = []
        for idx, (cls_name, prob) in enumerate(st.session_state.probabilities):
            pct = prob * 100.0
            is_top = idx == 0
            fill_style = (
                f'background:{pal["accent"]};box-shadow:0 0 12px {pal["accent_soft"]};'
                if is_top
                else "background:rgba(148, 163, 184, 0.32);"
            )
            cls_mod = " top" if is_top else ""
            rows.append(
                f'<div class="prob-item">'
                f'<span class="prob-name{cls_mod}">{cls_name}</span>'
                f'<div class="prob-bar-bg"><div class="prob-bar-fg" style="width:{pct:.1f}%;{fill_style}"></div></div>'
                f'<span class="prob-num{cls_mod}">{pct:.1f}%</span>'
                f'</div>'
            )
        st.markdown(
            f'<div class="prob-card">'
            f'<p class="section-kicker" style="margin-bottom:0.85rem;">04 · Classification Confidence Matrix</p>'
            f'<div class="prob-list">{"".join(rows)}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="prob-card">'
            '<p class="section-kicker" style="margin-bottom:0.45rem;">04 · Classification Confidence Matrix</p>'
            '<p style="color:var(--text-2);font-size:0.86rem;margin:0;line-height:1.5;">'
            'Select a calibrated scenario or click <strong style="color:var(--text-1);">Synthesize Forecast</strong> '
            'to inspect probability scores across all five atmospheric classes (Sun, Rain, Snow, Drizzle, Fog).'
            '</p>'
            '</div>',
            unsafe_allow_html=True,
        )
