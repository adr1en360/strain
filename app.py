import json
import os

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

ROOT = os.path.dirname(os.path.abspath(__file__))
NAVY = "#12294B"
TEAL = "#269BA4"
GREY = "#C1CACF"
CORAL = "#FB735D"
FOOTER = "Based on the provided 10Alytics Health case study dataset. Simulated data, not real-world evidence."
SYNTH = "Simulated data — not real-world evidence"

st.set_page_config(page_title="STRΔIN", layout="wide")
st.markdown(
    """
    <style>
    #MainMenu, footer {visibility: hidden;}
    header[data-testid="stHeader"] {background: transparent; box-shadow: none;}
    .block-container {padding: 2.4rem 3.2rem 3rem 3.2rem; max-width: 1560px;}
    section[data-testid="stSidebar"] {background-color: #0A1E38; border-right: 1px solid #2A4A73;}
    h1 {letter-spacing: 0; margin-bottom: 0.1rem;}
    h2 {letter-spacing: 0; margin-top: 2.6rem; margin-bottom: 0.9rem; font-size: 1.55rem;}
    h3 {letter-spacing: 0; margin-top: 2.2rem; margin-bottom: 0.8rem; font-size: 1.25rem;}
    div[data-testid="stMetric"] {background-color: #12294B; border: 1px solid #2A4A73;
        border-radius: 10px; padding: 20px 22px;}
    div[data-testid="stMetricLabel"] p {color: #C1CACF; font-size: 0.85rem;}
    div[data-testid="stMetricValue"] {font-size: 2rem; padding-top: 4px;}
    div[data-testid="stCaptionContainer"] p {color: #C1CACF; line-height: 1.55;}
    div[data-testid="stVerticalBlockBorderWrapper"] {border-color: #2A4A73; border-radius: 10px;}
    div[data-testid="stDataFrame"] {border: 1px solid #2A4A73; border-radius: 10px; overflow: hidden;}
    p {line-height: 1.6;}
    </style>
    """,
    unsafe_allow_html=True,
)


def gap(height=1.4):
    st.markdown(f"<div style='height:{height}rem'></div>", unsafe_allow_html=True)


@st.cache_data
def load():
    d = os.path.join(ROOT, "data")
    fact = pd.read_csv(os.path.join(d, "fact_health_performance.csv"), encoding="utf-8-sig")
    country = pd.read_csv(os.path.join(d, "country.csv"), encoding="utf-8-sig")
    dates = pd.read_csv(os.path.join(d, "date.csv"), encoding="utf-8-sig")
    system = pd.read_csv(os.path.join(d, "health_system.csv"), encoding="utf-8-sig")
    work = pd.read_csv(os.path.join(d, "workforce.csv"), encoding="utf-8-sig")
    regions = pd.read_csv(os.path.join(d, "region_scores_2024.csv"))
    countries = pd.read_csv(os.path.join(d, "country_scores_2024.csv"))
    forecast = pd.read_csv(os.path.join(d, "uk_waits_forecast.csv"))
    with open(os.path.join(ROOT, "analysis", "outputs", "results.json")) as f:
        results = json.load(f)
    df = fact.merge(dates, on="date_id").merge(country, on="country_id")
    return df, country, dates, system, work, regions, countries, forecast, results


df, country, dates, system, work, regions, countries, forecast, results = load()
regions = regions.merge(country[["country_name", "who_region", "income_group"]], on="country_name", how="left")

st.sidebar.markdown("## STRΔIN")
page = st.sidebar.radio("Page", ["Board", "Evidence", "Analyst"])
st.sidebar.markdown("---")
country_pick = st.sidebar.selectbox("Country", ["All countries"] + sorted(regions["country_name"].unique()))
who_pick = st.sidebar.multiselect("WHO region", sorted(regions["who_region"].unique()))
income_pick = st.sidebar.multiselect("Income group", sorted(regions["income_group"].unique()))

scoped = regions.copy()
if country_pick != "All countries":
    scoped = scoped[scoped["country_name"] == country_pick]
if who_pick:
    scoped = scoped[scoped["who_region"].isin(who_pick)]
if income_pick:
    scoped = scoped[scoped["income_group"].isin(income_pick)]

st.markdown("# STRΔIN")
st.caption("Healthcare Capacity & Supply Analytics")
st.markdown("<div style='width:72px;height:3px;background:#269BA4;border-radius:2px;margin:6px 0 10px 0'></div>",
            unsafe_allow_html=True)


