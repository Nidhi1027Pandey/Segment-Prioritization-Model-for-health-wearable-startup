import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# ── PAGE CONFIG ──────────────────────────────────────────────────
st.set_page_config(
    page_title="HealthWear India — Startup Intelligence",
    page_icon="💡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── PALETTE ──────────────────────────────────────────────────────
BG       = "#111318"
BG_CARD  = "#1A1D26"
BG_CARD2 = "#1E2130"
VIOLET   = "#7C3AED"
VIOLET_L = "#A78BFA"
MINT     = "#10F5A0"
MINT_D   = "#059669"
CORAL    = "#FF6B6B"
CORAL_D  = "#DC2626"
WHITE    = "#F0F4FF"
GREY     = "#6B7280"
GREY_L   = "#9CA3AF"
BORDER   = "#2D3148"

# ── CSS ──────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600&display=swap');

.stApp {{
    background: {BG};
    color: {WHITE};
    font-family: 'Inter', sans-serif;
}}

[data-testid="stSidebar"] {{
    background: {BG_CARD};
    border-right: 1px solid {BORDER};
}}
[data-testid="stSidebar"] * {{
    color: {GREY_L} !important;
}}

/* Hero */
.hero-wrap {{
    background: linear-gradient(135deg, #0D0F1A 0%, #151828 60%, #0D0F1A 100%);
    border: 1px solid {BORDER};
    border-radius: 20px;
    padding: 48px 52px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
}}
.hero-wrap::before {{
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background:
        radial-gradient(ellipse at 80% 50%, rgba(124,58,237,0.08) 0%, transparent 60%),
        radial-gradient(ellipse at 20% 80%, rgba(16,245,160,0.05) 0%, transparent 50%);
    pointer-events: none;
}}

/* Heartbeat SVG line */
.heartbeat-line {{
    width: 100%;
    margin: 20px 0 28px;
}}

.hero-badge {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(124,58,237,0.15);
    border: 1px solid rgba(124,58,237,0.3);
    border-radius: 100px;
    padding: 5px 14px;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: {VIOLET_L};
    margin-bottom: 20px;
}}
.hero-title {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 44px;
    font-weight: 700;
    color: {WHITE};
    line-height: 1.1;
    margin-bottom: 14px;
}}
.hero-title .accent {{
    color: {MINT};
}}
.hero-sub {{
    font-size: 15px;
    color: {GREY_L};
    font-weight: 300;
    max-width: 560px;
    line-height: 1.7;
    margin-bottom: 28px;
}}
.stat-pill {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(255,255,255,0.04);
    border: 1px solid {BORDER};
    border-radius: 8px;
    padding: 8px 16px;
    margin-right: 10px;
    margin-bottom: 8px;
    font-size: 12px;
    color: {GREY_L};
    font-weight: 500;
}}
.stat-pill strong {{
    color: {WHITE};
    font-weight: 600;
}}

/* Segment cards */
.seg-card {{
    background: {BG_CARD};
    border: 1px solid {BORDER};
    border-radius: 14px;
    padding: 20px 18px;
    height: 100%;
    position: relative;
    overflow: hidden;
    transition: border-color 0.2s;
}}
.seg-card:hover {{ border-color: {VIOLET}; }}
.seg-card::after {{
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    border-radius: 14px 14px 0 0;
}}
.seg-rank {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 8px;
}}
.seg-name {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 16px;
    font-weight: 600;
    color: {WHITE};
    margin-bottom: 6px;
    line-height: 1.2;
}}
.seg-usecase {{
    font-size: 11px;
    color: {GREY};
    margin-bottom: 14px;
    line-height: 1.5;
}}
.seg-score {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 36px;
    font-weight: 700;
    line-height: 1;
}}
.seg-denom {{
    font-size: 14px;
    color: {GREY};
    font-weight: 400;
}}
.seg-bar {{
    height: 3px;
    background: rgba(255,255,255,0.06);
    border-radius: 2px;
    margin-top: 12px;
    overflow: hidden;
}}

