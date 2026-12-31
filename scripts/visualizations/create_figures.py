"""
Generate all publication figures for Life Was Better Back When Things Were Worse.

Outputs light and dark variants of each chart to reports/figures/light/ and
reports/figures/dark/. All figures use the Archipelago color palette matching
the site's CSS theme.

Run this script before rendering the Quarto site:
  python scripts/visualizations/create_figures.py

Dependencies: pandas, plotly, geopandas, kaleido
"""

from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio

# ── Paths ─────────────────────────────────────────────────────────────────────

ROOT = Path(__file__).resolve().parents[2]
PROC = ROOT / "data" / "processed"
OUT_LIGHT = ROOT / "reports" / "figures" / "light"
OUT_DARK = ROOT / "reports" / "figures" / "dark"
OUT_LIGHT.mkdir(parents=True, exist_ok=True)
OUT_DARK.mkdir(parents=True, exist_ok=True)

# ── Archipelago palette ───────────────────────────────────────────────────────

LIGHT = dict(
    bg="#f4f1eb",
    plot_bg="#ece8e0",
    text="#252320",
    text_muted="#6b6559",
    grid="#d5cfc6",
    series1="#1a3a52",   # deep navy
    series2="#2d7d8e",   # sea-glass teal
    series3="#c0634a",   # muted coral
    muted="#a0968a",
    reference="#7a7368",
    accent="#c0634a",
    ci_fill="rgba(44,125,142,0.15)",
    increase="#2d7d8e",  # teal for improvements
    decrease="#c0634a",  # coral for deteriorations
)

DARK = dict(
    bg="#0d1e2b",
    plot_bg="#132535",
    text="#ddd8d0",
    text_muted="#8b8077",
    grid="#1f3348",
    series1="#5bbcc9",   # sea-glass teal
    series2="#7ab8c8",   # lighter teal
    series3="#d4845e",   # warm coral
    muted="#7a7068",
    reference="#5a5248",
    accent="#d4845e",
    ci_fill="rgba(91,188,201,0.15)",
    increase="#5bbcc9",
    decrease="#d4845e",
)

EXPORT_W = 900
EXPORT_H = 500
EXPORT_SCALE = 2.0  # 150 dpi effective


# ── Shared layout builder ─────────────────────────────────────────────────────

def base_layout(pal, title, subtitle="", height=EXPORT_H, margin=None):
    """Return a dict of layout kwargs matching the Archipelago theme."""
    if margin is None:
        margin = dict(l=60, r=40, t=90 if subtitle else 70, b=60)
    return dict(
        title=dict(
            text=f"<b>{title}</b>" + (f"<br><sup>{subtitle}</sup>" if subtitle else ""),
            font=dict(size=16, color=pal["text"], family="Georgia, serif"),
            x=0,
            xanchor="left",
            pad=dict(l=0, t=4),
        ),
        paper_bgcolor=pal["bg"],
        plot_bgcolor=pal["plot_bg"],
        font=dict(color=pal["text"], size=11, family="Segoe UI, system-ui, sans-serif"),
        height=height,
        margin=margin,
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            borderwidth=0,
            font=dict(size=10, color=pal["text"]),
        ),
        xaxis=dict(
            gridcolor=pal["grid"],
            linecolor=pal["grid"],
            tickfont=dict(color=pal["text_muted"]),
            title_font=dict(color=pal["text_muted"]),
        ),
        yaxis=dict(
            gridcolor=pal["grid"],
            linecolor=pal["grid"],
            tickfont=dict(color=pal["text_muted"]),
            title_font=dict(color=pal["text_muted"]),
        ),
    )


def save(fig, name, pal_name):
    out_dir = OUT_LIGHT if pal_name == "light" else OUT_DARK
    path = out_dir / f"{name}.png"
    fig.write_image(str(path), width=EXPORT_W, height=EXPORT_H, scale=EXPORT_SCALE)
    print(f"  {pal_name}: {path.name}")


def save_tall(fig, name, pal_name, height=600):
    out_dir = OUT_LIGHT if pal_name == "light" else OUT_DARK
    path = out_dir / f"{name}.png"
    fig.write_image(str(path), width=EXPORT_W, height=height, scale=EXPORT_SCALE)
    print(f"  {pal_name}: {path.name}")


# ── 1. National income trend ─────────────────────────────────────────────────

def fig_income_trend(pal, pal_name):
    df = pd.read_csv(PROC / "national_income_1967_2025.csv")

    fig = go.Figure()

    # Median line
    fig.add_trace(go.Scatter(
        x=df["year"], y=df["median_2025"] / 1000,
        mode="lines",
        name="Median household income",
        line=dict(color=pal["series1"], width=2.5),
        hovertemplate="%{x}: $%{y:.1f}K<extra></extra>",
    ))

    # 1996 reference point
    val_1996 = df.loc[df["year"] == 1996, "median_2025"].values[0] / 1000
    val_2025 = df.loc[df["year"] == 2025, "median_2025"].values[0] / 1000
    pct = (val_2025 - val_1996) / val_1996 * 100

    fig.add_vline(x=1996, line_dash="dot", line_color=pal["reference"], line_width=1)
    fig.add_annotation(
        x=1996, y=val_1996,
        text=f"1996: ${val_1996:.0f}K",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text_muted"]),
        ax=30, ay=-30,
        arrowcolor=pal["reference"],
    )
    fig.add_annotation(
        x=2025, y=val_2025,
        text=f"2025: ${val_2025:.0f}K (+{pct:.0f}%)",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=-60, ay=-30,
        arrowcolor=pal["series1"],
    )

    fig.update_layout(
        **base_layout(
            pal,
            "Real Median Household Income, 1967–2025",
            "Inflation-adjusted (2025 dollars, C-CPI-U/R-CPI-U-RS). Source: Census Bureau CPS H-05.",
        ),
        yaxis_title="Thousands (2025$)",
        xaxis_title=None,
        showlegend=False,
    )
    save(fig, "income_trend", pal_name)


# ── 2. Life expectancy ────────────────────────────────────────────────────────

