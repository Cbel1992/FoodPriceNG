import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="FoodPrice NG | Food Price Intelligence",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

NAVY = "#082B45"
GREEN = "#078A4B"
LIGHT_GREEN = "#DDF5E7"

st.markdown("""
<style>
.stApp {background:#F4F7F9;}
[data-testid="stSidebar"] {background:#082B45;}
[data-testid="stSidebar"] * {color:white !important;}
h1,h2,h3 {color:#082B45;}
div[data-testid="stMetric"] {
    background:white; border:1px solid #DCE5EA; padding:14px;
    border-radius:12px;
}
div[data-testid="stMetric"] label {color:#526575;}
div[data-testid="stMetricValue"] {color:#078A4B;}
.sim-banner {
    background:#FFF4D6; border:1px solid #E8C96B; color:#694F00;
    padding:10px 14px; border-radius:9px; font-weight:700;
}
</style>
""", unsafe_allow_html=True)

st.title("🌾 FoodPrice NG")
st.caption("Nigerian Food Price Intelligence Platform")
st.markdown(
    '<div class="sim-banner">⚠ SIMULATED DEMONSTRATION DATA — figures are dummy values, '
    'not actual market prices or official World Bank observations.</div>',
    unsafe_allow_html=True
)

@st.cache_data
def load_data(file):
    data = pd.read_excel(file, sheet_name="Monthly Price Data")
    data["price_date"] = pd.to_datetime(data["price_date"], errors="coerce")
    data["price_ngn"] = pd.to_numeric(data["price_ngn"], errors="coerce")
    data = data.dropna(subset=["price_date", "price_ngn", "state", "market", "commodity"])
    return data

uploaded = st.sidebar.file_uploader("Upload FoodPrice NG Excel dataset", type=["xlsx"])
default_path = "FoodPrice_NG_Synthetic_Demo_Data_2007_2026.xlsx"

try:
    if uploaded is not None:
        df = load_data(uploaded)
    else:
        df = load_data(default_path)
        st.sidebar.success(f"Loaded: {default_path}")
except Exception as e:
    st.error("Could not load the dataset. Place the Excel workbook beside app.py, or upload it using the sidebar.")
    st.code(str(e))
    st.stop()

# Filters
st.sidebar.header("Dashboard Filters")
min_date, max_date = df["price_date"].min().date(), df["price_date"].max().date()
date_range = st.sidebar.date_input("Date range", value=(min_date, max_date),
                                   min_value=min_date, max_value=max_date)
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
else:
    start_date, end_date = pd.Timestamp(min_date), pd.Timestamp(max_date)

states = sorted(df["state"].dropna().unique())
selected_states = st.sidebar.multiselect("States", states, default=states)
markets_available = sorted(df[df["state"].isin(selected_states)]["market"].dropna().unique())
selected_markets = st.sidebar.multiselect("Markets", markets_available, default=markets_available)
commodities = sorted(df["commodity"].dropna().unique())
selected_commodities = st.sidebar.multiselect("Commodities", commodities, default=commodities)

filtered = df[
    df["price_date"].between(start_date, end_date)
    & df["state"].isin(selected_states)
    & df["market"].isin(selected_markets)
    & df["commodity"].isin(selected_commodities)
].copy()

if filtered.empty:
    st.warning("No records match the selected filters. Please widen your date range or selections.")
    st.stop()

# Summary metrics
latest_date = filtered["price_date"].max()
latest_rows = filtered[filtered["price_date"] == latest_date]
avg_price = latest_rows["price_ngn"].mean()
avg_basket = latest_rows.groupby(["market", "commodity"])["price_ngn"].mean().groupby("market").sum().mean()
top_commodity = latest_rows.groupby("commodity")["price_ngn"].mean().idxmax()
m1, m2, m3, m4 = st.columns(4)
m1.metric("Average price (latest month)", f"₦{avg_price:,.0f}")
m2.metric("Markets selected", f"{filtered['market'].nunique():,}")
m3.metric("Commodities selected", f"{filtered['commodity'].nunique():,}")
m4.metric("Highest average-price item", top_commodity)

# Trend section
st.subheader("Commodity Price Trends")
trend = (filtered.groupby([pd.Grouper(key="price_date", freq="MS"), "commodity"], as_index=False)
         ["price_ngn"].mean())
fig_trend = px.line(trend, x="price_date", y="price_ngn", color="commodity",
                    labels={"price_date":"Month", "price_ngn":"Average price (NGN)", "commodity":"Commodity"})
fig_trend.update_layout(template="plotly_white", height=390, legend_title_text="Commodity",
                        margin=dict(l=10,r=10,t=20,b=10))