/* Section headers */
.sec-tag {{
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: {MINT};
    margin-bottom: 6px;
    font-family: 'Space Grotesk', sans-serif;
}}
.sec-head {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 26px;
    font-weight: 700;
    color: {WHITE};
    margin-bottom: 4px;
}}
.sec-sub {{
    font-size: 13px;
    color: {GREY};
    margin-bottom: 20px;
}}

/* Insight box */
.insight-card {{
    background: rgba(124,58,237,0.08);
    border: 1px solid rgba(124,58,237,0.2);
    border-radius: 10px;
    padding: 14px 18px;
    margin-top: 14px;
    font-size: 13px;
    color: {GREY_L};
    line-height: 1.65;
}}

/* Competition badge */
.comp-badge {{
    display: inline-block;
    padding: 3px 10px;
    border-radius: 100px;
    font-size: 11px;
    font-weight: 600;
    margin: 2px;
}}

/* Divider */
.div-line {{
    border: none;
    border-top: 1px solid {BORDER};
    margin: 36px 0;
    opacity: 0.5;
}}

#MainMenu, footer, .stDeployButton {{ display: none; }}
</style>
""", unsafe_allow_html=True)

# ── CHART THEME ──────────────────────────────────────────────────
def chart_theme(fig, height=400, title=""):
    fig.update_layout(
        height=height,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color=GREY_L, size=12),
        xaxis=dict(gridcolor=BORDER, zeroline=False,
                   tickfont=dict(color=GREY_L)),
        yaxis=dict(gridcolor=BORDER, zeroline=False,
                   tickfont=dict(color=GREY_L)),
        margin=dict(l=20, r=30, t=40, b=20),
        legend=dict(bgcolor="rgba(0,0,0,0)",
                    font=dict(color=GREY_L)),
        title=dict(text=title,
                   font=dict(color=WHITE, size=14,
                             family="Space Grotesk"))
    )
    return fig

# ── DATA ─────────────────────────────────────────────────────────
data_path = "C:/Users/hprai/OneDrive/Desktop/Python/Healtcare/India healthcare Analysis/Data"

segments = ["Urban Fitness", "Cardiac Patients",
            "Diabetic Patients", "Corporate Wellness",
            "Elderly Monitoring"]

dimensions = ["Willingness to Pay", "Segment Size",
              "CAC (inv.)", "Clinical Validation (inv.)",
              "Competition (inv.)", "Distribution Clarity",
              "Retention Potential", "Insurance Linkage"]

# Raw scores — updated with research data
# Urban Fitness competition drops to 1 (data-confirmed)
# Corporate Wellness competition rises to 7 (data-confirmed)
raw_scores_data = pd.DataFrame([
    [6,  9,  8,  7,  8],   # Willingness to Pay
    [10, 6,  9,  6,  8],   # Segment Size
    [4,  7,  8,  9,  5],   # CAC (inv.)
    [10, 3,  6,  9,  5],   # Clinical Validation (inv.)
    [1,  6,  5,  7,  8],   # Competition (inv.) — UPDATED
    [7,  8,  9,  9,  5],   # Distribution Clarity
    [4,  9,  10, 6,  8],   # Retention Potential
    [4,  8,  7,  10, 4],   # Insurance Linkage — UPDATED
], columns=segments, index=dimensions)

# Normalize
def normalize_row(row):
    mn, mx = row.min(), row.max()
    if mx == mn:
        return row.apply(lambda x: 5.0)
    return (row - mn) / (mx - mn) * 10

normalized = raw_scores_data.apply(normalize_row, axis=1)

# Base weights
BASE_WEIGHTS = pd.Series({
    "Willingness to Pay":         0.25,
    "Segment Size":               0.15,
    "CAC (inv.)":                 0.15,
    "Clinical Validation (inv.)": 0.10,
    "Competition (inv.)":         0.10,
    "Distribution Clarity":       0.15,
    "Retention Potential":        0.05,
    "Insurance Linkage":          0.05
})

weighted = normalized.multiply(BASE_WEIGHTS, axis=0)
scores = weighted.sum().round(2)
ranked = scores.sort_values(ascending=False).reset_index()
ranked.columns = ["segment", "score"]

# Segment metadata
SEG_META = {
    "Urban Fitness":    {"icon": "🏃", "use": "Steps, sleep, heart rate", "risk": "high"},
    "Cardiac Patients": {"icon": "❤️", "use": "ECG, arrhythmia, BP monitoring", "risk": "medium"},
    "Diabetic Patients":{"icon": "🩸", "use": "Glucose companion, activity tracking", "risk": "medium"},
    "Corporate Wellness":{"icon":"🏢", "use": "Employee health, productivity", "risk": "low"},
    "Elderly Monitoring":{"icon":"👴", "use": "Fall detection, vitals, reminders", "risk": "low"},
}

RANK_COLORS = [MINT, VIOLET_L, "#60A5FA", "#FBBF24", CORAL]

# ── SIDEBAR ──────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
    <div style='padding:8px 0 20px;'>
        <div style='font-family:Space Grotesk,sans-serif;
                    font-size:10px;font-weight:600;
                    letter-spacing:0.2em;text-transform:uppercase;
                    color:{MINT};margin-bottom:10px;'>
            Startup Intelligence
        </div>
        <div style='font-family:Space Grotesk,sans-serif;
                    font-size:20px;font-weight:700;
                    color:{WHITE};line-height:1.2;
                    margin-bottom:10px;'>
            HealthWear<br>India
        </div>
        <div style='font-size:12px;color:{GREY};
                    line-height:1.7;'>
            Segment prioritization for an Indian health 
            wearables startup at Series A
        </div>
    </div>
    <hr style='border:none;border-top:1px solid {BORDER};
               margin:12px 0;'>
    <div style='font-size:10px;letter-spacing:0.15em;
                text-transform:uppercase;color:{MINT};
                opacity:0.7;margin-bottom:10px;
                font-weight:600;font-family:Space Grotesk;'>
        Startup Profile
    </div>
    <div style='font-size:12px;color:{GREY_L};line-height:2;'>
        <b style='color:{WHITE};'>Stage:</b> Series A<br>
        <b style='color:{WHITE};'>Funding:</b> ₹40–50 crore<br>
        <b style='color:{WHITE};'>Runway:</b> 18–24 months<br>
        <b style='color:{WHITE};'>Goal:</b> Product-market fit<br>
        <b style='color:{WHITE};'>Market:</b> India
    </div>
    <hr style='border:none;border-top:1px solid {BORDER};
               margin:12px 0;'>
    <div style='font-size:10px;letter-spacing:0.15em;
                text-transform:uppercase;color:{MINT};
                opacity:0.7;margin-bottom:10px;
                font-weight:600;font-family:Space Grotesk;'>
        Data Sources
    </div>
    <div style='font-size:11px;color:{GREY};line-height:2;'>
        IRDAI Annual Report 2024-25<br>
        Tracxn / CBInsights<br>
        Inc42 / YourStory funding data<br>
        ICMR / Population Projections<br>
        ABDM Dashboard Jun 2026
    </div>
    <hr style='border:none;border-top:1px solid {BORDER};
               margin:12px 0;'>
    <div style='font-size:10px;color:{GREY};
                text-align:center;line-height:1.8;'>
        Author-Nidhi Pandey
    </div>
    """, unsafe_allow_html=True)