def fig_life_expectancy(pal, pal_name):
    df = pd.read_csv(PROC / "national_life_expectancy_1900_2023.csv")
    df = df[df["year"] >= 1960].copy()

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["both_sexes"],
        mode="lines", name="Both sexes",
        line=dict(color=pal["series1"], width=2.5),
        hovertemplate="%{x}: %{y:.2f} yrs<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=df["year"], y=df["female"],
        mode="lines", name="Female",
        line=dict(color=pal["series2"], width=1.5, dash="dot"),
    ))
    fig.add_trace(go.Scatter(
        x=df["year"], y=df["male"],
        mode="lines", name="Male",
        line=dict(color=pal["series3"], width=1.5, dash="dot"),
    ))

    # COVID annotation
    covid = df.loc[df["year"] == 2020, "both_sexes"].values[0]
    fig.add_annotation(
        x=2020, y=covid,
        text="COVID-19<br>decline",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=9, color=pal["text_muted"]),
        ax=30, ay=30,
        arrowcolor=pal["reference"],
    )

    # 1996 reference
    fig.add_vline(x=1996, line_dash="dot", line_color=pal["reference"], line_width=1)

    layout = base_layout(
        pal,
        "Life Expectancy at Birth, 1960–2023",
        "Years. Source: CDC/NCHS National Vital Statistics Reports.",
    )
    layout["yaxis_title"] = "Years"
    layout["legend"] = dict(
        orientation="h", yanchor="bottom", y=0.02,
        xanchor="right", x=1,
        bgcolor="rgba(0,0,0,0)",
        font=dict(size=9, color=pal["text"]),
    )
    fig.update_layout(**layout)
    save(fig, "life_expectancy", pal_name)


# ── 3. NCVS violent victimization ─────────────────────────────────────────────

def fig_violent_crime(pal, pal_name):
    df = pd.read_csv(PROC / "ncvs_violent_victimization_1993_2023.csv")

    fig = go.Figure()

    # CI band
    fig.add_trace(go.Scatter(
        x=pd.concat([df["year"], df["year"][::-1]]),
        y=pd.concat([df["ci_upper"], df["ci_lower"][::-1]]),
        fill="toself",
        fillcolor=pal["ci_fill"],
        line=dict(color="rgba(0,0,0,0)"),
        name="95% CI",
        hoverinfo="skip",
    ))

    # Main line
    fig.add_trace(go.Scatter(
        x=df["year"], y=df["rate_per_1000"],
        mode="lines",
        name="Rate per 1,000",
        line=dict(color=pal["series1"], width=2.5),
        hovertemplate="%{x}: %{y:.1f}/1,000<extra></extra>",
    ))

    # 2006 methodology break annotation
    fig.add_vline(x=2006, line_dash="dash", line_color=pal["muted"], line_width=1)
    fig.add_annotation(
        x=2006.5, y=df["rate_per_1000"].max() * 0.9,
        text="2006<br>methodology<br>change",
        showarrow=False,
        font=dict(size=8, color=pal["text_muted"]),
        xanchor="left",
    )

    # Highlight endpoints
    r1996 = df.loc[df["year"] == 1996, "rate_per_1000"].values[0]
    r2023 = df.loc[df["year"] == 2023, "rate_per_1000"].values[0]
    pct = (r1996 - r2023) / r1996 * 100

    fig.add_annotation(
        x=1996, y=r1996,
        text=f"1996: {r1996:.0f}",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=20, ay=-25,
        arrowcolor=pal["series1"],
    )
    fig.add_annotation(
        x=2023, y=r2023,
        text=f"2023: {r2023:.0f}<br>(-{pct:.0f}%)",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=-30, ay=-25,
        arrowcolor=pal["series1"],
    )

    fig.update_layout(
        **base_layout(
            pal,
            "Violent Victimization Rate, 1993–2023",
            "Rate per 1,000 persons age 12+, with 95% confidence interval. Source: BJS NCVS.",
        ),
        yaxis_title="Rate per 1,000",
        xaxis_title=None,
        showlegend=False,
    )
    save(fig, "violent_crime_ncvs", pal_name)


# ── 4. Education attainment ────────────────────────────────────────────────────

def fig_education(pal, pal_name):
    df = pd.read_csv(PROC / "education_attainment_national_1947_2025.csv")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["pct_ba_plus"],
        mode="lines",
        line=dict(color=pal["series1"], width=2.5),
        hovertemplate="%{x}: %{y:.1f}%<extra></extra>",
    ))

    r1996 = df.loc[df["year"] == 1996, "pct_ba_plus"].values[0]
    r2024 = df.loc[df["year"] == 2024, "pct_ba_plus"].values[0]

    fig.add_vline(x=1996, line_dash="dot", line_color=pal["reference"], line_width=1)
    fig.add_annotation(
        x=1996, y=r1996,
        text=f"1996: {r1996:.1f}%",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=25, ay=20,
        arrowcolor=pal["reference"],
    )
    fig.add_annotation(
        x=2024, y=r2024,
        text=f"2024: {r2024:.1f}%",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=-30, ay=-25,
        arrowcolor=pal["series1"],
    )

    fig.update_layout(
        **base_layout(
            pal,
            "Bachelor's Degree Attainment, 1947–2025",
            "Share of adults 25+ with at least a bachelor's degree. Source: Census Bureau CPS.",
        ),
        yaxis_title="Percent",
        xaxis_title=None,
        showlegend=False,
    )
    save(fig, "education_attainment", pal_name)


# ── 5. Happiness and social trust ─────────────────────────────────────────────

def fig_happiness_trust(pal, pal_name):
    hap = pd.read_csv(PROC / "gss_happiness_national_1972_2024.csv")
    tru = pd.read_csv(PROC / "gss_social_trust_national_1972_2024.csv")

    fig = go.Figure()

    # Shade the post-2021 redesign region
    fig.add_vrect(
        x0=2020, x1=2024,
        fillcolor=pal["muted"], opacity=0.08,
        layer="below", line_width=0,
    )
    fig.add_annotation(
        x=2021, y=95,
        text="Post-redesign",
        showarrow=False,
        font=dict(size=8, color=pal["text_muted"]),
        xanchor="left",
    )

    fig.add_trace(go.Scatter(
        x=hap["year"], y=hap["pct_happy"],
        mode="lines+markers",
        name="% Happy (GSS)",
        line=dict(color=pal["series1"], width=2.5),
        marker=dict(size=4),
        hovertemplate="%{x}: %{y:.1f}%<extra></extra>",
    ))

    fig.add_trace(go.Scatter(
        x=tru["year"], y=tru["pct_can_trust"],
        mode="lines+markers",
        name="% Trust others (GSS)",
        line=dict(color=pal["series3"], width=2, dash="dot"),
        marker=dict(size=4),
        hovertemplate="%{x}: %{y:.1f}%<extra></extra>",
    ))

    layout = base_layout(
        pal,
        "Happiness and Social Trust, 1972–2024",
        "GSS % 'very or pretty happy'; % who say most people can be trusted. Shaded = post-redesign.",
    )
    layout["yaxis"] = dict(
        range=[0, 100],
        ticksuffix="%",
        gridcolor=pal["grid"],
        linecolor=pal["grid"],
        tickfont=dict(color=pal["text_muted"]),
        title="Percent",
    )
    layout["legend"] = dict(
        orientation="h", yanchor="bottom", y=0.02,
        xanchor="left", x=0.01,
        bgcolor="rgba(0,0,0,0)",
        font=dict(size=9, color=pal["text"]),
    )
    fig.update_layout(**layout)
    save(fig, "happiness_trust", pal_name)