def chart_base(fig, title, y_title=""):
    fig.update_layout(
        title=title, template="plotly_dark", paper_bgcolor=NAVY, plot_bgcolor=NAVY,
        font_color="#FFFFFF", yaxis_title=y_title, xaxis_title="", legend_orientation="h",
        margin=dict(l=10, r=10, t=50, b=28), height=360,
    )
    # every visual carries the synthetic-data footer the brief asks for
    fig.add_annotation(text=SYNTH, showarrow=False, xref="paper", yref="paper",
                       x=1, y=-0.20, xanchor="right", yanchor="top",
                       font=dict(size=9, color=GREY))
    return fig


def add_phase_bands(fig, qlabels):
    """Shade the four pandemic phases behind a quarterly chart."""
    spans = dates.groupby("pandemic_phase")["quarter_start_date"].agg(["min", "max"])
    phase_colors = {"Pre-Pandemic": "rgba(193,202,207,0.08)", "Acute Pandemic": "rgba(251,115,93,0.15)",
                    "Recovery": "rgba(251,115,93,0.07)", "Post-Pandemic": "rgba(38,155,164,0.08)"}
    for phase, row in spans.iterrows():
        lo = dates.loc[dates["quarter_start_date"] == row["min"], "year_quarter"].iloc[0]
        hi = dates.loc[dates["quarter_start_date"] == row["max"], "year_quarter"].iloc[0]
        fig.add_vrect(x0=qlabels.index(lo) - 0.5, x1=qlabels.index(hi) + 0.5,
                      fillcolor=phase_colors.get(phase, "rgba(255,255,255,0.05)"), line_width=0,
                      annotation_text=phase, annotation_position="top left")


def footer():
    st.markdown("---")
    st.caption(FOOTER)