# ── HERO ─────────────────────────────────────────────────────────
st.markdown(f"""
<div class='hero-wrap'>
    <div class='hero-badge'>
        💡 Startup Segment Intelligence · India · 2026
    </div>
    <div class='hero-title'>
        Which patients will pay for<br>
        your <span class='accent'>wearable</span> first?
    </div>
    <div class='hero-sub'>
        A data-driven segment prioritization model for an Indian 
        health wearables startup with ₹40–50 crore funding which ranks 5 customer segments across 8 go-to-market dimensions 
        to identify the fastest path to product-market fit.
    </div>
</div>
""", unsafe_allow_html=True)

# ── HEARTBEAT LINE — Plotly  ────
x_pts = [0,  80, 120, 140, 160, 180, 200, 220,
         300, 340, 360, 380, 400, 420, 440,
         520, 560, 580, 600, 620, 640, 660, 740, 800]
y_pts = [30, 30,  30,  5,  55,  15,  45,  30,
         30,  30,   8,  52,  20,  42,  30,
         30,  30,  10,  50,  18,  44,  30,  30,  30]
seg_colors = (
    [VIOLET] * 8 +
    [VIOLET_L] * 7 +
    [MINT] * 9
)

fig_hb = go.Figure()
for i in range(len(x_pts) - 1):
    fig_hb.add_trace(go.Scatter(
        x=[x_pts[i], x_pts[i+1]],
        y=[y_pts[i], y_pts[i+1]],
        mode="lines",
        line=dict(color=seg_colors[i], width=3),
        showlegend=False
    ))