st.plotly_chart(fig_trend, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("State Comparison")
    state_compare = (filtered.groupby("state", as_index=False)["price_ngn"].mean()
                     .sort_values("price_ngn", ascending=False))
    fig_state = px.bar(state_compare, x="state", y="price_ngn", color="price_ngn",
                       color_continuous_scale=["#B8E6C8", GREEN],
                       labels={"state":"State", "price_ngn":"Average price (NGN)"})
    fig_state.update_layout(template="plotly_white", height=360, coloraxis_showscale=False,
                            margin=dict(l=5,r=5,t=15,b=5))
    st.plotly_chart(fig_state, use_container_width=True)

with right:
    st.subheader("Price Volatility Ranking")
    monthly = (filtered.groupby(["commodity", pd.Grouper(key="price_date", freq="MS")])["price_ngn"]
               .mean().reset_index())
    volatility = monthly.groupby("commodity")["price_ngn"].agg(["mean","std"]).reset_index()
    volatility["volatility_cv_pct"] = (volatility["std"] / volatility["mean"] * 100).fillna(0)
    volatility = volatility.sort_values("volatility_cv_pct", ascending=False)
    fig_vol = px.bar(volatility, x="volatility_cv_pct", y="commodity", orientation="h",
                     color="volatility_cv_pct", color_continuous_scale=["#B8E6C8", GREEN],
                     labels={"volatility_cv_pct":"Coefficient of variation (%)", "commodity":"Commodity"})
    fig_vol.update_layout(template="plotly_white", height=360, coloraxis_showscale=False,
                          yaxis={"categoryorder":"total ascending"}, margin=dict(l=5,r=5,t=15,b=5))
    st.plotly_chart(fig_vol, use_container_width=True)
    st.caption("CV = standard deviation ÷ mean × 100. Higher CV indicates greater variation in this sample.")

# Market overview: approximate state centroids, not market coordinates
st.subheader("Nigeria Market Overview")
st.caption("Markers use approximate state-centre coordinates for visual orientation, not exact market locations.")
state_coords = {
    "Lagos": (6.5244, 3.3792), "Oyo": (7.3775, 3.9470), "Kano": (12.0022, 8.5920),
    "Kaduna": (10.5105, 7.4165), "Enugu": (6.4584, 7.5464), "Anambra": (6.2100, 7.0700),
    "Rivers": (4.8156, 7.0498), "Abia": (5.5320, 7.4860), "FCT": (9.0765, 7.3986),
    "Ogun": (7.1600, 3.3500)
}
map_data = filtered.groupby("state", as_index=False)["price_ngn"].mean()
map_data["lat"] = map_data["state"].map(lambda x: state_coords.get(x, (None,None))[0])
map_data["lon"] = map_data["state"].map(lambda x: state_coords.get(x, (None,None))[1])
map_data = map_data.dropna(subset=["lat","lon"])
fig_map = px.scatter_geo(map_data, lat="lat", lon="lon", size="price_ngn", color="price_ngn",
                         hover_name="state", hover_data={"price_ngn":":,.0f","lat":False,"lon":False},
                         scope="africa", projection="mercator",
                         color_continuous_scale=["#B8E6C8", GREEN],
                         labels={"price_ngn":"Average price (NGN)"})
fig_map.update_geos(fitbounds="locations", visible=False, showcountries=True,
                    countrycolor="#AAB8C2", showland=True, landcolor="#EAF1EC")
fig_map.update_layout(template="plotly_white", height=430, margin=dict(l=0,r=0,t=0,b=0))
st.plotly_chart(fig_map, use_container_width=True)

# Market comparison table
st.subheader("Market Comparison")
market_compare = (filtered.groupby(["state","market","commodity"], as_index=False)
                  ["price_ngn"].mean().sort_values("price_ngn", ascending=False))
st.dataframe(market_compare, use_container_width=True, hide_index=True)

# Shopping calculator: quantity is in the dataset's reference unit
st.subheader("Shopping Cost Calculator")
st.caption("Enter quantities in each commodity's dataset reference unit (for example, one 50 kg bag or one tuber).")
price_reference = (filtered.sort_values("price_date")
                   .groupby(["commodity","unit"], as_index=False).tail(1)
                   .groupby(["commodity","unit"], as_index=False)["price_ngn"].mean())
if not price_reference.empty:
    calc_cols = st.columns([2,1,1])
    choices = price_reference["commodity"].tolist()
    with calc_cols[0]:
        chosen = st.selectbox("Choose commodity", choices)
    selected_row = price_reference[price_reference["commodity"] == chosen].iloc[0]
    with calc_cols[1]:
        st.number_input("Latest demo price (₦)", value=float(selected_row["price_ngn"]),
                        disabled=True, key="price_display")
    with calc_cols[2]:
        qty = st.number_input(f"Quantity ({selected_row['unit']})", min_value=0.0,
                              value=1.0, step=1.0)
    total = float(selected_row["price_ngn"]) * qty
    st.success(f"Estimated demonstration total: ₦{total:,.2f}")
else:
    st.info("No price reference is available for the current filter selection.")

with st.expander("About this dataset and its limitations"):
    st.write("""
    This workbook contains synthetic demonstration data generated for the FoodPrice NG project.
    The records are not actual Nigerian market observations and are not World Bank data.
    Use them to prototype charts, filters, data pipelines and calculations only.
    Do not use them for real purchasing, policy decisions, or published claims about food prices.
    Replace them with verified observations before launching the platform.
    """)
    st.write(f"Rows currently in filtered view: {len(filtered):,}")
    st.write(f"Latest date in filtered view: {latest_date:%B %Y}")