if page == "Board":
    if scoped.empty:
        st.warning("No regions match the current filters. Widen the country, WHO region or income group selection.")
        st.stop()
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Recovery Score", f"{scoped['recovery_score'].mean():.0f} / 100")
    c2.metric("Outcome Score", f"{scoped['outcome_score'].mean():.0f} / 100")
    c3.metric("Efficiency Score", f"{scoped['efficiency_score'].mean():.0f} / 100")
    w24, w19 = scoped["waits_24"].mean(), scoped["waits_19"].mean()
    c4.metric("Elective waits, 2024", f"{w24:.1f} weeks", f"{w24 - w19:+.1f} vs 2019", delta_color="inverse")
    e24, e19 = scoped["ed_24"].mean(), scoped["ed_19"].mean()
    c5.metric("ED 4-hour performance, 2024", f"{e24:.1f}%", f"{e24 - e19:+.1f} pts vs 2019")

    gap()
    left, right = st.columns([5, 4])
    with left:
        annual = df.groupby(["country_name", "year"])["elective_wait_weeks"].mean().reset_index()
        eu_names = country.loc[country["is_eu_member"] == True, "country_name"]
        eu = df[df["country_name"].isin(eu_names)].groupby("year")["elective_wait_weeks"].mean()
        glob = df.groupby("year")["elective_wait_weeks"].mean()
        fig = go.Figure()
        if country_pick != "All countries":
            s = annual[annual["country_name"] == country_pick]
            fig.add_trace(go.Scatter(x=s["year"], y=s["elective_wait_weeks"], name=country_pick,
                                     line=dict(color=TEAL, width=3)))
        else:
            top = scoped.sort_values("waits_24", ascending=False).iloc[0]["country_name"]
            s = annual[annual["country_name"] == top]
            fig.add_trace(go.Scatter(x=s["year"], y=s["elective_wait_weeks"], name=f"{top} (worst waits)",
                                     line=dict(color=CORAL, width=3)))
        fig.add_trace(go.Scatter(x=eu.index, y=eu.values, name="EU mean", line=dict(color=GREY, width=2)))
        fig.add_trace(go.Scatter(x=glob.index, y=glob.values, name="Global mean",
                                 line=dict(color="#FFFFFF", width=2, dash="dot")))
        st.plotly_chart(chart_base(fig, "Elective waits, 2018 to 2024", "weeks"), width="stretch")

    with right:
        st.subheader("Red-flag regions")
        flags = scoped.sort_values("waits_24", ascending=False).head(10)
        st.dataframe(
            flags[["system_name", "waits_24", "recovery_score", "strain_type", "action"]],
            hide_index=True, width="stretch",
            column_config={
                "system_name": st.column_config.TextColumn("Region", width="medium"),
                "waits_24": st.column_config.NumberColumn("Waits (wks)", format="%.1f", width="small"),
                "recovery_score": st.column_config.NumberColumn("Recovery", format="%.0f", width="small"),
                "strain_type": st.column_config.TextColumn("Strain type", width="medium"),
                "action": st.column_config.TextColumn("First action", width="large"),
            },
        )
        st.caption("One label to know: Brazil Region 02 is typed Strained and starved by its overall profile, "
                   "but it spends just above the $1,000 basic-capacity line, so the backlog rule reaches it first. "
                   "The method notes on the Analyst page explain the rule order.")

    gap(0.6)
    st.subheader("What the board should do first")
    imp = results["impact"]
    a1, a2, a3 = st.columns(3, gap="medium")
    a1 = a1.container(border=True)
    a2 = a2.container(border=True)
    a3 = a3.container(border=True)
    a1.markdown(f"**Elective backlog.** The worst quarter of the 212 regions waits {imp['worst_quartile_mean_waits_2024']} weeks "
                f"against a median of {imp['median_waits_2024']}, a gap of {imp['waits_gap_worstq_to_median']} weeks. "
                f"Closing half of it saves {imp['waits_gap_worstq_to_median_gain_base']} weeks per patient "
                f"({imp['waits_gap_worstq_to_median_gain_low']} at a quarter closure, {imp['waits_gap_worstq_to_median_gain_high']} at three quarters).")
    a2.markdown(f"**Length of stay.** The worst quarter of the 212 regions keeps patients {imp['worst_quartile_mean_los_2024']} days "
                f"against a median of {imp['median_los_2024']}, a gap of {imp['los_gap_days_per_stay']} bed-days per stay. "
                f"Closing half of it frees {imp['los_gap_days_per_stay_gain_base']} bed-days per stay "
                f"({imp['los_gap_days_per_stay_gain_low']} at a quarter closure, {imp['los_gap_days_per_stay_gain_high']} at three quarters).")
    a3.markdown(f"**The UK gap.** UK waits sit {imp['uk_weeks_saved_per_patient_if_eu_mean']} weeks above the EU 2024 mean "
                f"of {imp['uk_waits_if_eu_mean_2024']} weeks. Closing half of that gap saves "
                f"{imp['uk_weeks_saved_per_patient_if_eu_mean_gain_base']} weeks per patient, with no extra spending assumed "
                f"({imp['uk_weeks_saved_per_patient_if_eu_mean_gain_low']} at a quarter closure, {imp['uk_weeks_saved_per_patient_if_eu_mean_gain_high']} at three quarters).")

    gap(0.6)
    st.subheader("Recovery by country, worst and best")
    ctry_rec = regions.groupby("country_name")["recovery_score"].mean().round(0)
    wcol2, bcol2 = st.columns(2)
    with wcol2:
        st.markdown("**Lowest recovery, 2024**")
        st.dataframe(ctry_rec.nsmallest(5).rename("Recovery Score").reset_index(), hide_index=True, width="stretch",
                     column_config={"country_name": "Country",
                                    "Recovery Score": st.column_config.NumberColumn(format="%.0f")})
    with bcol2:
        st.markdown("**Highest recovery, 2024**")
        st.dataframe(ctry_rec.nlargest(5).rename("Recovery Score").reset_index(), hide_index=True, width="stretch",
                     column_config={"country_name": "Country",
                                    "Recovery Score": st.column_config.NumberColumn(format="%.0f")})
    footer()