fig_hb.update_layout(
    height=70,
    margin=dict(l=0, r=0, t=0, b=0),
    plot_bgcolor="#0D0F1A",
    paper_bgcolor="#0D0F1A",
    xaxis=dict(visible=False, range=[0, 800]),
    yaxis=dict(visible=False, range=[0, 60]),
)
st.plotly_chart(fig_hb, use_container_width=True,
                config={"displayModeBar": False})


st.markdown(f"""
<div style='background:linear-gradient(135deg,#0D0F1A 0%,#151828 60%,#0D0F1A 100%);
            border:1px solid {BORDER};border-top:none;
            border-radius:0 0 20px 20px;
            padding:16px 52px 32px;margin-bottom:32px;'>
    <span class='stat-pill'><strong>5</strong> Segments Scored</span>
    <span class='stat-pill'><strong>8</strong> Go-to-Market Dimensions</span>
    <span class='stat-pill'><strong>₹40-50Cr</strong> Deployment Budget</span>
    <span class='stat-pill'><strong>101M</strong> Diabetics in India</span>
    <span class='stat-pill'><strong>$355M</strong> Raised in Fitness Wearables</span>
</div>
""", unsafe_allow_html=True)


# ── SEGMENT RANKING CARDS ────────────────────────────────────────
st.markdown(f"""
<div class='sec-tag'>Primary Output</div>
<div class='sec-head'>Segment Attractiveness Rankings</div>
<div class='sec-sub'>
    Which customer segment gives your startup the fastest path 
    to ₹1 of revenue?
</div>
""", unsafe_allow_html=True)

cols = st.columns(5)
rank_labels = ["Go here first", "Strong bet",
               "Worth exploring", "Tread carefully",
               "Avoid for now"]

