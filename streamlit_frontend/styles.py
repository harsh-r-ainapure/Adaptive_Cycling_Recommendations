import streamlit as st

def apply_custom_css():
    """Injects high-precision, minimalist endurance telemetry styling."""
    custom_css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

    /* Global Typography & Palette */
    html, body, [class*="css"] {
        font-family: 'Space Grotesk', -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 12% 8%, rgba(255, 85, 0, 0.07) 0%, transparent 36%),
            radial-gradient(circle at 88% 14%, rgba(34, 211, 238, 0.06) 0%, transparent 34%),
            #06080E;
        color: #E2E8F0;
    }

    /* Minimalist Technical Header */
    header[data-testid="stHeader"] {
        background: rgba(6, 8, 14, 0.82) !important;
        backdrop-filter: blur(16px);
        border-bottom: 1px solid rgba(148, 163, 184, 0.10);
    }

    /* Precision Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #0A0D14 !important;
        border-right: 1px solid #161D2B;
    }

    section[data-testid="stSidebar"] .stRadio > div {
        gap: 3px;
    }

    section[data-testid="stSidebar"] .stRadio label {
        padding: 7px 12px;
        border-radius: 6px;
        font-size: 0.85rem;
        font-weight: 500;
        letter-spacing: 0.02em;
        color: #7A889B;
        border: 1px solid transparent;
        transition: all 0.15s ease-in-out;
    }

    section[data-testid="stSidebar"] .stRadio label:hover {
        background-color: #101622;
        border-color: #1A2333;
        color: #F1F5F9;
    }

    /* Telemetry HUD Cards */
    .telemetry-card {
        background: #0C1017;
        border: 1px solid #171F2C;
        border-radius: 8px;
        padding: 20px 22px;
        position: relative;
        box-shadow: 0 1px 3px rgba(0,0,0,0.4);
        transition: border-color 0.2s ease, transform 0.2s ease;
    }

    .telemetry-card:hover {
        border-color: #263347;
    }

    .telemetry-meta {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #64748B;
        margin-bottom: 6px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    .telemetry-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2.1rem;
        font-weight: 600;
        color: #F8FAFC;
        letter-spacing: -0.03em;
        line-height: 1;
    }

    .telemetry-unit {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 0.85rem;
        color: #718096;
        margin-left: 5px;
        font-weight: 500;
    }

    .telemetry-indicator {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        padding: 3px 8px;
        border-radius: 4px;
        display: inline-block;
        margin-top: 10px;
        font-weight: 500;
    }

    .telemetry-indicator.positive {
        background: rgba(34, 211, 238, 0.10);
        color: #22D3EE;
        border: 1px solid rgba(34, 211, 238, 0.28);
    }

    .telemetry-indicator.negative {
        background: rgba(236, 72, 153, 0.10);
        color: #F472B6;
        border: 1px solid rgba(236, 72, 153, 0.30);
    }

    .telemetry-indicator.neutral {
        background: rgba(148, 163, 184, 0.08);
        color: #94A3B8;
        border: 1px solid rgba(148, 163, 184, 0.2);
    }

    /* Technical Tag / Monospace Badge */
    .tech-tag {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        padding: 3px 9px;
        border-radius: 5px;
        background: rgba(17, 23, 34, 0.85);
        border: 1px solid #1E283A;
        color: #94A3B8;
        display: inline-block;
    }

    .tech-tag.active {
        background: rgba(255, 85, 0, 0.12);
        border-color: rgba(255, 85, 0, 0.38);
        color: #FF6B2B;
    }

    .tech-tag.live {
        background: rgba(34, 211, 238, 0.10);
        border-color: rgba(34, 211, 238, 0.32);
        color: #22D3EE;
    }

    .tech-tag.alert {
        background: rgba(236, 72, 153, 0.10);
        border-color: rgba(236, 72, 153, 0.32);
        color: #F472B6;
    }

    .tech-tag.indigo {
        background: rgba(129, 140, 248, 0.10);
        border-color: rgba(129, 140, 248, 0.32);
        color: #A5B4FC;
    }

    /* Modernized Streamlit Alerts (replaces default green/red/yellow) */
    div[data-testid="stAlert"] > div {
        background-color: rgba(11, 15, 24, 0.92) !important;
        border: 1px solid rgba(148, 163, 184, 0.14) !important;
        border-radius: 8px !important;
        color: #E2E8F0 !important;
        backdrop-filter: blur(10px);
    }

    div[data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]) > div {
        background: rgba(34, 211, 238, 0.08) !important;
        border: 1px solid rgba(34, 211, 238, 0.26) !important;
        border-left: 3px solid #22D3EE !important;
        color: #CFFAFE !important;
    }

    div[data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]) svg {
        fill: #22D3EE !important;
        color: #22D3EE !important;
    }

    div[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) > div {
        background: rgba(236, 72, 153, 0.08) !important;
        border: 1px solid rgba(236, 72, 153, 0.28) !important;
        border-left: 3px solid #EC4899 !important;
        color: #FCE7F3 !important;
    }

    div[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) svg {
        fill: #F472B6 !important;
        color: #F472B6 !important;
    }

    div[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) > div {
        background: rgba(251, 191, 36, 0.08) !important;
        border: 1px solid rgba(251, 191, 36, 0.28) !important;
        border-left: 3px solid #FBBF24 !important;
        color: #FEF3C7 !important;
    }

    div[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) svg {
        fill: #FBBF24 !important;
        color: #FBBF24 !important;
    }

    div[data-testid="stAlert"]:has([data-testid="stAlertContentInfo"]) > div {
        background: rgba(129, 140, 248, 0.08) !important;
        border: 1px solid rgba(129, 140, 248, 0.28) !important;
        border-left: 3px solid #818CF8 !important;
        color: #E0E7FF !important;
    }

    div[data-testid="stAlert"]:has([data-testid="stAlertContentInfo"]) svg {
        fill: #A5B4FC !important;
        color: #A5B4FC !important;
    }

    /* Streamlit Containers Border Tuning */
    div[data-testid="stVerticalBlock"] > div[data-testid="stVerticalBlockBorderWrapper"] {
        border-color: #161D2B !important;
        border-radius: 8px !important;
        background: #0B0E15;
    }

    /* Buttons: Minimalist Industrial */
    .stButton > button {
        border-radius: 6px !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.85rem !important;
        letter-spacing: 0.02em !important;
        padding: 0.5rem 1rem !important;
        border: 1px solid #1E2738 !important;
        background: #0F141F !important;
        color: #E2E8F0 !important;
        transition: all 0.15s ease !important;
    }

    .stButton > button:hover {
        background: #172030 !important;
        border-color: #2F3E56 !important;
        color: #FFFFFF !important;
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #FF5500 0%, #FF772E 100%) !important;
        border: 1px solid rgba(255, 133, 52, 0.55) !important;
        color: #FFFFFF !important;
        box-shadow: 0 4px 18px rgba(255, 85, 0, 0.25) !important;
    }

    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #E84D00 0%, #FF681A 100%) !important;
        border-color: #FF8547 !important;
        box-shadow: 0 6px 24px rgba(255, 85, 0, 0.35) !important;
    }

    /* Link Button override */
    a[data-testid="stLinkButton"] {
        border-radius: 6px !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.85rem !important;
        letter-spacing: 0.02em !important;
        background: #FF4B00 !important;
        border: 1px solid #FF5E19 !important;
        color: white !important;
        text-align: center;
        transition: all 0.15s ease !important;
    }

    a[data-testid="stLinkButton"]:hover {
        background: #E04200 !important;
        color: white !important;
    }

    /* Form Fields */
    .stTextInput input, .stSelectbox div[data-baseweb="select"] {
        border-radius: 6px !important;
        background-color: #0B0F17 !important;
        border-color: #19212E !important;
        color: #F1F5F9 !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 0.9rem !important;
    }

    .stTextInput input:focus {
        border-color: #FF4B00 !important;
        box-shadow: none !important;
    }

    /* Minimalist Technical Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background-color: #0A0D15;
        padding: 4px;
        border-radius: 8px;
        border: 1px solid #161D2B;
    }

    .stTabs [data-baseweb="tab"] {
        height: 38px;
        border-radius: 6px;
        color: #718096;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.78rem;
        letter-spacing: 0.03em;
        font-weight: 500;
        padding: 0 16px;
        border: none !important;
    }

    .stTabs [aria-selected="true"] {
        background-color: #141B26 !important;
        color: #F8FAFC !important;
        border: 1px solid #202A3C !important;
    }

    /* Telemetry Panel Box */
    .telemetry-panel {
        background: rgba(11, 15, 24, 0.85);
        border: 1px solid rgba(148, 163, 184, 0.12);
        border-radius: 10px;
        padding: 22px;
        margin-bottom: 20px;
        transition: border-color 0.2s ease, transform 0.2s ease, box-shadow 0.2s ease;
    }

    .telemetry-panel:hover {
        border-color: rgba(148, 163, 184, 0.24);
    }

    /* Modern Landing Page Components */
    .landing-hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #22D3EE;
        background: rgba(34, 211, 238, 0.08);
        border: 1px solid rgba(34, 211, 238, 0.25);
        padding: 5px 12px;
        border-radius: 999px;
        margin-bottom: 16px;
    }

    .landing-hero-title {
        font-size: 3rem;
        font-weight: 700;
        line-height: 1.08;
        letter-spacing: -0.03em;
        color: #F8FAFC;
        margin: 0 0 16px 0;
    }

    .landing-hero-gradient {
        background: linear-gradient(95deg, #FF5500 0%, #FF8A3D 45%, #22D3EE 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .landing-glass-card {
        background: linear-gradient(160deg, rgba(16, 22, 34, 0.92) 0%, rgba(10, 14, 22, 0.96) 100%);
        border: 1px solid rgba(148, 163, 184, 0.13);
        border-radius: 12px;
        padding: 22px 24px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
        transition: border-color 0.22s ease, transform 0.22s ease;
    }

    .landing-glass-card:hover {
        border-color: rgba(34, 211, 238, 0.30);
    }

    .landing-kpi-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
        margin-top: 18px;
    }

    .landing-kpi-item {
        background: rgba(6, 8, 14, 0.75);
        border: 1px solid rgba(148, 163, 184, 0.10);
        border-radius: 8px;
        padding: 12px 14px;
    }

    /* Clean Code Block */
    pre, code {
        font-family: 'JetBrains Mono', monospace !important;
        background-color: #07090F !important;
        border: 1px solid #141A26 !important;
        border-radius: 6px !important;
        color: #CBD5E1 !important;
    }

    hr {
        border-color: #161D2B !important;
        margin: 24px 0 !important;
    }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)