elif page == "Evidence":
    st.subheader("Brief coverage: the five analysis areas")
    st.caption("Each block answers one analysis area from the challenge brief, using the cuts the brief names. "
               "These are dataset-wide cuts; the sidebar filters apply to the Board page. "
               "Values are simulated; the method notes on the Analyst page give the formulas.")
    eu_names = country.loc[country["is_eu_member"] == True, "country_name"]
    work_c = work.merge(country[["country_id", "country_name", "income_group"]], on="country_id")

    # ---------------------------------------------------------------- area 1
    st.markdown("### 1. The pandemic shock in acute care")
    pre = df[df.pandemic_phase == "Pre-Pandemic"].groupby("country_name")["icu_occupancy_pct"].mean()
    acute = df[df.pandemic_phase == "Acute Pandemic"].groupby("country_name")["icu_occupancy_pct"].mean()
    icu_delta = (acute - pre).sort_values()
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure(go.Bar(x=icu_delta.values, y=icu_delta.index, orientation="h",
                               marker_color=[CORAL if v >= 10 else TEAL for v in icu_delta.values]))
        fig.update_xaxes(title="Percentage points, acute minus pre-pandemic")
        st.plotly_chart(chart_base(fig, "ICU occupancy rise by country", "Country"), width="stretch")
    with c2:
        ed_q = df.groupby(["year_quarter", "quarter_start_date"])["ed_4hr_pct"].mean().reset_index()
        ed_q = ed_q.sort_values("quarter_start_date")
        trough = ed_q.loc[ed_q["ed_4hr_pct"].idxmin()]
        fig = go.Figure(go.Scatter(x=ed_q["year_quarter"], y=ed_q["ed_4hr_pct"],
                                   line=dict(color=TEAL, width=3)))
        add_phase_bands(fig, ed_q["year_quarter"].tolist())
        fig.add_annotation(x=trough["year_quarter"], y=trough["ed_4hr_pct"],
                           text=f"lowest: {trough['ed_4hr_pct']:.1f}% ({trough['year_quarter']})",
                           showarrow=True, arrowhead=2, ax=0, ay=-40,
                           font=dict(color=CORAL), bordercolor=CORAL, borderwidth=1)
        st.plotly_chart(chart_base(fig, "ED 4-hour performance by quarter", "%"), width="stretch")

    resp_q = df.groupby(["year_quarter", "quarter_start_date"])["respiratory_illness_pct"].mean().reset_index()
    resp_q = resp_q.sort_values("quarter_start_date")
    resp_base = resp_q[resp_q["quarter_start_date"] < "2020-04-01"]["respiratory_illness_pct"].mean()
    resp_peak = resp_q.loc[resp_q["respiratory_illness_pct"].idxmax()]
    fig = go.Figure(go.Scatter(x=resp_q["year_quarter"], y=resp_q["respiratory_illness_pct"],
                               line=dict(color=TEAL, width=3), name="Respiratory illness"))
    fig.add_hline(y=resp_base, line_dash="dot", line_color=GREY,
                  annotation_text=f"pre-pandemic {resp_base:.2f}%", annotation_position="bottom right")
    fig.add_annotation(x=resp_peak["year_quarter"], y=resp_peak["respiratory_illness_pct"],
                       text=f"peak {resp_peak['respiratory_illness_pct']:.1f}% ({resp_peak['year_quarter']})",
                       showarrow=True, arrowhead=2, ax=0, ay=-40, font=dict(color=CORAL))
    add_phase_bands(fig, resp_q["year_quarter"].tolist())
    st.plotly_chart(chart_base(fig, "Recorded respiratory illness by quarter", "%"), width="stretch")
    st.caption(f"Respiratory illness peaked at {resp_peak['respiratory_illness_pct']:.1f}% in "
               f"{resp_peak['year_quarter']} and ended 2024 Q4 at "
               f"{resp_q.iloc[-1]['respiratory_illness_pct']:.2f}%, against a pre-pandemic "
               f"{resp_base:.2f}% — it returned to its earlier level (a difference of "
               f"{resp_q.iloc[-1]['respiratory_illness_pct'] - resp_base:+.2f} points).")

    # ---------------------------------------------------------------- area 2
    st.markdown("### 2. The elective backlog and who recovered")
    w19 = df[df.year == 2019].groupby("country_name")["elective_wait_weeks"].mean()
    w21 = df[df.year == 2021].groupby("country_name")["elective_wait_weeks"].mean()
    chg = (w21 - w19)
    median_chg = chg.median()
    similar = int((chg.sub(median_chg).abs() <= 1.0).sum())
    c1, c2 = st.columns(2)
    with c1:
        lim = max(w19.max(), w21.max()) * 1.05
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=[0, lim], y=[0, lim], mode="lines",
                                 line=dict(color=GREY, dash="dot", width=1), name="no change"))
        fig.add_trace(go.Scatter(x=w19.values, y=w21.values, mode="markers", text=w19.index,
                                 marker=dict(color=CORAL, size=8), name="country"))
        fig.update_xaxes(title="2019 waits (weeks)")
        fig.update_yaxes(title="2021 waits (weeks)")
        st.plotly_chart(chart_base(fig, "Elective waits, 2019 vs 2021", "2021 (weeks)"), width="stretch")
        st.caption(f"All {int((chg > 0).sum())} of {len(chg)} countries had longer waits in 2021. "
                   f"The median rise was {median_chg:+.1f} weeks, and {similar} countries moved by "
                   f"within 1.0 week of that median — the 'similar amount' the brief asks us to count.")
    with c2:
        post = df[(df.country_name.isin(["Sweden", "Norway", "Denmark", "Finland", "Germany"]))
                  & (df.quarter_start_date >= "2021-10-01")]
        qp = post.groupby(["year_quarter", "quarter_start_date", "country_name"])["elective_wait_weeks"].mean().reset_index()
        qp = qp.sort_values("quarter_start_date")
        fig = go.Figure()
        for i, cname in enumerate(["Sweden", "Norway", "Denmark", "Finland", "Germany"]):
            s = qp[qp.country_name == cname]
            fig.add_trace(go.Scatter(x=s["year_quarter"], y=s["elective_wait_weeks"], name=cname,
                                     line=dict(width=2, color=[TEAL, CORAL, GREY, "#FFFFFF", "#7FB3C8"][i])))
        st.plotly_chart(chart_base(fig, "Nordics and Germany after 2021", "weeks"), width="stretch")
        last = qp[qp.quarter_start_date == qp["quarter_start_date"].max()].set_index("country_name")["elective_wait_weeks"]
        st.caption("2024 Q4: " + ", ".join(f"{c} {last[c]:.1f} wks" for c in last.sort_values().index) +
                   " — all five are back at or below their 2019 level.")

    uk_y = df[df.country_name == "United Kingdom"].groupby("year")["elective_wait_weeks"].mean()
    eu_y = df[df.country_name.isin(eu_names)].groupby("year")["elective_wait_weeks"].mean()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=uk_y.index, y=uk_y.values, name="United Kingdom", line=dict(color=CORAL, width=3)))
    fig.add_trace(go.Scatter(x=eu_y.index, y=eu_y.values, name="EU member mean", line=dict(color=TEAL, width=3)))
    st.plotly_chart(chart_base(fig, "United Kingdom vs EU member waits, by year", "weeks"), width="stretch")
    st.caption(f"2019: UK {uk_y[2019]:.1f} vs EU {eu_y[2019]:.1f}. The UK line crosses above the EU mean in "
               f"{int(next(y for y in uk_y.index if uk_y[y] > eu_y[y]))} and ends 2024 at {uk_y[2024]:.1f} "
               f"against {eu_y[2024]:.1f}, a gap of {uk_y[2024] - eu_y[2024]:+.1f} weeks.")

    # ---------------------------------------------------------------- area 3
    st.markdown("### 3. Health spending")
    sp_uk = df[df.country_name == "United Kingdom"].groupby("year")["health_spend_per_capita_usd"].mean()
    sp_eu = df[df.country_name.isin(eu_names)].groupby("year")["health_spend_per_capita_usd"].mean()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=sp_uk.index, y=sp_uk.values, name="United Kingdom", line=dict(color=CORAL, width=3)))
    fig.add_trace(go.Scatter(x=sp_eu.index, y=sp_eu.values, name="EU member mean", line=dict(color=TEAL, width=3)))
    st.plotly_chart(chart_base(fig, "Health spending per person, UK vs EU", "USD per person"), width="stretch")
    st.caption(f"Every year of the period the UK spends less per person than the EU mean: on average "
               f"${sp_uk.mean():,.0f} against ${sp_eu.mean():,.0f} ({sp_uk.mean() / sp_eu.mean():.2f}x). "
               f"In 2024 the gap is ${sp_uk[2024]:,.0f} against ${sp_eu[2024]:,.0f}. So the UK is not "
               f"out-spending its peers while its waits rise — the opposite.")

    # ---------------------------------------------------------------- area 4
    st.markdown("### 4. The workforce under strain")
    bo = work_c.groupby("survey_year")["burnout_index"].mean()
    vuk = work_c[work_c.country_name == "United Kingdom"].groupby("survey_year")["vacancy_rate_pct"].mean()
    veu = work_c[work_c.country_name.isin(eu_names)].groupby("survey_year")["vacancy_rate_pct"].mean()
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure(go.Scatter(x=bo.index, y=bo.values, line=dict(color=CORAL, width=3)))
        fig.add_annotation(x=bo.idxmax(), y=bo.max(), text=f"peak {bo.max():.1f} ({bo.idxmax()})",
                           showarrow=True, arrowhead=2, ax=0, ay=-35, font=dict(color=CORAL))
        st.plotly_chart(chart_base(fig, "Burnout index by survey year", "index 0-100"), width="stretch")
    with c2:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=vuk.index, y=vuk.values, name="United Kingdom",
                                 line=dict(color=CORAL, width=3), mode="lines+markers"))
        fig.add_trace(go.Scatter(x=veu.index, y=veu.values, name="EU member mean",
                                 line=dict(color=TEAL, width=3), mode="lines+markers"))
        st.plotly_chart(chart_base(fig, "Staff vacancy rate, UK vs EU", "%"), width="stretch")

    r = work_c["vacancy_rate_pct"].corr(work_c["burnout_index"])
    k = work_c["vacancy_rate_pct"].cov(work_c["burnout_index"]) / work_c["vacancy_rate_pct"].var()
    b = work_c["burnout_index"].mean() - k * work_c["vacancy_rate_pct"].mean()
    xs = [work_c["vacancy_rate_pct"].min(), work_c["vacancy_rate_pct"].max()]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=work_c["vacancy_rate_pct"], y=work_c["burnout_index"], mode="markers",
                             marker=dict(color=TEAL, size=5, opacity=0.45), name="region-year"))
    fig.add_trace(go.Scatter(x=xs, y=[k * x + b for x in xs], mode="lines",
                             line=dict(color=CORAL, width=3), name=f"fit (r = {r:.2f})"))
    fig.update_xaxes(title="Vacancy rate (%)")
    st.plotly_chart(chart_base(fig, "Vacancy against burnout, every region and survey year", "Burnout index"),
                    width="stretch")
    st.caption(f"All {len(work_c):,} region-years plotted ({work_c['system_id'].nunique()} regions x "
               f"{work_c['survey_year'].nunique()} survey years). Vacancy and burnout move together at "
               f"r = {r:.2f}; the line is descriptive, not causal.")

    b_uk = work_c[work_c.country_name == "United Kingdom"]
    b_hi = work_c[(work_c.income_group == "High income") & (work_c.country_name != "United Kingdom")]
    g_uk = b_uk.groupby("survey_year")["burnout_index"].mean()
    g_hi = b_hi.groupby("survey_year")["burnout_index"].mean()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=g_uk.index, y=g_uk.values, name="United Kingdom", line=dict(color=CORAL, width=3)))
    fig.add_trace(go.Scatter(x=g_hi.index, y=g_hi.values, name="Other high-income countries",
                             line=dict(color=TEAL, width=3)))
    fig.add_vline(x=2022, line_dash="dot", line_color=GREY, annotation_text="2022 peak")
    st.plotly_chart(chart_base(fig, "Burnout after the 2022 peak, UK vs other high-income", "index 0-100"),
                    width="stretch")
    st.caption(f"From 2022 to 2024 UK burnout fell {g_uk[2024] - g_uk[2022]:+.1f} "
               f"({g_uk[2022]:.1f} to {g_uk[2024]:.1f}); other high-income countries fell "
               f"{g_hi[2024] - g_hi[2022]:+.1f} ({g_hi[2022]:.1f} to {g_hi[2024]:.1f}). "
               f"The UK recovered its workforce strain more slowly than its peers.")

    # ---------------------------------------------------------------- area 5
    st.markdown("### 5. Long-running disease trends")
    inc = df[df.year == 2024].groupby("income_group")["cancer_incidence_per_100k"].mean().sort_values()
    fig = go.Figure(go.Bar(x=inc.index, y=inc.values,
                           marker_color=[TEAL if "High" not in i else CORAL for i in inc.index]))
    fig.update_yaxes(title="per 100,000")
    st.plotly_chart(chart_base(fig, "Recorded cancer incidence 2024, by income group", "per 100,000"),
                    width="stretch")
    st.caption(f"High income {inc.get('High income', float('nan')):.0f} vs low income "
               f"{inc.get('Low income', float('nan')):.0f} per 100k. 'Recorded' is doing the work here: "
               "a system that diagnoses more will record more, so this is a detection and reporting "
               "artefact of simulated data, not a finding about real disease burden. Cardiovascular and "
               "diabetes trends by WHO region are on the Analyst page.")

    # ------------------------------------------------- deliverable framing
    st.markdown("### Capacity, supply, wastage and environment")
    st.caption("The brief asks for coverage of four areas. The dataset can measure two of them; the other "
               "two are proxies and are labelled as such rather than dressed up as measurements.")
    beds = df.groupby("year")["beds_per_1000"].mean()
    los = df.groupby("year")["avg_length_of_stay_days"].mean()
    readm = df.groupby("year")["readmission_30d_pct"].mean()
    spend = df.groupby("year")["health_spend_per_capita_usd"].mean()
    frame = pd.DataFrame([
        {"Area": "Capacity", "Measure": "Hospital beds per 1,000; ICU occupancy; ED 4-hour; elective waits",
         "Status": "Measured",
         "Evidence": f"beds {beds.iloc[0]:.2f} -> {beds.iloc[-1]:.2f} per 1,000; "
                     f"ICU {df[df.year == 2024].icu_occupancy_pct.mean():.1f}% in 2024"},
        {"Area": "Supply availability", "Measure": "Spending per person as an input proxy",
         "Status": "Proxy - no stock or procurement column in the data",
         "Evidence": f"spend ${spend.iloc[0]:,.0f} -> ${spend.iloc[-1]:,.0f} per person"},
        {"Area": "Wastage", "Measure": "Length of stay, 30-day readmissions",
         "Status": "Measured",
         "Evidence": f"LOS {los.iloc[0]:.2f} -> {los.iloc[-1]:.2f} days; "
                     f"readmissions {readm.iloc[0]:.2f}% -> {readm.iloc[-1]:.2f}%"},
        {"Area": "Environmental impact", "Measure": "Bed-days per stay as a resource-use proxy",
         "Status": "Proxy - no emissions or energy column in the data",
         "Evidence": f"median stay {df[df.year == 2024].avg_length_of_stay_days.median():.1f} days in 2024"},
    ])
    st.dataframe(frame, hide_index=True, width="stretch")
    footer()