for i, col in enumerate(cols):
    with col:
        seg = ranked.iloc[i]["segment"]
        score = ranked.iloc[i]["score"]
        meta = SEG_META[seg]
        color = RANK_COLORS[i]
        bar_w = int((score / 10) * 100)
        st.markdown(f"""
        <div class='seg-card' style='border-top:2px solid {color};'>
            <div class='seg-rank' style='color:{color};'>
                {rank_labels[i]}
            </div>
            <div style='font-size:22px;margin-bottom:4px;'>
                {meta["icon"]}
            </div>
            <div class='seg-name'>{seg}</div>
            <div class='seg-usecase'>{meta["use"]}</div>
            <div class='seg-score' style='color:{color};'>
                {score}<span class='seg-denom'>/10</span>
            </div>
            <div class='seg-bar'>
                <div style='width:{bar_w}%;height:100%;
                            background:{color};
                            border-radius:2px;'></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ── CHARTS ROW ───────────────────────────────────────────────────
st.markdown("<div class='div-line'></div>", unsafe_allow_html=True)

col_left, col_right = st.columns(2)

with col_left:
    st.markdown(f"""
    <div class='sec-tag'>Rankings</div>
    <div class='sec-head'>Attractiveness Scores</div>
    """, unsafe_allow_html=True)

    fig_bar = go.Figure(go.Bar(
        x=ranked["score"],
        y=ranked["segment"],
        orientation="h",
        marker=dict(
            color=RANK_COLORS,
            line=dict(color="rgba(0,0,0,0)")
        ),
        text=ranked["score"].apply(lambda x: f"{x:.2f}"),
        textposition="outside",
        textfont=dict(color=WHITE, size=13,
                      family="Space Grotesk")
    ))
    fig_bar = chart_theme(fig_bar,
                          title="Score out of 10")
    fig_bar.update_xaxes(range=[0, 9])
    st.plotly_chart(fig_bar, use_container_width=True)

with col_right:
    st.markdown(f"""
    <div class='sec-tag'>Competitive Landscape</div>
    <div class='sec-head'>Funding by Segment</div>
    """, unsafe_allow_html=True)

    comp_data = pd.DataFrame({
        "segment": segments,
        "funded_startups": [4, 3, 3, 1, 1],
        "total_funding_usd_mn": [355, 60, 52, 5, 16],
        "competition_score": [1, 6, 5, 7, 8]
    })

    fig_bubble = go.Figure()
    for i, row in comp_data.iterrows():
        color = RANK_COLORS[
            ranked[ranked["segment"] ==
                   row["segment"]].index[0]
            if len(ranked[ranked["segment"] ==
                          row["segment"]]) > 0
            else 0]
        fig_bubble.add_trace(go.Scatter(
            x=[row["total_funding_usd_mn"]],
            y=[row["funded_startups"]],
            mode="markers+text",
            name=row["segment"],
            text=[row["segment"].replace(" ", "<br>")],
            textposition="top center",
            textfont=dict(size=10, color=WHITE,
                          family="Inter"),
            marker=dict(
                size=row["total_funding_usd_mn"] / 8 + 20,
                color=color,
                opacity=0.85,
                line=dict(color="rgba(255,255,255,0.1)",
                          width=1)
            )
        ))

    fig_bubble = chart_theme(
        fig_bubble,
        title="Bubble size = total funding raised")
    fig_bubble.update_xaxes(
        title="Total funding raised (USD million)")
    fig_bubble.update_yaxes(
        title="Number of funded startups")
    fig_bubble.update_layout(showlegend=False)
    st.plotly_chart(fig_bubble, use_container_width=True)

st.markdown(f"""
<div class='insight-card'>
    💡 <strong style='color:{WHITE};'>Read this together:</strong>
    Segments with high funding (left chart) are crowded — 
    Urban Fitness has attracted <strong>$355M</strong> from 
    GOQii, Ultrahuman, Noise, and Bonatra alone. 
    Elderly Monitoring has only <strong>$16M</strong> deployed 
    and just 1 funded player. For a ₹40–50 crore startup, 
    <strong style='color:{MINT};'>low competition + high 
    willingness to pay</strong> is the winning combination.
</div>
""", unsafe_allow_html=True)

# ── DIMENSION BREAKDOWN ──────────────────────────────────────────
st.markdown("<div class='div-line'></div>", unsafe_allow_html=True)

st.markdown(f"""
<div class='sec-tag'>Deep Dive</div>
<div class='sec-head'>Why does each segment score this way?</div>
<div class='sec-sub'>
    Select a segment to see its full dimension breakdown
</div>
""", unsafe_allow_html=True)

selected = st.selectbox(
    "segment",
    options=ranked["segment"].tolist(),
    format_func=lambda x:
        f"{SEG_META[x]['icon']} {x}",
    label_visibility="collapsed"
)

seg_norm = normalized[selected]
seg_df = pd.DataFrame({
    "Dimension": seg_norm.index,
    "Score": seg_norm.values.round(1)
}).sort_values("Score", ascending=True)

col_r, col_b = st.columns(2)

with col_r:
    fig_radar = go.Figure(go.Scatterpolar(
        r=seg_df["Score"].tolist() +
          [seg_df["Score"].iloc[0]],
        theta=seg_df["Dimension"].tolist() +
              [seg_df["Dimension"].iloc[0]],
        fill="toself",
        fillcolor=f"rgba(16,245,160,0.08)",
        line=dict(color=MINT, width=2.5),
        marker=dict(color=MINT, size=7)
    ))
    fig_radar.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(
                visible=True, range=[0, 10],
                gridcolor=BORDER,
                tickfont=dict(color=GREY, size=9),
                tickcolor=BORDER
            ),
            angularaxis=dict(
                gridcolor=BORDER,
                tickfont=dict(color=GREY_L, size=10,
                              family="Inter")
            )
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=GREY_L, family="Inter"),
        margin=dict(l=50, r=50, t=50, b=50),
        height=380,
        title=dict(
            text=f"{SEG_META[selected]['icon']} {selected}",
            font=dict(color=WHITE, size=14,
                      family="Space Grotesk"))
    )
    st.plotly_chart(fig_radar, use_container_width=True)

with col_b:
    bar_colors_dim = [
        MINT if s >= 7
        else VIOLET_L if s >= 4
        else CORAL
        for s in seg_df["Score"]
    ]
    fig_dim = go.Figure(go.Bar(
        x=seg_df["Score"],
        y=seg_df["Dimension"],
        orientation="h",
        marker=dict(color=bar_colors_dim,
                    line=dict(color="rgba(0,0,0,0)")),
        text=seg_df["Score"],
        textposition="outside",
        textfont=dict(color=WHITE, size=12,
                      family="Inter")
    ))
    fig_dim = chart_theme(fig_dim, height=380,
                           title="Score per dimension")
    fig_dim.update_xaxes(range=[0, 12])
    st.plotly_chart(fig_dim, use_container_width=True)

top_d = seg_df.loc[seg_df["Score"].idxmax(), "Dimension"]
low_d = seg_df.loc[seg_df["Score"].idxmin(), "Dimension"]
tot = scores[selected]
meta = SEG_META[selected]

st.markdown(f"""
<div class='insight-card'>
    {meta["icon"]} <strong style='color:{WHITE};'>{selected}</strong>
    scores <strong style='color:{MINT};'>{tot}/10</strong> overall.
    Strongest: <strong style='color:{MINT};'>{top_d}</strong>.
    Weakest: <strong style='color:{CORAL};'>{low_d}</strong>.
    Risk level: <strong style='color:{
        MINT if meta["risk"]=="low"
        else VIOLET_L if meta["risk"]=="medium"
        else CORAL};'>
        {meta["risk"].upper()}</strong>.
    <br><br>
    <span style='color:{GREY};font-size:12px;'>
        🟢 Green = strong (7+) &nbsp;·&nbsp;
        🟣 Purple = moderate (4–7) &nbsp;·&nbsp;
        🔴 Red = weakness (&lt;4)
    </span>