# ── 6. Poverty rate ────────────────────────────────────────────────────────────

def fig_poverty(pal, pal_name):
    df = pd.read_csv(PROC / "poverty_rate_national_1959_2025.csv")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["poverty_pct"],
        mode="lines", fill="tozeroy",
        fillcolor=pal["ci_fill"],
        line=dict(color=pal["series1"], width=2),
        hovertemplate="%{x}: %{y:.1f}%<extra></extra>",
    ))

    r1996 = df.loc[df["year"] == 1996, "poverty_pct"].values[0]
    r2023 = df.loc[df["year"] == 2023, "poverty_pct"].values[0]

    fig.add_vline(x=1996, line_dash="dot", line_color=pal["reference"], line_width=1)
    fig.add_annotation(
        x=1996, y=r1996,
        text=f"1996: {r1996:.1f}%",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=25, ay=-20,
        arrowcolor=pal["reference"],
    )
    fig.add_annotation(
        x=2023, y=r2023,
        text=f"2023: {r2023:.1f}%",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=-30, ay=-25,
        arrowcolor=pal["series1"],
    )

    fig.update_layout(
        **base_layout(
            pal,
            "Official Poverty Rate, 1959–2025",
            "Share of all persons below the poverty threshold. Source: Census Bureau CPS ASEC.",
        ),
        yaxis_title="Percent",
        xaxis_title=None,
        showlegend=False,
    )
    save(fig, "poverty_rate", pal_name)


# ── 7. Family net worth (SCF) ─────────────────────────────────────────────────

def fig_net_worth(pal, pal_name):
    df = pd.read_csv(PROC / "scf_family_net_worth_1989_2025.csv")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["median_net_worth_thou_2025"],
        mode="lines+markers",
        name="Median",
        line=dict(color=pal["series1"], width=2.5),
        marker=dict(size=5),
        hovertemplate="%{x}: $%{y:.0f}K<extra></extra>",
    ))

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["mean_net_worth_thou_2025"],
        mode="lines+markers",
        name="Mean",
        line=dict(color=pal["series3"], width=2, dash="dot"),
        marker=dict(size=5),
        hovertemplate="%{x}: $%{y:.0f}K<extra></extra>",
    ))

    # Annotate the growing gap
    med_2025 = df.loc[df["year"] == 2025, "median_net_worth_thou_2025"].values[0]
    mea_2025 = df.loc[df["year"] == 2025, "mean_net_worth_thou_2025"].values[0]
    fig.add_annotation(
        x=2025, y=med_2025,
        text=f"Median: ${med_2025:.0f}K",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=9, color=pal["series1"]),
        ax=-60, ay=20,
        arrowcolor=pal["series1"],
    )
    fig.add_annotation(
        x=2025, y=mea_2025,
        text=f"Mean: ${mea_2025:.0f}K",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=9, color=pal["series3"]),
        ax=-60, ay=-20,
        arrowcolor=pal["series3"],
    )

    layout = base_layout(
        pal,
        "Family Net Worth, 1989–2025",
        "Median and mean, real 2025 dollars. Source: Federal Reserve Survey of Consumer Finances.",
    )
    layout["yaxis_title"] = "Thousands (2025$)"
    layout["legend"] = dict(
        orientation="h", yanchor="bottom", y=0.02,
        xanchor="left", x=0.01,
        bgcolor="rgba(0,0,0,0)",
        font=dict(size=9, color=pal["text"]),
    )
    fig.update_layout(**layout)
    save(fig, "net_worth_scf", pal_name)


# ── 8. Income inequality ──────────────────────────────────────────────────────

def fig_inequality(pal, pal_name):
    df = pd.read_csv(PROC / "income_inequality_quintiles_1967_2023.csv")

    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=["Top Quintile Income Share", "90/10 Income Ratio"],
        horizontal_spacing=0.12,
    )

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["q5_pct"],
        mode="lines", line=dict(color=pal["series1"], width=2),
        hovertemplate="%{x}: %{y:.1f}%<extra></extra>",
        showlegend=False,
    ), row=1, col=1)

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["ratio_90_10"],
        mode="lines", line=dict(color=pal["series3"], width=2),
        hovertemplate="%{x}: %{y:.2f}<extra></extra>",
        showlegend=False,
    ), row=1, col=2)

    # 1996 reference lines
    for col in [1, 2]:
        fig.add_vline(
            x=1996, line_dash="dot", line_color=pal["reference"], line_width=1,
            row=1, col=col,
        )

    fig.update_annotations(
        font=dict(size=11, color=pal["text"]),
    )

    layout = base_layout(
        pal,
        "Income Inequality, 1967–2023",
        "Equivalence-adjusted income shares (P60-282 Table A-5). Dashed = 1996.",
    )
    layout["height"] = EXPORT_H

    for axis_key in ["xaxis", "yaxis", "xaxis2", "yaxis2"]:
        layout[axis_key] = dict(
            gridcolor=pal["grid"],
            linecolor=pal["grid"],
            tickfont=dict(color=pal["text_muted"]),
        )
    layout["yaxis"]["ticksuffix"] = "%"

    fig.update_layout(**layout)
    save(fig, "income_inequality", pal_name)


# ── 9. Safety panel (homicide + traffic) ──────────────────────────────────────