def render_telemetry_metric(label, value, unit="", baseline=None, delta=None, delta_label="vs Baseline", is_inverse=False, tag=""):
    """
    Renders an engineering telemetry metric with precision monospace output.
    Zero emojis, clean technical typography.
    """
    indicator_html = ""
    if delta is not None:
        try:
            delta_num = float(delta)
            if delta_num > 0:
                css_class = "negative" if is_inverse else "positive"
                sign = "+"
            elif delta_num < 0:
                css_class = "positive" if is_inverse else "negative"
                sign = ""
            else:
                css_class = "neutral"
                sign = ""
            
            baseline_str = f" [BASE: {baseline}]" if baseline is not None else ""
            indicator_html = f'<div class="telemetry-indicator {css_class}">{sign}{delta_num:g} {unit}{baseline_str}</div>'
        except (ValueError, TypeError):
            indicator_html = f'<div class="telemetry-indicator neutral">{delta}</div>'
    elif baseline is not None:
        indicator_html = f'<div class="telemetry-indicator neutral">BASE: {baseline} {unit}</div>'

    tag_html = f'<span class="tech-tag">{tag}</span>' if tag else ""
    val_str = str(value) if value is not None and str(value) != "" else "N/A"
    unit_str = f'<span class="telemetry-unit">{unit}</span>' if unit and val_str != "N/A" else ""

    html = f"""
    <div class="telemetry-card">
        <div class="telemetry-meta">
            <span>{label}</span>
            {tag_html}
        </div>
        <div>
            <span class="telemetry-value">{val_str}</span>
            {unit_str}
        </div>
        {indicator_html}
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)