</div>
""", unsafe_allow_html=True)

# ── COMPETITION INTELLIGENCE ─────────────────────────────────────
st.markdown("<div class='div-line'></div>", unsafe_allow_html=True)

st.markdown(f"""
<div class='sec-tag'>Market Intelligence</div>
<div class='sec-head'>Who are you up against?</div>
<div class='sec-sub'>
    Real startups, real funding — know your competition 
    before entering a segment
</div>
""", unsafe_allow_html=True)

comp_filter = st.selectbox(
    "comp_seg",
    options=["All segments"] + segments,
    label_visibility="collapsed"
)

competition_full = pd.DataFrame({
    "Company": ["GOQii", "Ultrahuman", "Noise/boAt",
                 "Bonatra", "Tricog Health", "Sunfox",
                 "Dozee", "BeatO", "Sugar.fit", "Emoha"],
    "Segment": ["Urban Fitness", "Urban Fitness",
                 "Urban Fitness", "Urban Fitness",
                 "Cardiac Patients", "Cardiac Patients",
                 "Cardiac Patients",
                 "Diabetic Patients", "Diabetic Patients",
                 "Elderly Monitoring"],
    "Funding (USD M)": [110, 144.77, 100, 0.67,
                         25, 2.29, 32,
                         33, 16, 15.76],
    "Stage": ["Series C", "Series C", "Growth",
               "Pre-seed", "Series B", "Pre-Series",
               "Debt", "Series B", "Series A", "Series B"],
    "Threat Level": ["🔴 High", "🔴 High", "🔴 High",
                      "🟡 Medium", "🟡 Medium", "🟢 Low",
                      "🟡 Medium", "🔴 High", "🟡 Medium",
                      "🟢 Low"]
})

if comp_filter != "All segments":
    display_comp = competition_full[
        competition_full["Segment"] == comp_filter]
else:
    display_comp = competition_full

st.dataframe(
    display_comp.reset_index(drop=True),
    use_container_width=True,
    hide_index=True
)

# ── WEIGHT SLIDERS ───────────────────────────────────────────────
st.markdown("<div class='div-line'></div>", unsafe_allow_html=True)

st.markdown(f"""
<div class='sec-tag'>Sensitivity Analysis</div>
<div class='sec-head'>Tune the model to your thesis</div>
<div class='sec-sub'>
    Every startup thinks differently about what matters most. 
    Adjust weights and see which segment wins under your assumptions.