def fig_safety(pal, pal_name):
    hom = pd.read_csv(PROC / "homicide_rate_national_1996_2019.csv")
    tf = pd.read_csv(PROC / "traffic_fatalities_national_1975_2023.csv")

    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=["Homicide Rate (UCR)", "Traffic Fatalities per 100M VMT"],
        horizontal_spacing=0.12,
    )

    fig.add_trace(go.Scatter(
        x=hom["year"], y=hom["homicide_rate_per_100k"],
        mode="lines+markers",
        line=dict(color=pal["series1"], width=2),
        marker=dict(size=4),
        hovertemplate="%{x}: %{y:.1f}/100k<extra></extra>",
        showlegend=False,
    ), row=1, col=1)

    fig.add_trace(go.Scatter(
        x=tf["year"], y=tf["rate_per_100M_vmt"],
        mode="lines+markers",
        line=dict(color=pal["series3"], width=2),
        marker=dict(size=4),
        hovertemplate="%{x}: %{y:.2f}<extra></extra>",
        showlegend=False,
    ), row=1, col=2)

    fig.update_annotations(font=dict(size=11, color=pal["text"]))

    layout = base_layout(
        pal,
        "Safety Improvements: Homicide and Traffic Deaths",
        "Homicide: UCR murder rate/100k (ends 2019 due to UCR–NIBRS transition). Traffic: NHTSA published values.",
    )
    for axis_key in ["xaxis", "yaxis", "xaxis2", "yaxis2"]:
        layout[axis_key] = dict(
            gridcolor=pal["grid"],
            linecolor=pal["grid"],
            tickfont=dict(color=pal["text_muted"]),
        )
    layout["yaxis"]["title_text"] = "Per 100k population"
    layout["yaxis2"]["title_text"] = "Per 100M VMT"

    fig.update_layout(**layout)
    save(fig, "safety_panel", pal_name)


# ── 10. Infant mortality ──────────────────────────────────────────────────────

def fig_infant_mortality(pal, pal_name):
    df = pd.read_csv(PROC / "infant_mortality_national_1950_2022.csv")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["infant_mortality_per_1000"],
        mode="lines", fill="tozeroy",
        fillcolor=pal["ci_fill"],
        line=dict(color=pal["series2"], width=2.5),
        hovertemplate="%{x}: %{y:.1f}/1,000<extra></extra>",
    ))

    r1996 = df.loc[df["year"] == 1996, "infant_mortality_per_1000"].values[0]
    r2022 = df.loc[df["year"] == 2022, "infant_mortality_per_1000"].values[0]
    pct = (r1996 - r2022) / r1996 * 100

    fig.add_vline(x=1996, line_dash="dot", line_color=pal["reference"], line_width=1)
    fig.add_annotation(
        x=1996, y=r1996,
        text=f"1996: {r1996:.1f}",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=25, ay=-20,
        arrowcolor=pal["reference"],
    )
    fig.add_annotation(
        x=2022, y=r2022,
        text=f"2022: {r2022:.1f} (-{pct:.0f}%)",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=-40, ay=-20,
        arrowcolor=pal["series2"],
    )

    fig.update_layout(
        **base_layout(
            pal,
            "Infant Mortality Rate, 1950–2022",
            "Deaths per 1,000 live births. Source: NCHS Health, United States; NCHS data briefs 2020-2022.",
        ),
        yaxis_title="Per 1,000 live births",
        xaxis_title=None,
        showlegend=False,
    )
    save(fig, "infant_mortality", pal_name)


# ── 11. State income map ──────────────────────────────────────────────────────

def fig_state_income(pal, pal_name):
    df = pd.read_csv(PROC / "acs_state_income_2005_2024.csv")
    df23 = df[(df["year"] == 2023) & (df["geography_type"] == "state")].copy()

    # Map state names to abbreviations using reference file
    ref = pd.read_csv(ROOT / "data" / "reference" / "state_fips_reference.csv")
    df23 = df23.merge(ref[["state_name", "state_abbr"]], left_on="NAME", right_on="state_name", how="left")

    colorscale = [
        [0.0, pal["series3"]],
        [0.5, pal["muted"]],
        [1.0, pal["series1"]],
    ] if pal_name == "light" else [
        [0.0, pal["series2"]],
        [0.5, pal["muted"]],
        [1.0, pal["series1"]],
    ]

    fig = go.Figure(go.Choropleth(
        locations=df23["state_abbr"],
        z=df23["median_hh_income"] / 1000,
        locationmode="USA-states",
        colorscale=colorscale,
        colorbar=dict(
            title=dict(text="$K", font=dict(color=pal["text"])),
            tickfont=dict(color=pal["text"]),
            len=0.7,
        ),
        hovertemplate="%{location}: $%{z:.1f}K<extra></extra>",
        marker_line_color=pal["bg"],
        marker_line_width=0.5,
    ))

    layout = base_layout(
        pal,
        "Median Household Income by State, 2023",
        "Thousands of dollars. Source: Census Bureau ACS 1-year estimates (B19013).",
        height=500,
        margin=dict(l=0, r=0, t=80, b=20),
    )
    layout["geo"] = dict(
        scope="usa",
        bgcolor=pal["bg"],
        landcolor=pal["plot_bg"],
        lakecolor=pal["bg"],
        subunitcolor=pal["bg"],
        showlakes=True,
    )
    fig.update_layout(**layout)
    save(fig, "state_income_map", pal_name)


# ── 12. State life expectancy map ─────────────────────────────────────────────

def fig_state_life_exp(pal, pal_name):
    df = pd.read_csv(PROC / "state_life_expectancy_2022.csv")
    ref = pd.read_csv(ROOT / "data" / "reference" / "state_fips_reference.csv")
    df = df.merge(ref[["state_abbr"]], left_on="state_abbr", right_on="state_abbr", how="left")

    colorscale = [
        [0.0, pal["series3"]],
        [0.5, pal["muted"]],
        [1.0, pal["series1"]],
    ] if pal_name == "light" else [
        [0.0, pal["series2"]],
        [0.5, pal["muted"]],
        [1.0, pal["series1"]],
    ]

    fig = go.Figure(go.Choropleth(
        locations=df["state_abbr"],
        z=df["life_expectancy"],
        locationmode="USA-states",
        colorscale=colorscale,
        colorbar=dict(
            title=dict(text="Years", font=dict(color=pal["text"])),
            tickfont=dict(color=pal["text"]),
            len=0.7,
        ),
        hovertemplate="%{location}: %{z:.1f} years<extra></extra>",
        marker_line_color=pal["bg"],
        marker_line_width=0.5,
    ))

    layout = base_layout(
        pal,
        "Life Expectancy at Birth by State, 2022",
        "Years at birth, both sexes. Source: NCHS NVSR 74-12.",
        height=500,
        margin=dict(l=0, r=0, t=80, b=20),
    )
    layout["geo"] = dict(
        scope="usa",
        bgcolor=pal["bg"],
        landcolor=pal["plot_bg"],
        lakecolor=pal["bg"],
        subunitcolor=pal["bg"],
        showlakes=True,
    )
    fig.update_layout(**layout)
    save(fig, "state_life_exp_map", pal_name)


