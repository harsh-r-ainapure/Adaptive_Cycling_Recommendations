import math
from pathlib import Path
import numpy as np
import plotly.graph_objects as go
import streamlit as st


def _navigate_to(page_name: str):
    """Routes directly to another workspace page."""
    st.session_state["selected_page"] = page_name
    st.rerun()


def _build_decay_preview_chart(initial_load: float, recovery_hours: int, ascent_m: int):
    """Generates an interactive 72-hour exponential fatigue decay & readiness curve."""
    hours = np.linspace(0, 72, 73)
    half_life_hours = 28.0
    decay_constant = math.log(2) / half_life_hours

    fatigue_curve = initial_load * np.exp(-decay_constant * hours)
    current_fatigue = float(initial_load * math.exp(-decay_constant * recovery_hours))

    # Readiness inversely scales with residual fatigue + planned terrain strain
    terrain_factor = ascent_m / 2500.0 * 14.0
    readiness = max(5.0, min(99.0, 100.0 - (current_fatigue * 0.62) - terrain_factor))

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=hours,
            y=fatigue_curve,
            mode="lines",
            name="Fatigue Decay Curve",
            line=dict(color="#FF5500", width=2.5),
            fill="tozeroy",
            fillcolor="rgba(255, 85, 0, 0.09)",
            hovertemplate="T+%{x:.0f}h<br>Residual Fatigue: %{y:.1f}<extra></extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[recovery_hours],
            y=[current_fatigue],
            mode="markers+text",
            name="Current Window",
            text=[f"T+{recovery_hours}h"],
            textposition="top right",
            textfont=dict(family="JetBrains Mono, monospace", size=11, color="#22D3EE"),
            marker=dict(size=10, color="#22D3EE", line=dict(color="#06080E", width=2)),
            hovertemplate="Selected Window: T+%{x}h<br>Residual Fatigue: %{y:.1f}<extra></extra>",
        )
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(6, 8, 14, 0.72)",
        font=dict(family="JetBrains Mono, monospace", color="#94A3B8", size=11),
        margin=dict(l=36, r=18, t=24, b=34),
        height=240,
        showlegend=False,
        xaxis=dict(
            title="Recovery Horizon (Hours)",
            showgrid=False,
            linecolor="#1A2232",
            tickfont=dict(size=10, color="#64748B"),
        ),
        yaxis=dict(
            title="Fatigue Index",
            showgrid=True,
            gridcolor="rgba(148, 163, 184, 0.08)",
            linecolor="#1A2232",
            tickfont=dict(size=10, color="#64748B"),
        ),
        hoverlabel=dict(
            bgcolor="#0B0F18",
            bordercolor="#22D3EE",
            font=dict(family="JetBrains Mono, monospace", size=11),
        ),
    )
    return fig, current_fatigue, readiness