</div>
""", unsafe_allow_html=True)

cs, cr = st.columns([1, 2])

with cs:
    st.markdown(f"""
    <div style='font-size:11px;color:{GREY};
                margin-bottom:12px;line-height:1.6;'>
        Move sliders to match your startup's priorities. 
        Must sum to 100%.
    </div>
    """, unsafe_allow_html=True)

    w1 = st.slider("💰 Willingness to Pay",   0, 40, 25, 5)
    w2 = st.slider("📊 Segment Size",          0, 25, 15, 5)
    w3 = st.slider("📉 Customer Acq. Cost",    0, 25, 15, 5)
    w4 = st.slider("🏥 Clinical Validation",   0, 20, 10, 5)
    w5 = st.slider("⚔️ Competition",           0, 20, 10, 5)
    w6 = st.slider("🚀 Distribution Clarity",  0, 25, 15, 5)
    w7 = st.slider("🔄 Retention Potential",   0, 15,  5, 5)
    w8 = st.slider("🏦 Insurance Linkage",     0, 15,  5, 5)

    tw = w1+w2+w3+w4+w5+w6+w7+w8

    if tw != 100:
        st.markdown(f"""
        <div style='background:rgba(255,107,107,0.1);
                    border:1px solid rgba(255,107,107,0.3);
                    border-radius:8px;padding:10px 14px;
                    font-size:12px;color:{CORAL};
                    margin-top:8px;'>
            ⚠️ Weights = <strong>{tw}%</strong>. 
            Adjust to reach 100%.
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style='background:rgba(16,245,160,0.08);
                    border:1px solid rgba(16,245,160,0.2);
                    border-radius:8px;padding:10px 14px;
                    font-size:12px;color:{MINT};
                    margin-top:8px;'>
            ✅ 100% — rankings updated live
        </div>""", unsafe_allow_html=True)

with cr:
    if tw == 100:
        nw = pd.Series({
            "Willingness to Pay":         w1/100,
            "Segment Size":               w2/100,
            "CAC (inv.)":                 w3/100,
            "Clinical Validation (inv.)": w4/100,
            "Competition (inv.)":         w5/100,
            "Distribution Clarity":       w6/100,
            "Retention Potential":        w7/100,
            "Insurance Linkage":          w8/100
        })

        ns = normalized.multiply(nw, axis=0).sum()
        nr = ns.round(2).sort_values(
            ascending=False).reset_index()
        nr.columns = ["segment", "score"]

        nr_colors = [
            RANK_COLORS[ranked[
                ranked["segment"] == s].index[0]]
            if len(ranked[ranked["segment"] == s]) > 0
            else GREY
            for s in nr["segment"]
        ]

        fig_n = go.Figure(go.Bar(
            x=nr["score"],
            y=nr["segment"].apply(
                lambda x: f"{SEG_META[x]['icon']} {x}"),
            orientation="h",
            marker=dict(
                color=nr_colors,
                line=dict(color="rgba(0,0,0,0)")
            ),
            text=nr["score"].apply(
                lambda x: f"{x:.2f}"),
            textposition="outside",
            textfont=dict(color=WHITE, size=13,
                          family="Space Grotesk")
        ))
        fig_n = chart_theme(
            fig_n, title="Updated Rankings")
        fig_n.update_xaxes(range=[0, 11])
        st.plotly_chart(fig_n, use_container_width=True)

        orig = ranked["segment"].tolist()
        new = nr["segment"].tolist()
        if orig != new:
            st.markdown(f"""
            <div class='insight-card'
                 style='border-color:rgba(251,191,36,0.3);
                        background:rgba(251,191,36,0.06);'>
                ⚡ Rankings shifted! Original #1:
                <strong>{SEG_META[orig[0]]['icon']} 
                {orig[0]}</strong> →
                New #1:
                <strong style='color:{MINT};'>
                {SEG_META[new[0]]['icon']} {new[0]}
                </strong>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class='insight-card'>
                ✅ Rankings unchanged — your top segment is 
                robust to these weight adjustments.
            </div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style='display:flex;align-items:center;
                    justify-content:center;height:300px;
                    color:{BORDER};font-size:14px;
                    border:1px dashed {BORDER};
                    border-radius:14px;
                    font-family:Space Grotesk;'>
            👈 Adjust sliders to reach 100%
        </div>""", unsafe_allow_html=True)

# ── RECOMMENDATION BOX ───────────────────────────────────────────
st.markdown("<div class='div-line'></div>", unsafe_allow_html=True)

top_seg = ranked.iloc[0]["segment"]
top_score = ranked.iloc[0]["score"]
top_meta = SEG_META[top_seg]

st.markdown(f"""
<div style='background:linear-gradient(135deg,
            rgba(16,245,160,0.06) 0%,
            rgba(124,58,237,0.06) 100%);
            border:1px solid rgba(16,245,160,0.15);
            border-radius:16px;padding:32px 36px;
            margin-bottom:32px;'>
    <div style='font-family:Space Grotesk,sans-serif;
                font-size:10px;font-weight:600;
                letter-spacing:0.2em;text-transform:uppercase;
                color:{MINT};margin-bottom:12px;'>
        Our Recommendation
    </div>
    <div style='font-family:Space Grotesk,sans-serif;
                font-size:28px;font-weight:700;
                color:{WHITE};margin-bottom:12px;'>
        {top_meta["icon"]} Start with {top_seg}
    </div>
    <div style='font-size:14px;color:{GREY_L};
                line-height:1.8;max-width:680px;'>
        With a score of <strong style='color:{MINT};'>
        {top_score}/10</strong>, {top_seg} offers 
        the strongest combination of willingness to pay, 
        accessible distribution, and low competitive intensity 
        for a ₹40–50 crore Series A startup. 
        This segment allows you to generate early revenue 
        without burning your runway on regulatory approvals 
        or mass consumer marketing. 
        <br><br>
        <strong style='color:{WHITE};'>Suggested first move:</strong> 
        Partner with 3–5 hospitals or clinics for a 
        pilot deployment. This gives you real-world validation 
        data, a credible case study for Series B fundraising, 
        and a reimbursable revenue model through employer 
        or insurance channels.
    </div>
</div>
""", unsafe_allow_html=True)

# ── FOOTER ───────────────────────────────────────────────────────
st.markdown(f"""
<div style='text-align:center;padding:16px 0 40px;'>
    <div style='font-family:Space Grotesk,sans-serif;
                font-size:16px;color:{GREY};
                margin-bottom:8px;'>
        HealthWear India — Startup Segment Intelligence
    </div>
    <div style='font-size:11px;color:{BORDER};
                line-height:2;'>
        Data: IRDAI 2024-25 · Tracxn · CBInsights · 
        ICMR · Population Projections · Jun 2026<br>
        Analysis by Nidhi Pandey
    </div>
</div>
""", unsafe_allow_html=True)