# ── 13. Income vs housing affordability scatter ───────────────────────────────

def fig_income_housing_scatter(pal, pal_name):
    inc = pd.read_csv(PROC / "acs_state_income_2005_2024.csv")
    rent = pd.read_csv(PROC / "acs_state_renter_burden_2005_2024.csv")

    inc23 = inc[(inc["year"] == 2023) & (inc["geography_type"] == "state")][["NAME", "median_hh_income"]]
    rent23 = rent[(rent["year"] == 2023) & (rent["geography_type"] == "state")][["NAME", "pct_cost_burdened"]]
    df = inc23.merge(rent23, on="NAME")

    ref = pd.read_csv(ROOT / "data" / "reference" / "state_fips_reference.csv")
    df = df.merge(ref[["state_name", "state_abbr"]], left_on="NAME", right_on="state_name", how="left")

    # US average reference point
    us_inc = inc[(inc["year"] == 2023) & (inc["geography_type"] == "national")]["median_hh_income"]
    us_rent = rent[(rent["year"] == 2023) & (rent["geography_type"] == "national")]["pct_cost_burdened"]

    fig = go.Figure()

    # State points
    fig.add_trace(go.Scatter(
        x=df["median_hh_income"] / 1000,
        y=df["pct_cost_burdened"],
        mode="markers+text",
        text=df["state_abbr"],
        textposition="top center",
        textfont=dict(size=7, color=pal["text_muted"]),
        marker=dict(
            color=pal["series1"],
            size=6,
            opacity=0.8,
        ),
        hovertemplate="%{text}: income $%{x:.0f}K, burdened %{y:.1f}%<extra></extra>",
        showlegend=False,
    ))

    # US average reference lines
    if len(us_inc) > 0:
        fig.add_hline(
            y=float(us_rent.values[0]),
            line_dash="dot", line_color=pal["reference"], line_width=1,
        )
        fig.add_vline(
            x=float(us_inc.values[0]) / 1000,
            line_dash="dot", line_color=pal["reference"], line_width=1,
        )

    fig.update_layout(
        **base_layout(
            pal,
            "Income and Renter Burden by State, 2023",
            "Median household income vs. share of renters spending 30%+ of income on housing. Source: ACS 1-year.",
        ),
        xaxis_title="Median household income ($K)",
        yaxis_title="% renters cost-burdened (30%+ on housing)",
    )
    save(fig, "income_housing_scatter", pal_name)


# ── 14. Renter burden map ─────────────────────────────────────────────────────

def fig_renter_burden_map(pal, pal_name):
    df = pd.read_csv(PROC / "acs_state_renter_burden_2005_2024.csv")
    df23 = df[(df["year"] == 2023) & (df["geography_type"] == "state")].copy()

    ref = pd.read_csv(ROOT / "data" / "reference" / "state_fips_reference.csv")
    df23 = df23.merge(ref[["state_name", "state_abbr"]], left_on="NAME", right_on="state_name", how="left")

    colorscale = [
        [0.0, pal["series2"] if pal_name == "dark" else pal["series1"]],
        [0.5, pal["muted"]],
        [1.0, pal["series3"] if pal_name == "light" else pal["series2"]],
    ]

    fig = go.Figure(go.Choropleth(
        locations=df23["state_abbr"],
        z=df23["pct_cost_burdened"],
        locationmode="USA-states",
        colorscale=colorscale,
        colorbar=dict(
            title=dict(text="%", font=dict(color=pal["text"])),
            tickfont=dict(color=pal["text"]),
            len=0.7,
            ticksuffix="%",
        ),
        hovertemplate="%{location}: %{z:.1f}%<extra></extra>",
        marker_line_color=pal["bg"],
        marker_line_width=0.5,
    ))

    layout = base_layout(
        pal,
        "Renters Spending 30%+ of Income on Housing, 2023",
        "Percent of renter households. Source: Census Bureau ACS 1-year estimates (B25070).",
        height=500,
        margin=dict(l=0, r=0, t=80, b=20),
    )
    layout["geo"] = dict(
        scope="usa",
        bgcolor=pal["bg"],
        landcolor=pal["plot_bg"],
        lakecolor=pal["bg"],
        subunitcolor=pal["bg"],
        showlakes=True,
    )
    fig.update_layout(**layout)
    save(fig, "renter_burden_map", pal_name)


# ── 15. SAIPE state poverty comparison ───────────────────────────────────────

def fig_saipe_poverty(pal, pal_name):
    df = pd.read_csv(PROC / "saipe_state_comparison_1996_2023.csv")
    # Exclude DC (outlier) and US row; focus on 50 states
    df = df[(df["state_fips"] > 0) & (df["state_abbr"] != "DC")].copy()
    df = df.sort_values("poverty_pct_change")

    colors = [pal["series3"] if v > 0 else pal["series1"] for v in df["poverty_pct_change"]]

    fig = go.Figure(go.Bar(
        x=df["state_abbr"],
        y=df["poverty_pct_change"],
        marker_color=colors,
        hovertemplate="%{x}: %{y:+.1f} pp<extra></extra>",
    ))

    fig.add_hline(y=0, line_color=pal["reference"], line_width=1)

    layout = base_layout(
        pal,
        "Change in State Poverty Rate, 1996 to 2023",
        "Percentage points. SAIPE model-based estimates. Coral = increase; navy = decrease.",
        height=EXPORT_H,
        margin=dict(l=60, r=20, t=80, b=90),
    )
    layout["xaxis"] = dict(
        tickangle=90,
        tickfont=dict(size=8, color=pal["text_muted"]),
        gridcolor=pal["grid"],
    )
    layout["yaxis"] = dict(
        title="Percentage points",
        gridcolor=pal["grid"],
        tickfont=dict(color=pal["text_muted"]),
        ticksuffix=" pp",
    )
    layout["showlegend"] = False
    fig.update_layout(**layout)
    save(fig, "saipe_poverty_change", pal_name)