def show_homepage():
    user_name = st.session_state.get("user_name") or "Harsh"
    jwt = st.session_state.get("jwt")
    is_connected = bool(jwt)

    # ============================================================
    # 1. TOP HUD / QUICK NAVIGATION STRIP
    # ============================================================
    hud_left, hud_right = st.columns([6, 3])
    with hud_left:
        status_tag = (
            '<span class="tech-tag live">LINKED // GARMIN CONNECT</span>'
            if is_connected
            else '<span class="tech-tag">UNLINKED // GARMIN CONNECT</span>'
        )
        st.markdown(
            f"""
            <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px; margin-top: 4px;">
                <span class="tech-tag">ATHLETE: {user_name.upper()}</span>
                {status_tag}
                <span class="tech-tag indigo">ENGINE: RF-PHYSIOLOGY v2.4</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with hud_right:
        nav_c1, nav_c2 = st.columns(2)
        with nav_c1:
            if is_connected:
                if st.button("Coach Terminal", type="primary", use_container_width=True, key="hud_open_coach"):
                    _navigate_to("Adaptive Cycling Coach")
            else:
                if st.button("Connect Garmin", type="primary", use_container_width=True, key="hud_connect_garmin"):
                    _navigate_to("Sync")
        with nav_c2:
            if is_connected:
                if st.button("Disconnect", use_container_width=True, key="hud_disconnect"):
                    st.session_state["jwt"] = None
                    st.rerun()
            else:
                if st.button("Reset Session", use_container_width=True, key="hud_reset"):
                    st.session_state["jwt"] = None
                    st.rerun()

    st.markdown("<div style='height: 22px;'></div>", unsafe_allow_html=True)

    # ============================================================
    # 2. MODERN INTERACTIVE HERO SECTION
    # ============================================================
    hero_left, hero_right = st.columns([1.45, 1], gap="large")

    with hero_left:
        st.markdown(
            """
            <div class="landing-hero-badge">
                <span>ADAPTIVE CYCLING INTELLIGENCE</span>
                <span style="color: #64748B;">//</span>
                <span style="color: #FF8A3D;">LIVE TELEMETRY</span>
            </div>
            <h1 class="landing-hero-title">
                Train Smarter with<br/>
                <span class="landing-hero-gradient">Physiological Intelligence</span>
            </h1>
            <p style="color: #94A3B8; font-size: 1.02rem; line-height: 1.65; max-width: 620px; margin: 0 0 24px 0;">
                Precision endurance telemetry powered by exponential fatigue half-life modeling and supervised Random Forest power regression. Turn raw Garmin <code>.fit</code> archives and real-time webhook streams into actionable next-ride targets.
            </p>
            """,
            unsafe_allow_html=True,
        )

        cta_c1, cta_c2, cta_c3 = st.columns([1.15, 1.15, 1])
        with cta_c1:
            if st.button("Start Sensor Calibration ->", type="primary", use_container_width=True, key="hero_cta_calibrate"):
                _navigate_to("Setup Form")
        with cta_c2:
            if st.button("Sync Activity Archive", use_container_width=True, key="hero_cta_sync"):
                _navigate_to("Sync")
        with cta_c3:
            if st.button("View Telemetry", use_container_width=True, key="hero_cta_dash"):
                _navigate_to("Adaptive Cycling Coach")

        st.markdown(
            """
            <div class="landing-kpi-grid">
                <div class="landing-kpi-item">
                    <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; color: #64748B; text-transform: uppercase;">MODEL CORE</div>
                    <div style="font-size: 1.15rem; font-weight: 700; color: #F8FAFC; margin-top: 4px;">Scikit-Learn RF</div>
                    <div style="font-size: 0.76rem; color: #22D3EE; margin-top: 2px;">Power & Terrain Fit</div>
                </div>
                <div class="landing-kpi-item">
                    <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; color: #64748B; text-transform: uppercase;">FATIGUE WINDOW</div>
                    <div style="font-size: 1.15rem; font-weight: 700; color: #F8FAFC; margin-top: 4px;">180-Day Rolling</div>
                    <div style="font-size: 0.76rem; color: #A5B4FC; margin-top: 2px;">Exponential Half-Life</div>
                </div>
                <div class="landing-kpi-item">
                    <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; color: #64748B; text-transform: uppercase;">SYNC PIPELINE</div>
                    <div style="font-size: 1.15rem; font-weight: 700; color: #F8FAFC; margin-top: 4px;">OAuth2 + Webhooks</div>
                    <div style="font-size: 0.76rem; color: #FF8A3D; margin-top: 2px;">Zero Manual Effort</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with hero_right:
        BASE_DIR = Path(__file__).parent
        logo_path = BASE_DIR / "stravalogo-300x300.png"
        if not logo_path.exists():
            logo_path = BASE_DIR / "stravalogo.png"

        st.markdown(
            """
            <div class="landing-glass-card">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px;">
                    <span style="font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; color: #22D3EE; letter-spacing: 0.08em;">
                        SYSTEM SNAPSHOT // LIVE
                    </span>
                    <span class="tech-tag active">GARMIN HEALTH API</span>
                </div>
            """,
            unsafe_allow_html=True,
        )

        if logo_path.exists():
            img_c1, img_c2, img_c3 = st.columns([1, 2, 1])
            with img_c2:
                st.image(str(logo_path), use_container_width=True)

        st.markdown(
            """
                <div style="border-top: 1px solid rgba(148, 163, 184, 0.12); padding-top: 14px; margin-top: 10px;">
                    <div style="display: flex; justify-content: space-between; margin-bottom: 8px; font-size: 0.82rem;">
                        <span style="color: #64748B; font-family: 'JetBrains Mono', monospace;">INGESTION</span>
                        <span style="color: #E2E8F0; font-weight: 600;">Raw .FIT + Summary JSON</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; margin-bottom: 8px; font-size: 0.82rem;">
                        <span style="color: #64748B; font-family: 'JetBrains Mono', monospace;">CALIBRATION</span>
                        <span style="color: #22D3EE; font-weight: 600;">One-Time Hardware Setup</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; font-size: 0.82rem;">
                        <span style="color: #64748B; font-family: 'JetBrains Mono', monospace;">OUTPUTS</span>
                        <span style="color: #A5B4FC; font-weight: 600;">Distance, Ascent & HR Cap</span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 32px;'></div>", unsafe_allow_html=True)

    # ============================================================
    # 3. INTERACTIVE READINESS & FATIGUE DECAY SIMULATOR
    # ============================================================
    st.markdown(
        """
        <div style="display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 12px;">
            <div>
                <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; letter-spacing: 0.1em; color: #22D3EE; text-transform: uppercase;">
                    INTERACTIVE SANDBOX // TRY THE ENGINE
                </div>
                <h2 style="font-size: 1.55rem; font-weight: 700; color: #F8FAFC; margin: 4px 0 0 0;">
                    Fatigue Decay & Readiness Simulator
                </h2>
            </div>
            <span class="tech-tag indigo">REAL-TIME MODEL PREVIEW</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    sim_left, sim_right = st.columns([1, 1.45], gap="large")

    with sim_left:
        with st.container(border=True):
            st.markdown(
                "<div style=\"font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; color: #94A3B8; text-transform: uppercase; margin-bottom: 10px;\">SIMULATION PARAMETERS</div>",
                unsafe_allow_html=True,
            )
            sim_load = st.slider(
                "Recent Block Strain Index",
                min_value=20,
                max_value=140,
                value=75,
                step=5,
                help="Simulated acute fatigue accumulated from recent cycling sessions.",
                key="landing_sim_load",
            )
            sim_recovery = st.slider(
                "Recovery Window (Hours Since Last Ride)",
                min_value=4,
                max_value=72,
                value=24,
                step=2,
                key="landing_sim_recovery",
            )
            sim_ascent = st.slider(
                "Planned Route Ascent (Meters)",
                min_value=100,
                max_value=2500,
                value=650,
                step=50,
                key="landing_sim_ascent",
            )

    fig_sim, curr_fatigue, readiness = _build_decay_preview_chart(sim_load, sim_recovery, sim_ascent)

    if readiness >= 70:
        state_label = "OPTIMAL // PROGRESSIVE OVERLOAD"
        state_color = "#22D3EE"
        state_bg = "rgba(34, 211, 238, 0.10)"
        state_border = "rgba(34, 211, 238, 0.30)"
        target_km = int(55 + (readiness - 70) * 1.1)
        hr_cap = 172
    elif readiness >= 45:
        state_label = "BALANCED // AEROBIC TEMPO"
        state_color = "#A5B4FC"
        state_bg = "rgba(129, 140, 248, 0.10)"
        state_border = "rgba(129, 140, 248, 0.30)"
        target_km = int(38 + (readiness - 45) * 0.7)
        hr_cap = 156
    else:
        state_label = "STRAINED // ACTIVE RECOVERY"
        state_color = "#F472B6"
        state_bg = "rgba(236, 72, 153, 0.10)"
        state_border = "rgba(236, 72, 153, 0.32)"
        target_km = int(20 + readiness * 0.35)
        hr_cap = 136

    with sim_right:
        with st.container(border=True):
            st.markdown(
                f"""
                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; margin-bottom: 10px;">
                    <div style="background: {state_bg}; border: 1px solid {state_border}; color: {state_color}; font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; font-weight: 600; padding: 4px 10px; border-radius: 5px;">
                        {state_label}
                    </div>
                    <div style="display: flex; gap: 18px; font-family: 'JetBrains Mono', monospace; font-size: 0.78rem;">
                        <span style="color: #94A3B8;">READINESS: <strong style="color: {state_color};">{readiness:.0f}%</strong></span>
                        <span style="color: #94A3B8;">TARGET: <strong style="color: #F8FAFC;">{target_km} km</strong></span>
                        <span style="color: #94A3B8;">HR CAP: <strong style="color: #F8FAFC;">{hr_cap} bpm</strong></span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.plotly_chart(fig_sim, use_container_width=True, config={"displayModeBar": False})

    st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)

    # ============================================================
    # 4. INTERACTIVE CAPABILITY EXPLORER
    # ============================================================
    st.markdown(
        """
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; letter-spacing: 0.1em; color: #64748B; text-transform: uppercase; margin-bottom: 8px;">
            PLATFORM ARCHITECTURE // CORE PILLARS
        </div>
        """,
        unsafe_allow_html=True,
    )

    cap_tab1, cap_tab2, cap_tab3 = st.tabs([
        "01 // EXPONENTIAL FATIGUE DECAY",
        "02 // RF POWER & TERRAIN REGRESSOR",
        "03 // ADAPTIVE TARGET SYNTHESIS",
    ])

    with cap_tab1:
        st.markdown(
            """
            <div class="telemetry-panel" style="margin-bottom: 0;">
                <div style="font-weight: 600; color: #F8FAFC; font-size: 1.05rem; margin-bottom: 6px;">
                    Continuous Physiological Strain & Half-Life Recovery
                </div>
                <p style="color: #94A3B8; font-size: 0.88rem; line-height: 1.6; margin: 0;">
                    Instead of naive 7-day moving averages, the engine integrates normalized session strain across a 180-day window using exponential half-life decay. Positive and negative capacity deviations reveal whether your body is supercompensating or accumulating hidden fatigue.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with cap_tab2:
        st.markdown(
            """
            <div class="telemetry-panel" style="margin-bottom: 0;">
                <div style="font-weight: 600; color: #F8FAFC; font-size: 1.05rem; margin-bottom: 6px;">
                    Supervised Random Forest Power Modeling
                </div>
                <p style="color: #94A3B8; font-size: 0.88rem; line-height: 1.6; margin: 0;">
                    Using your one-time Sensor Calibration timeline, the pipeline separates rides recorded with a direct strain-gauge power meter from non-power rides. A Scikit-Learn Random Forest regressor learns your cadence, speed, gradient, and heart-rate signature to reconstruct wattage accurately.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with cap_tab3:
        st.markdown(
            """
            <div class="telemetry-panel" style="margin-bottom: 0;">
                <div style="font-weight: 600; color: #F8FAFC; font-size: 1.05rem; margin-bottom: 6px;">
                    Actionable Next-Session Prescriptions
                </div>
                <p style="color: #94A3B8; font-size: 0.88rem; line-height: 1.6; margin: 0;">
                    Every completed Garmin ride triggers an automated recalculation of your readiness envelope, outputting concrete next-ride distance, total elevation gain, and heart-rate ceiling guardrails in the Coach & Telemetry terminal.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)

    # ============================================================
    # 5. OPERATING PROTOCOL // 4-STAGE ONBOARDING WORKFLOW
    # ============================================================
    st.markdown(
        """
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; letter-spacing: 0.08em; color: #64748B; text-transform: uppercase; margin-bottom: 14px;">
            OPERATING PROTOCOL // SYSTEM WORKFLOW
        </div>
        """,
        unsafe_allow_html=True,
    )

    step_col1, step_col2 = st.columns(2, gap="large")

    with step_col1:
        st.markdown(
            """
            <div class="telemetry-panel" style="margin-bottom: 12px; min-height: 165px;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                    <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; color: #FF5500; text-transform: uppercase; font-weight: 600;">
                        STAGE 01 // SENSOR CALIBRATION
                    </div>
                    <span class="tech-tag">ONE-TIME SETUP</span>
                </div>
                <div style="font-weight: 600; color: #F8FAFC; font-size: 1rem; margin-bottom: 6px;">
                    Hardware & Timeline Setup
                </div>
                <p style="color: #7A889B; font-size: 0.83rem; line-height: 1.5; margin: 0;">
                    Navigate to <strong>Sensor Calibration</strong> in the sidebar. Specify whether your bicycle is equipped with a strain gauge power meter and set the installation month and year. This allows the machine learning pipeline to distinguish true recorded wattage from estimated power. <span style="color: #CBD5E1; font-weight: 500;">Required only once during initial platform onboarding.</span>
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open Sensor Calibration ->", use_container_width=True, key="stage1_jump"):
            _navigate_to("Setup Form")

        st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

        st.markdown(
            """
            <div class="telemetry-panel" style="margin-bottom: 12px; min-height: 165px;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                    <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; color: #FF5500; text-transform: uppercase; font-weight: 600;">
                        STAGE 03 // REAL-TIME WEBHOOK PUSH
                    </div>
                    <span class="tech-tag live">AUTOMATED</span>
                </div>
                <div style="font-weight: 600; color: #F8FAFC; font-size: 1rem; margin-bottom: 6px;">
                    Continuous Automatic Ingestion
                </div>
                <p style="color: #7A889B; font-size: 0.83rem; line-height: 1.5; margin: 0;">
                    Once your baseline archive is initialized, future rides sync with zero manual intervention. Completed activities recorded on your Garmin device automatically stream to the backend webhook listener, updating physiological decay curves in real time.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with step_col2:
        st.markdown(
            """
            <div class="telemetry-panel" style="margin-bottom: 12px; min-height: 165px;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                    <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; color: #FF5500; text-transform: uppercase; font-weight: 600;">
                        STAGE 02 // HISTORICAL ARCHIVE IMPORT
                    </div>
                    <span class="tech-tag">ONE-TIME SETUP</span>
                </div>
                <div style="font-weight: 600; color: #F8FAFC; font-size: 1rem; margin-bottom: 6px;">
                    Garmin OAuth & Archive Ingestion
                </div>
                <p style="color: #7A889B; font-size: 0.83rem; line-height: 1.5; margin: 0;">
                    Navigate to <strong>Activity Synchronization</strong>. Authorize with Garmin Connect via OAuth2 PKCE, then upload your exported Garmin data archive (<code>.zip</code> package containing raw <code>.fit</code> files) to train the baseline Random Forest models. <span style="color: #CBD5E1; font-weight: 500;">Required only once during initial platform onboarding.</span>
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open Activity Synchronization ->", use_container_width=True, key="stage2_jump"):
            _navigate_to("Sync")

        st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

        st.markdown(
            """
            <div class="telemetry-panel" style="margin-bottom: 12px; min-height: 165px;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                    <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; color: #FF5500; text-transform: uppercase; font-weight: 600;">
                        STAGE 04 // COACH TERMINAL
                    </div>
                    <span class="tech-tag active">CORE</span>
                </div>
                <div style="font-weight: 600; color: #F8FAFC; font-size: 1rem; margin-bottom: 6px;">
                    Telemetry & Training Targets
                </div>
                <p style="color: #7A889B; font-size: 0.83rem; line-height: 1.5; margin: 0;">
                    Open <strong>Coach & Telemetry</strong> to evaluate rolling fatigue curves, capacity variance, and training strain metrics. Review adaptive targets (distance, elevation, and heart rate ceiling) generated for your next workout session.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Launch Coach & Telemetry ->", type="primary", use_container_width=True, key="stage4_jump"):
            _navigate_to("Adaptive Cycling Coach")

    st.markdown("<div style='height: 26px;'></div>", unsafe_allow_html=True)

    # ============================================================
    # 6. INTERACTIVE FAQ ACCORDION
    # ============================================================
    st.markdown(
        """
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; letter-spacing: 0.08em; color: #64748B; text-transform: uppercase; margin-bottom: 10px;">
            FREQUENTLY ASKED QUESTIONS // PLATFORM NOTES
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Why are Sensor Calibration and Archive Ingestion one-time steps?"):
        st.write(
            "Your hardware timeline tells the ML pipeline when strain-gauge power data begins in your history, and your Garmin `.zip` archive initializes your 180-day baseline model. After this initial onboarding, Garmin Health API webhooks stream every new ride automatically."
        )

    with st.expander("Can I still use the platform without a strain-gauge power meter?"):
        st.write(
            "Yes. While direct mechanical wattage produces the highest prediction fidelity, you can select 'No' during Sensor Calibration and proceed using heart-rate, elevation, cadence, and speed-based physiological estimation."
        )

    with st.expander("How is my Garmin Connect data authenticated and stored?"):
        st.write(
            "Authentication uses Garmin Connect OAuth2 PKCE with signed session tokens. Only cycling telemetry required for fatigue modeling and training prescriptions is processed. Review the Privacy Protocol page in the sidebar for full details."
        )

    st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)

    # ============================================================
    # 7. TECHNICAL SPECS RIBBON
    # ============================================================
    st.markdown(
        """
        <div style="border-top: 1px solid rgba(148, 163, 184, 0.12); padding-top: 18px; display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px;">
            <div>
                <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; color: #64748B; text-transform: uppercase;">MODEL RUNTIME</div>
                <div style="font-size: 0.85rem; font-weight: 600; color: #CBD5E1; margin-top: 3px;">Scikit-Learn RF</div>
            </div>
            <div>
                <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; color: #64748B; text-transform: uppercase;">FATIGUE METRIC</div>
                <div style="font-size: 0.85rem; font-weight: 600; color: #CBD5E1; margin-top: 3px;">Exponential Half-Life</div>
            </div>
            <div>
                <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; color: #64748B; text-transform: uppercase;">INGESTION SOURCE</div>
                <div style="font-size: 0.85rem; font-weight: 600; color: #CBD5E1; margin-top: 3px;">Garmin Health API & Webhooks</div>
            </div>
            <div>
                <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; color: #64748B; text-transform: uppercase;">SAMPLING WINDOW</div>
                <div style="font-size: 0.85rem; font-weight: 600; color: #CBD5E1; margin-top: 3px;">180-Day Rolling</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