else:
    st.subheader("Trends by quarter, with pandemic phases")
    metric = st.selectbox("Metric", ["elective_wait_weeks", "ed_4hr_pct", "icu_occupancy_pct"],
                          format_func=lambda c: {"elective_wait_weeks": "Elective waits (weeks)",
                                                 "ed_4hr_pct": "ED 4-hour performance (%)",
                                                 "icu_occupancy_pct": "ICU occupancy (%)"}[c])
    q = df.groupby(["year_quarter", "quarter_start_date"])[metric].mean().reset_index().sort_values("quarter_start_date")
    fig = go.Figure(go.Scatter(x=q["year_quarter"], y=q[metric], line=dict(color=TEAL, width=3)))
    add_phase_bands(fig, q["year_quarter"].tolist())
    st.plotly_chart(chart_base(fig, "Global mean by quarter"), width="stretch")

    st.subheader("Country rankings, 2024")
    ctry = regions.groupby("country_name").agg(
        recovery=("recovery_score", "mean"), efficiency=("efficiency_score", "mean"),
        outcome=("outcome_score", "mean"), waits=("waits_24", "mean"),
        strain_type=("strain_type", lambda s: s.mode().iloc[0])).reset_index().sort_values("recovery")
    st.dataframe(ctry, hide_index=True, width="stretch",
                 column_config={"country_name": "Country",
                                "recovery": st.column_config.NumberColumn("Recovery", format="%.0f"),
                                "efficiency": st.column_config.NumberColumn("Efficiency", format="%.0f"),
                                "outcome": st.column_config.NumberColumn("Outcome", format="%.0f"),
                                "waits": st.column_config.NumberColumn("Waits (wks)", format="%.1f"),
                                "strain_type": "Main strain type"})

    st.subheader("Regions of one country")
    drill = st.selectbox("Country detail", sorted(regions["country_name"].unique()),
                         index=sorted(regions["country_name"].unique()).index("United Kingdom"))
    st.dataframe(regions[regions["country_name"] == drill].sort_values("waits_24", ascending=False)
                 [["system_name", "waits_24", "ed_24", "los_24", "recovery_score", "efficiency_score",
                   "outcome_score", "strain_type", "action"]],
                 hide_index=True, width="stretch",
                 column_config={"system_name": "Region",
                                "waits_24": st.column_config.NumberColumn("Waits (wks)", format="%.1f"),
                                "ed_24": st.column_config.NumberColumn("ED %", format="%.0f"),
                                "los_24": st.column_config.NumberColumn("Stay (days)", format="%.1f"),
                                "recovery_score": st.column_config.NumberColumn("Recovery", format="%.0f"),
                                "efficiency_score": st.column_config.NumberColumn("Efficiency", format="%.0f"),
                                "outcome_score": st.column_config.NumberColumn("Outcome", format="%.0f"),
                                "strain_type": "Strain type", "action": "First action"})

    wcol, fcol = st.columns(2)
    with wcol:
        st.subheader("Workforce strain")
        wy = work.groupby("survey_year")[["burnout_index", "vacancy_rate_pct"]].mean().reset_index()
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=wy["survey_year"], y=wy["burnout_index"], name="Burnout index",
                                 line=dict(color=CORAL, width=3)))
        fig.add_trace(go.Scatter(x=wy["survey_year"], y=wy["vacancy_rate_pct"], name="Vacancy %",
                                 line=dict(color=TEAL, width=3)))
        st.plotly_chart(chart_base(fig, "Burnout and vacancy by year"), width="stretch")
    with fcol:
        st.subheader("UK elective waits: actual and forecast")
        uk = df[df["country_name"] == "United Kingdom"].groupby("year_quarter")["elective_wait_weeks"].mean().reset_index()
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=uk["year_quarter"], y=uk["elective_wait_weeks"], name="Actual",
                                 line=dict(color=TEAL, width=3)))
        fig.add_trace(go.Scatter(x=forecast["quarter"], y=forecast["ci_high"], line=dict(width=0), showlegend=False))
        fig.add_trace(go.Scatter(x=forecast["quarter"], y=forecast["ci_low"], line=dict(width=0),
                                 fill="tonexty", fillcolor="rgba(251,115,93,0.20)", name="95% band"))
        fig.add_trace(go.Scatter(x=forecast["quarter"], y=forecast["forecast_waits_weeks"], name="ARIMA forecast",
                                 line=dict(color=CORAL, width=3, dash="dash")))
        st.plotly_chart(chart_base(fig, "UK waits to 2026, no recovery in the forecast", "weeks"),
                        width="stretch")

    st.subheader("Disease trends by WHO region")
    dis = df.groupby(["who_region", "year"])[["cardiovascular_prevalence_pct", "diabetes_prevalence_pct"]].mean().reset_index()
    dcol1, dcol2 = st.columns(2)
    for col, mcol, title in [(dcol1, "cardiovascular_prevalence_pct", "Cardiovascular prevalence (%)"),
                             (dcol2, "diabetes_prevalence_pct", "Diabetes prevalence (%)")]:
        fig = go.Figure()
        for i, reg in enumerate(sorted(dis["who_region"].unique())):
            s = dis[dis["who_region"] == reg]
            fig.add_trace(go.Scatter(x=s["year"], y=s[mcol], name=reg,
                                     line=dict(width=2, color=[TEAL, CORAL, GREY, "#FFFFFF", "#7FB3C8", "#E8A87C"][i % 6])))
        with col:
            st.plotly_chart(chart_base(fig, title, "%"), width="stretch")

    with st.expander("Method notes and caveats"):
        st.markdown(
            """
**Recovery Score** is the mean of two percentile ranks across the 212 regions: closeness of 2024 elective
waits to the region's own 2019 waits, and closeness of 2024 ED performance to its own 2019 level.

**Outcome Score** is the mean percentile rank of 2024 waits (inverted), ED performance, length of stay
(inverted) and readmissions (inverted). **Efficiency Score** is the Outcome Score divided by spending
relative to the 2024 median spend per person, converted to a percentile. Outcome and Efficiency are
shown together, and very low spending still inflates Efficiency: the Strained and starved group reads
88 on Efficiency because it spends about $313 per person, not because its outcomes are good. Read
Efficiency only next to Outcome.

**Strain types** come from a K-Means clustering (k = 4, fixed seed) on 2024 waits, ED performance,
length of stay, readmissions, spend and the Recovery and Efficiency scores. The grouping is soft
(silhouette 0.28), so a type is a starting label, not a verdict.

**First actions** follow fixed rules in a fixed order: spending below $1,000 per person means basic
capacity first (staff and essential supplies), then length of stay in the worst quarter of regions,
then the largest ED gap, then the largest waits gap, then vacancy above 10% with burnout above 65.
Four regions labelled Strained and starved (all in Brazil) spend just above the $1,000 line, so a flow
rule reaches them first; the label still marks them as low-spend systems.

**Limits.** The dataset has no columns for medicine stock, procurement or emissions. Length of stay,
readmissions and spend per outcome stand in for those areas, and that substitution is a limit of this
work. The data has no patient volumes, so gains are stated in weeks and bed-days only. Cancer
incidence rises with income group in this dataset (688 per 100k in high-income countries against 68 in
low-income ones); we read that as a detection and reporting artefact of simulated data and do not
present it as a finding.
            """
        )
    footer()