# ── 16. Summary scorecard ─────────────────────────────────────────────────────

def fig_scorecard(pal, pal_name):
    """Horizontal bar chart of key indicator changes."""
    indicators = [
        ("Violent victimization (NCVS)", -65, "improvement"),
        ("Homicide rate (UCR)", -32, "improvement"),
        ("Traffic fatalities / VMT", -19, "improvement"),
        ("Infant mortality", -23, "improvement"),
        ("Life expectancy (yrs gained)", +2.3, "improvement"),  # 76.1→78.4
        ("Bachelor's degree rate (pp)", +15.0, "improvement"),
        ("Poverty rate (pp)", -2.6, "improvement"),
        ("Family net worth (median %)", +77, "improvement"),
        ("Social trust (pp)", -9, "deterioration"),
        ("Income inequality (top Q pp)", +2.5, "deterioration"),
        ("Happiness (pp, pre-2021)", -2.4, "deterioration"),
    ]
    # Sort: improvements first (negative % = good for crime, etc.)
    items = sorted(indicators, key=lambda x: (x[2], abs(x[1])), reverse=False)

    names = [i[0] for i in items]
    vals = [i[1] for i in items]
    colors = [pal["increase"] if i[2] == "improvement" else pal["decrease"] for i in items]

    fig = go.Figure(go.Bar(
        x=vals, y=names,
        orientation="h",
        marker_color=colors,
        hovertemplate="%{y}: %{x:+.1f}<extra></extra>",
    ))

    fig.add_vline(x=0, line_color=pal["reference"], line_width=1)

    layout = base_layout(
        pal,
        "Selected Indicators: Change Since 1996",
        "Percentage change or percentage-point change. Teal = improvement; coral = deterioration.",
        height=520,
        margin=dict(l=250, r=40, t=80, b=60),
    )
    layout["xaxis"] = dict(
        title="% change or pp change",
        gridcolor=pal["grid"],
        tickfont=dict(color=pal["text_muted"]),
    )
    layout["yaxis"] = dict(
        gridcolor="rgba(0,0,0,0)",
        tickfont=dict(color=pal["text"], size=10),
    )
    layout["showlegend"] = False
    fig.update_layout(**layout)
    save_tall(fig, "scorecard", pal_name, height=520)


# ── 17. Deaths of despair: drug overdoses and suicide ─────────────────────────

def fig_deaths_of_despair(pal, pal_name):
    """
    Dual-line chart showing drug overdose and suicide age-adjusted mortality rates
    per 100,000 population, 1999-2025.

    Drug overdose deaths rose more than 5x from 1999 to 2022, then began
    declining as fentanyl test strips, naloxone, and reduced fentanyl supply
    took effect. Suicide rates have risen modestly. Together, these represent
    a major counterpoint to the broader safety improvements.
    """
    drug = pd.read_csv(PROC / "drug_overdose_national_1999_2025.csv")
    sui = pd.read_csv(PROC / "suicide_national_1999_2025.csv")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=drug["year"], y=drug["age_adjusted_rate"],
        mode="lines",
        name="Drug overdose",
        line=dict(color=pal["series3"], width=2.5),
        hovertemplate="%{x}: %{y:.1f}/100k<extra></extra>",
    ))

    fig.add_trace(go.Scatter(
        x=sui["year"], y=sui["age_adjusted_rate"],
        mode="lines",
        name="Suicide",
        line=dict(color=pal["series2"], width=2, dash="dot"),
        hovertemplate="%{x}: %{y:.1f}/100k<extra></extra>",
    ))

    # Annotate peak drug overdose
    peak_year = drug.loc[drug["age_adjusted_rate"].idxmax(), "year"]
    peak_rate = drug["age_adjusted_rate"].max()
    fig.add_annotation(
        x=peak_year, y=peak_rate,
        text=f"Peak: {peak_rate:.0f}/100k<br>({peak_year})",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=9, color=pal["series3"]),
        ax=30, ay=-25,
        arrowcolor=pal["series3"],
    )

    # Annotate 1999 baseline for drug
    r1999 = drug.loc[drug["year"] == 1999, "age_adjusted_rate"].values[0]
    fig.add_annotation(
        x=1999, y=r1999,
        text=f"1999: {r1999:.0f}",
        showarrow=False,
        font=dict(size=9, color=pal["series3"]),
        xanchor="left",
        yanchor="bottom",
    )

    layout = base_layout(
        pal,
        "Deaths of Despair: Drug Overdose and Suicide, 1999\u20132025",
        "Age-adjusted rate per 100,000. Source: CDC WONDER Multiple Cause of Death.",
    )
    layout["yaxis_title"] = "Per 100,000 (age-adjusted)"
    layout["legend"] = dict(
        orientation="h", yanchor="bottom", y=0.02,
        xanchor="left", x=0.01,
        bgcolor="rgba(0,0,0,0)",
        font=dict(size=9, color=pal["text"]),
    )
    fig.update_layout(**layout)
    save(fig, "deaths_of_despair", pal_name)


# ── 18. State life expectancy change map (1996→2022) ─────────────────────────

def fig_state_le_change_map(pal, pal_name):
    """
    Choropleth showing the change in life expectancy at birth from 1996 to 2022
    by state. While the national average improved 2.3 years, 13 states saw
    life expectancy decline.

    Source: US Mortality Database (USMDB), both sexes combined.
    """
    df = pd.read_csv(PROC / "state_life_expectancy_historical_1991_2022.csv")

    pivot = df[df["year"].isin([1996, 2022])].pivot(
        index="state_abbr", columns="year", values="life_expectancy_both"
    ).reset_index()
    pivot.columns = ["state_abbr", "le_1996", "le_2022"]
    pivot["change"] = pivot["le_2022"] - pivot["le_1996"]
    pivot = pivot.dropna(subset=["change"])

    # Diverging color scale with 0 as the true neutral point.
    # Bug note: zmid=0 with no explicit zmin/zmax forces a symmetric range
    # around 0, which — given DC's +8.4 outlier — stretches to ±8.4.
    # This places every state with a change between ±2.5 years into the
    # neutral grey zone, leaving only NY, NJ, MD, CA with visible color.
    # Fix: set zmin/zmax explicitly and position the neutral point manually.
    #
    # Data range: −2.4 (WV) to +8.4 (DC).
    # We set zmin=−3, zmax=9; neutral at 3/(3+9)=0.25 of the scale.
    # This gives every state a distinguishable color relative to zero change.
    ZMIN, ZMAX = -3.0, 9.0
    # Neutral at 0: fraction = (0 − zmin) / (zmax − zmin) = 3/12 = 0.25
    ZNEUTRAL = (0.0 - ZMIN) / (ZMAX - ZMIN)

    if pal_name == "light":
        colorscale = [
            [0.0,      pal["series3"]],   # largest decline → coral
            [ZNEUTRAL, pal["muted"]],     # zero change → neutral grey
            [1.0,      pal["series1"]],   # largest gain → navy
        ]
    else:
        colorscale = [
            [0.0,      pal["series2"]],   # largest decline → warm coral
            [ZNEUTRAL, pal["muted"]],
            [1.0,      pal["series1"]],   # largest gain → teal
        ]

    fig = go.Figure(go.Choropleth(
        locations=pivot["state_abbr"],
        z=pivot["change"],
        locationmode="USA-states",
        colorscale=colorscale,
        zmin=ZMIN,
        zmax=ZMAX,
        colorbar=dict(
            title=dict(text="Years", font=dict(color=pal["text"])),
            tickfont=dict(color=pal["text"]),
            len=0.7,
            tickformat="+.1f",
            tickvals=[-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8],
        ),
        hovertemplate="%{location}: %{z:+.1f} yrs<extra></extra>",
        marker_line_color=pal["bg"],
        marker_line_width=0.5,
    ))

    layout = base_layout(
        pal,
        "Change in Life Expectancy at Birth, 1996 to 2022",
        "Years gained or lost. Source: US Mortality Database (USMDB).",
        height=500,
        margin=dict(l=0, r=0, t=80, b=20),
    )
    layout["geo"] = dict(
        scope="usa",
        bgcolor=pal["bg"],
        landcolor=pal["plot_bg"],
        lakecolor=pal["bg"],
        subunitcolor=pal["bg"],
        showlakes=True,
    )
    fig.update_layout(**layout)
    save(fig, "state_le_change_map", pal_name)


# ── 19. Food security ──────────────────────────────────────────────────────────

def fig_food_security(pal, pal_name):
    """
    National food insecurity rate (% of households) 1998-2024.
    Shows that food insecurity worsened during the Great Recession,
    improved 2015-2021, and has risen again since 2022.

    Source: IPUMS CPS Food Security Supplement, 1998-2025.
    Note: 1996-97 data use an earlier measure (FSSTATUS95) with different
    methodology; this series begins at 1998 for consistency.
    """
    df = pd.read_csv(PROC / "food_security_national_1998_2024.csv")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["pct_food_insecure"],
        mode="lines", fill="tozeroy",
        fillcolor=pal["ci_fill"],
        line=dict(color=pal["series1"], width=2.5),
        name="% Food insecure",
        hovertemplate="%{x}: %{y:.1f}%<extra></extra>",
    ))

    # Annotate Great Recession peak
    peak_yr = int(df.loc[df["pct_food_insecure"].idxmax(), "year"])
    peak_val = df["pct_food_insecure"].max()
    fig.add_annotation(
        x=peak_yr, y=peak_val,
        text=f"Recession peak<br>{peak_val:.1f}% ({peak_yr})",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=9, color=pal["text_muted"]),
        ax=35, ay=-25,
        arrowcolor=pal["reference"],
    )

    # Annotate most recent year
    r_recent = df["pct_food_insecure"].iloc[-1]
    yr_recent = int(df["year"].iloc[-1])
    fig.add_annotation(
        x=yr_recent, y=r_recent,
        text=f"{yr_recent}: {r_recent:.1f}%",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=-40, ay=-20,
        arrowcolor=pal["series1"],
    )

    fig.update_layout(
        **base_layout(
            pal,
            "Food Insecurity Rate, 1998\u20132024",
            "Share of households with low or very low food security. Source: IPUMS CPS Food Security Supplement.",
        ),
        yaxis_title="Percent of households",
        xaxis_title=None,
        showlegend=False,
    )
    save(fig, "food_security", pal_name)


# ── 20. Healthcare spending as % of GDP ───────────────────────────────────────

def fig_healthcare_spending(pal, pal_name):
    """
    National health expenditure as a percentage of GDP, 1960-2025.
    Shows the dramatic rise in healthcare's share of the economy.
    Source: CMS National Health Expenditure Accounts (NHE25).
    """
    df = pd.read_csv(PROC / "national_healthcare_expenditure_1960_2025.csv")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["nhe_pct_gdp"],
        mode="lines", fill="tozeroy",
        fillcolor=pal["ci_fill"],
        line=dict(color=pal["series1"], width=2.5),
        hovertemplate="%{x}: %{y:.1f}%<extra></extra>",
        name="NHE % of GDP",
    ))

    # 1996 reference
    v1996 = df.loc[df["year"] == 1996, "nhe_pct_gdp"].values[0]
    v2023 = df.loc[df["year"] == 2023, "nhe_pct_gdp"].values[0]
    fig.add_vline(x=1996, line_dash="dot", line_color=pal["reference"], line_width=1)
    fig.add_annotation(
        x=1996, y=v1996,
        text=f"1996: {v1996:.1f}%",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=30, ay=-25,
        arrowcolor=pal["reference"],
    )
    fig.add_annotation(
        x=2023, y=v2023,
        text=f"2023: {v2023:.1f}%",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=10, color=pal["text"]),
        ax=-40, ay=-25,
        arrowcolor=pal["series1"],
    )

    fig.update_layout(
        **base_layout(
            pal,
            "Healthcare Spending as a Share of the Economy, 1960\u20132025",
            "National Health Expenditures as % of GDP. Source: CMS National Health Expenditure Accounts.",
        ),
        yaxis_title="Percent of GDP",
        xaxis_title=None,
        showlegend=False,
    )
    save(fig, "healthcare_spending", pal_name)


# ── 21. OECD working hours: international comparison ─────────────────────────

def fig_working_hours_oecd(pal, pal_name):
    """
    Average annual hours actually worked per worker, selected countries, 2023.
    Source: OECD Average Annual Hours Worked dataset.
    Shows US working substantially more than most European peers.
    """
    df = pd.read_csv(PROC / "working_hours_oecd_2023.csv")
    df = df.dropna(subset=["annual_hours_2023"]).sort_values("annual_hours_2023")

    colors = [pal["series3"] if c == "United States" else pal["series1"] for c in df["country"]]

    fig = go.Figure(go.Bar(
        x=df["annual_hours_2023"],
        y=df["country"],
        orientation="h",
        marker_color=colors,
        hovertemplate="%{y}: %{x:,.0f} hrs/year<extra></extra>",
    ))

    # Reference line at US value
    us_val = df.loc[df["country"] == "United States", "annual_hours_2023"].values[0]
    fig.add_vline(
        x=us_val, line_dash="dot",
        line_color=pal["series3"] if pal_name == "light" else pal["series2"],
        line_width=1.5,
    )

    layout = base_layout(
        pal,
        "Annual Hours Worked per Worker, 2023",
        "Average actual hours worked per employed person. Source: OECD Average Annual Hours Worked.",
        height=380,
        margin=dict(l=120, r=60, t=90, b=60),
    )
    layout["xaxis"] = dict(
        title="Hours per year",
        gridcolor=pal["grid"],
        tickfont=dict(color=pal["text_muted"]),
        range=[1200, 2000],
    )
    layout["yaxis"] = dict(
        gridcolor="rgba(0,0,0,0)",
        tickfont=dict(color=pal["text"], size=10),
    )
    layout["showlegend"] = False
    fig.update_layout(**layout)
    save_tall(fig, "working_hours_oecd", pal_name, height=380)


# ── 22. MEPS healthcare costs: out-of-pocket and uninsured ──────────────────

def fig_meps_healthcare(pal, pal_name):
    """
    Two-panel chart from MEPS FYC microdata (1996-2023):
      Left:  Mean OOP spending per person (real 2023 dollars)
      Right: Percent uninsured all year (INSCOV=3)

    Key findings:
      Real OOP grew +43% (1996: $701 -> 2023: $1,001 in 2023$)
      Uninsured rate (all-year) fell from 12.2% to 6.3% -- ACA effect visible

    Source: AHRQ MEPS Full-Year Consolidated files, weighted estimates.
    """
    df = pd.read_csv(PROC / "healthcare_cost_meps_1996_2023.csv")

    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=[
            "Out-of-Pocket Spending per Person",
            "Uninsured All Year (INSCOV = 3)",
        ],
        horizontal_spacing=0.14,
    )

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["mean_totslf_2023usd"],
        mode="lines+markers",
        line=dict(color=pal["series1"], width=2.5),
        marker=dict(size=4),
        hovertemplate="%{x}: $%{y:,.0f}<extra></extra>",
        showlegend=False,
    ), row=1, col=1)

    fig.add_trace(go.Scatter(
        x=df["year"], y=df["pct_uninsured"],
        mode="lines+markers",
        line=dict(color=pal["series3"], width=2.5),
        marker=dict(size=4),
        hovertemplate="%{x}: %{y:.1f}%<extra></extra>",
        showlegend=False,
    ), row=1, col=2)

    # Annotate 1996 and 2023 on OOP panel
    r96 = df.loc[df["year"] == 1996, "mean_totslf_2023usd"].values[0]
    r23 = df.loc[df["year"] == 2023, "mean_totslf_2023usd"].values[0]
    fig.add_annotation(
        x=1996, y=r96, text=f"1996: ${r96:,.0f}",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=9, color=pal["text_muted"]), ax=25, ay=-20,
        arrowcolor=pal["reference"], row=1, col=1,
    )
    fig.add_annotation(
        x=2023, y=r23, text=f"2023: ${r23:,.0f}",
        showarrow=True, arrowhead=2, arrowsize=0.8,
        font=dict(size=9, color=pal["text"]), ax=-40, ay=-20,
        arrowcolor=pal["series1"], row=1, col=1,
    )

    # ACA annotation on uninsured panel
    fig.add_vline(x=2014, line_dash="dot", line_color=pal["muted"], line_width=1, row=1, col=2)
    fig.add_annotation(
        x=2015, y=df["pct_uninsured"].max() * 0.9,
        text="ACA",
        showarrow=False, font=dict(size=8, color=pal["text_muted"]),
        xanchor="left", row=1, col=2,
    )

    fig.update_annotations(font=dict(color=pal["text"]))

    layout = base_layout(
        pal,
        "Personal Healthcare Costs, 1996\u20132023",
        "MEPS FYC microdata, population-weighted estimates. Left: real 2023 USD. Right: INSCOV=3 (uninsured all year).",
    )
    for axis_key in ["xaxis", "yaxis", "xaxis2", "yaxis2"]:
        layout[axis_key] = dict(
            gridcolor=pal["grid"],
            linecolor=pal["grid"],
            tickfont=dict(color=pal["text_muted"]),
        )
    layout["yaxis"]["title_text"] = "2023 dollars"
    layout["yaxis"]["tickprefix"] = "$"
    layout["yaxis2"]["title_text"] = "Percent"
    layout["yaxis2"]["ticksuffix"] = "%"

    fig.update_layout(**layout)
    save(fig, "meps_healthcare", pal_name)


FIGURES = [
    fig_income_trend,
    fig_life_expectancy,
    fig_violent_crime,
    fig_education,
    fig_happiness_trust,
    fig_poverty,
    fig_net_worth,
    fig_inequality,
    fig_safety,
    fig_infant_mortality,
    fig_state_income,
    fig_state_life_exp,
    fig_income_housing_scatter,
    fig_renter_burden_map,
    fig_saipe_poverty,
    fig_scorecard,
    fig_deaths_of_despair,
    fig_state_le_change_map,
    fig_food_security,
    fig_healthcare_spending,
    fig_working_hours_oecd,
    fig_meps_healthcare,
]


def main():
    print("Generating Archipelago figures...")
    print(f"  Output: {OUT_LIGHT.parent}")
    for func in FIGURES:
        print(f"\n{func.__name__}")
        for pal, pal_name in [(LIGHT, "light"), (DARK, "dark")]:
            try:
                func(pal, pal_name)
            except Exception as e:
                print(f"  ERROR ({pal_name}): {e}")
    print("\nDone.")


if __name__ == "__main__":
    main()
