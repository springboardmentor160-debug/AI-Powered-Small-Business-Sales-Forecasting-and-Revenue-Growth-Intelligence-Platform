import os

import streamlit as st

import requests

import pandas as pd

# Resolve project/data paths from this file, not the terminal's working directory.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")

# =========================================

# PAGE CONFIGURATION

# =========================================

st.set_page_config(

    page_title="MarketMind AI",

    page_icon="📊",

    layout="wide"

)


# =========================================
# MARKETMIND AI - PREMIUM DARK THEME
# =========================================

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    :root {
        --mm-bg: #0b1220;
        --mm-panel: #111c2e;
        --mm-panel-soft: #152238;
        --mm-border: #263852;
        --mm-text: #edf4ff;
        --mm-muted: #9aacc4;
        --mm-teal: #27d7c2;
        --mm-blue: #579bff;
    }

    .stApp {
        background: radial-gradient(circle at 12% 0%, #172b45 0%, #0b1220 42%, #080e19 100%);
        color: var(--mm-text);
        font-family: 'Inter', sans-serif;
    }

    [data-testid="stHeader"] {
        background: rgba(11, 18, 32, 0.88);
    }

    [data-testid="stSidebar"] {
        background: #0d1829;
        border-right: 1px solid var(--mm-border);
    }

    [data-testid="stSidebar"] * {
        color: var(--mm-text);
    }

    .block-container {
        max-width: 1480px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: #f3f7ff !important;
        font-family: 'Inter', sans-serif !important;
        letter-spacing: -0.5px;
    }

    h1 {
        font-weight: 800 !important;
        letter-spacing: -1px;
    }

    h2, h3 {
        font-weight: 700 !important;
    }

    p, label, [data-testid="stCaptionContainer"] {
        color: var(--mm-muted);
    }

    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #172740 0%, #111c2e 100%);
        border: 1px solid #2b405d;
        border-radius: 16px;
        padding: 18px 20px;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.18);
        transition: border-color 0.2s ease, transform 0.2s ease;
    }

    [data-testid="stMetric"]:hover {
        border-color: var(--mm-teal);
        transform: translateY(-2px);
    }

    [data-testid="stMetricLabel"] {
        color: #a9bad0 !important;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #f5f8ff !important;
        font-weight: 800;
    }

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        border: 1px solid var(--mm-border);
        border-radius: 12px;
        overflow: hidden;
    }

    [data-testid="stPlotlyChart"],
    [data-testid="stVegaLiteChart"],
    [data-testid="stArrowVegaLiteChart"] {
        background: var(--mm-panel);
        border: 1px solid var(--mm-border);
        border-radius: 15px;
        padding: 8px;
    }

    .stButton > button,
    .stDownloadButton > button {
        background: linear-gradient(105deg, #20cbb8 0%, #438ff0 100%);
        color: #071321 !important;
        border: 0;
        border-radius: 10px;
        font-weight: 700;
        min-height: 42px;
        transition: filter 0.2s ease, transform 0.2s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        filter: brightness(1.08);
        transform: translateY(-1px);
    }

    input, textarea {
        background: #111c2e !important;
        color: #f3f7ff !important;
        border-radius: 9px !important;
    }

    [data-baseweb="select"] > div {
        background: #111c2e;
        border-color: var(--mm-border);
        border-radius: 9px;
    }

    [data-testid="stExpander"],
    [data-testid="stForm"] {
        background: rgba(17, 28, 46, 0.86);
        border: 1px solid var(--mm-border);
        border-radius: 13px;
    }

    [data-testid="stForm"] {
        padding: 18px;
    }

    [data-testid="stAlert"] {
        border-radius: 12px;
    }

    hr {
        border-color: #263852;
        margin: 1.6rem 0;
    }

    footer {
        visibility: hidden;
    }

    @media (max-width: 768px) {
        .block-container {
            padding: 1rem 0.8rem 2rem 0.8rem;
        }
        h1 {
            font-size: 1.8rem !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =========================================

# API URL

# =========================================

API_URL = "http://127.0.0.1:8000"

# =========================================

# SESSION STATE

# =========================================

if "logged_in" not in st.session_state:

    st.session_state.logged_in = False

if "user_name" not in st.session_state:

    st.session_state.user_name = ""

if "user_role" not in st.session_state:

    st.session_state.user_role = ""

if "user_email" not in st.session_state:

    st.session_state.user_email = ""

# =========================================

# HELPER FUNCTION

# =========================================

@st.cache_data(ttl=30, show_spinner=False)
def _get_cached_data(endpoint):
    """Cache shared dashboard GET responses briefly to avoid repeat API calls."""
    response = requests.get(
        f"{API_URL}{endpoint}",
        timeout=(3, 8)
    )
    response.raise_for_status()
    return response.json()


def get_data(endpoint):
    """Load dashboard data; never cache the admin user list."""
    try:
        if endpoint == "/admin/users":
            response = requests.get(
                f"{API_URL}{endpoint}",
                timeout=(3, 8)
            )
            response.raise_for_status()
            return response.json()

        return _get_cached_data(endpoint)

    except (requests.RequestException, ValueError):
        return None


@st.cache_data(show_spinner=False)
def load_csv_cached(file_path, modified_time):
    """Cache a local CSV and invalidate it when its modification time changes."""
    return pd.read_csv(file_path)


@st.cache_data(show_spinner=False)
def load_file_bytes_cached(file_path, modified_time):
    """Cache report bytes and invalidate the cache when the file changes."""
    with open(file_path, "rb") as file:
        return file.read()

# =========================================

# LOGIN / REGISTER PAGE

# =========================================

def login_page():

    st.title("📊 MARKETMIND AI")

    st.subheader("Welcome to MarketMind AI")

    tab1, tab2 = st.tabs(

        ["Login", "Register"]

    )

    # =====================================

    # LOGIN

    # =====================================

    with tab1:

        st.subheader("Login")

        email = st.text_input(

            "Email",

            key="login_email"

        )

        password = st.text_input(

            "Password",

            type="password",

            key="login_password"

        )

        if st.button("Login"):

            if email == "" or password == "":

                st.warning(

                    "Please enter email and password."

                )

            else:

                login_data = {

                    "email": email,

                    "password": password

                }

                try:

                    response = requests.post(

                        f"{API_URL}/login",

                        json=login_data,

                        timeout=10

                    )

                    if response.status_code == 200:

                        data = response.json()

                        user_data = data.get(

                            "user",

                            {}

                        )

                        st.session_state.logged_in = True

                        st.session_state.user_name = (

                            user_data.get(

                                "name",

                                email

                            )

                        )

                        st.session_state.user_email = (

                            user_data.get(

                                "email",

                                email

                            )

                        )

                        st.session_state.user_role = (

                            user_data.get(

                                "role",

                                "user"

                            )

                        )

                        st.success(

                            "Login successful! ✅"

                        )

                        st.rerun()

                    else:

                        st.error(

                            "Invalid email or password ❌"

                        )

                except Exception:

                    st.error(

                        "Backend is not running ❌"

                    )

    # =====================================

    # REGISTER

    # =====================================

    with tab2:

        st.subheader("Create New Account")

        name = st.text_input(

            "Name",

            key="register_name"

        )

        register_email = st.text_input(

            "Email",

            key="register_email"

        )

        register_password = st.text_input(

            "Password",

            type="password",

            key="register_password"

        )

        role = st.selectbox(

            "Role",

            [

                "user",

                "admin"

            ]

        )

        if st.button("Register"):

            if (

                name == ""

                or register_email == ""

                or register_password == ""

            ):

                st.warning(

                    "Please fill all fields."

                )

            else:

                register_data = {

                    "name": name,

                    "email": register_email,

                    "password": register_password,

                    "role": role

                }

                try:

                    response = requests.post(

                        f"{API_URL}/register",

                        json=register_data,

                        timeout=10

                    )

                    if response.status_code == 200:

                        st.success(

                            "Registration successful! "

                            "Now login. ✅"

                        )

                    else:

                        try:

                            error_data = response.json()

                            st.error(

                                error_data.get(

                                    "detail",

                                    "Registration failed."

                                )

                            )

                        except Exception:

                            st.error(

                                "Registration failed."

                            )

                except Exception:

                    st.error(

                        "Backend is not running ❌"

                    )

# =========================================

# DASHBOARD

# =========================================

def dashboard():

    # =====================================

    # HEADER

    # =====================================

    col1, col2 = st.columns(

        [5, 1]

    )

    with col1:

        st.title(

            "MARKETMIND AI"

        )

        st.caption(

            f"Welcome, "

            f"{st.session_state.user_name} "

            f"({st.session_state.user_role})"

        )

    with col2:

        st.write("")

        if st.button("🚪 Logout"):

            st.session_state.logged_in = False

            st.session_state.user_name = ""

            st.session_state.user_role = ""

            st.session_state.user_email = ""

            st.rerun()

    # =====================================

    # ROLE ACCESS

    # =====================================

    if st.session_state.user_role == "admin":

        st.success(

            "👑 Admin Access: Full system access"

        )

    elif st.session_state.user_role == "manager":

        st.info(

            "📊 Manager Access: Analytics and inventory access"

        )

    elif st.session_state.user_role == "sales_executive":

        st.info(

            "💼 Sales Executive Access: Sales dashboard access"

        )

    else:

        st.warning(

            "👤 Standard User Access"

        )

    # =====================================

    # ADMIN PANEL

    # =====================================

    if st.session_state.user_role == "admin":

        st.markdown("---")

        st.subheader(

            "👑 Admin Panel"

        )

        st.write(

            "Admin-only features"

        )

        if st.button(

            "👥 View All Users"

        ):

            users_data = get_data(

                "/admin/users"

            )

            if users_data:

                users_df = pd.DataFrame(

                    users_data

                )

                st.dataframe(

                    users_df,

                    use_container_width=True,

                    hide_index=True

                )

            else:

                st.error(

                    "Unable to load users."

                )

    # =====================================

    # STORE SELECTOR

    # =====================================

    st.markdown("---")

    st.selectbox(

        "Store",

        ["Downtown"]

    )

    # =====================================

    # BACKEND DATA

    # =====================================

    summary_data = get_data(

        "/summary"

    )

    inventory_data = get_data(

        "/inventory/summary"

    )

    top_product_data = get_data(

        "/sales/top-product"

    )

    trend_data = get_data(

        "/sales/trend"

    )

    forecast_data = get_data(

        "/forecast/revenue"

    )

    segment_data = get_data(

        "/customers/segments"

    )

    recommendation_data = get_data(

        "/inventory/recommendations"

    )

    # =====================================

    # BUSINESS OVERVIEW

    # =====================================

    st.markdown("---")

    st.subheader(

        "Business Overview"

    )

    col1, col2, col3 = st.columns(3)

    # -------------------------------------

    # TOTAL REVENUE

    # -------------------------------------

    with col1:

        if summary_data:

            st.metric(

                "💰 TOTAL REVENUE",

                f"₹{summary_data.get('revenue', 0):,.0f}"

            )

        else:

            st.metric(

                "💰 TOTAL REVENUE",

                "No Data"

            )

    # -------------------------------------

    # LOW STOCK

    # -------------------------------------

    with col2:

        if inventory_data:

            st.metric(

                "📦 LOW STOCKS",

                inventory_data.get(

                    "low_stock_products",

                    0

                )

            )

        else:

            st.metric(

                "📦 LOW STOCKS",

                "No Data"

            )

    # -------------------------------------

    # TOP PRODUCT

    # -------------------------------------

    with col3:

        if top_product_data:

            product_name = top_product_data.get(

                "product",

                "No Data"

            )

            if len(product_name) > 25:

                product_name = (

                    product_name[:25]

                    + "..."

                )

            st.metric(

                "🏆 TOP PRODUCT",

                product_name

            )

        else:

            st.metric(

                "🏆 TOP PRODUCT",

                "No Data"

            )

    # =====================================

    # SALES TREND

    # =====================================

    st.markdown("---")

    st.subheader(

        "📈 Sales Trend Chart | Last 30 Days"

    )

    if trend_data:

        try:

            trend_df = pd.DataFrame(

                trend_data

            )

            trend_df["date"] = pd.to_datetime(

                trend_df["date"]

            )

            trend_df = trend_df.sort_values(

                "date"

            )

            trend_chart = trend_df.set_index(

                "date"

            )

            st.line_chart(

                trend_chart["revenue"]

            )

        except Exception:

            st.warning(

                "Unable to display sales trend."

            )

    else:

        st.warning(

            "Sales trend data is not available."

        )

    # =====================================

    # REVENUE FORECAST

    # =====================================

    st.markdown("---")

    st.subheader(

        "🔮 Revenue Forecast | Next 30 Days"

    )

    if forecast_data:

        try:

            forecast_df = pd.DataFrame(

                forecast_data["forecast"]

            )

            forecast_df["date"] = pd.to_datetime(

                forecast_df["date"]

            )

            forecast_df = forecast_df.sort_values(

                "date"

            )

            # ---------------------------------

            # FORECAST SUMMARY METRICS

            # ---------------------------------

            forecast_values = (

                forecast_df[

                    "predicted_revenue"

                ]

                .astype(float)

                .tolist()

            )

            if forecast_values:

                average_forecast = (

                    sum(forecast_values)

                    / len(forecast_values)

                )

                highest_forecast = max(

                    forecast_values

                )

                lowest_forecast = min(

                    forecast_values

                )

                metric1, metric2, metric3 = (

                    st.columns(3)

                )

                with metric1:

                    st.metric(

                        "📊 Average Forecast",

                        f"₹{average_forecast:,.0f}"

                    )

                with metric2:

                    st.metric(

                        "📈 Highest Forecast",

                        f"₹{highest_forecast:,.0f}"

                    )

                with metric3:

                    st.metric(

                        "📉 Lowest Forecast",

                        f"₹{lowest_forecast:,.0f}"

                    )

            # ---------------------------------

            # FORECAST CHART

            # ---------------------------------

            forecast_chart = forecast_df.set_index(

                "date"

            )

            st.line_chart(

                forecast_chart[

                    "predicted_revenue"

                ]

            )

            st.caption(

                "Forecast generated using Prophet. "

                "The prediction represents expected daily revenue."

            )

            # ---------------------------------

            # FORECAST DETAILS

            # ---------------------------------

            with st.expander(

                "View Forecast Details"

            ):

                display_forecast = (

                    forecast_df.copy()

                )

                display_forecast[

                    "date"

                ] = display_forecast[

                    "date"

                ].dt.strftime(

                    "%d %b %Y"

                )

                display_forecast[

                    "predicted_revenue"

                ] = display_forecast[

                    "predicted_revenue"

                ].round(2)

                display_forecast[

                    "lower_bound"

                ] = display_forecast[

                    "lower_bound"

                ].round(2)

                display_forecast[

                    "upper_bound"

                ] = display_forecast[

                    "upper_bound"

                ].round(2)

                st.dataframe(

                    display_forecast,

                    use_container_width=True,

                    hide_index=True

                )

        except Exception as error:

            st.warning(

                f"Unable to display revenue forecast: {error}"

            )

    else:

        st.info(

            "Revenue forecast data is not available."

        )

    # =====================================

    # FORECAST MODEL PERFORMANCE

    # =====================================

    st.markdown("---")

    st.subheader(

        "📊 Forecast Model Performance"

    )

    model_file = (

        os.path.join(DATA_DIR, "forecast_model_comparison.csv")

    )

    if os.path.exists(model_file):

        try:

            model_df = load_csv_cached(
                model_file,
                os.path.getmtime(model_file)
            ).copy()

            if (

                "MAE" in model_df.columns

                and "RMSE" in model_df.columns

            ):

                model_df["MAE"] = (

                    model_df["MAE"]

                    .astype(float)

                    .round(2)

                )

                model_df["RMSE"] = (

                    model_df["RMSE"]

                    .astype(float)

                    .round(2)

                )

            st.dataframe(

                model_df,

                use_container_width=True,

                hide_index=True

            )

            st.caption(

                "Models evaluated using MAE and RMSE "

                "on the same time-based test period."

            )

        except Exception:

            st.info(

                "Unable to load model comparison."

            )

    else:

        st.info(

            "Forecast model comparison is not available yet."

        )

    # =====================================

    # BUSINESS REPORT DOWNLOAD

    # =====================================

    st.subheader(

        "📄 Business Report"

    )

    business_report_file = (

        os.path.join(DATA_DIR, "business_report.xlsx")

    )

    if os.path.exists(

        business_report_file

    ):

        try:

            report_bytes = load_file_bytes_cached(
                business_report_file,
                os.path.getmtime(business_report_file)
            )

            st.download_button(

                label="📥 Download Business Report",

                data=report_bytes,

                file_name="business_report.xlsx",

                mime=(

                    "application/vnd.openxmlformats-officedocument."

                    "spreadsheetml.sheet"

                )

            )

        except Exception:

            st.info(

                "Business report could not be loaded."

            )

    else:

        st.info(

            "Business report file is not available yet."

        )

    # =====================================

    # INVENTORY + CUSTOMER SEGMENTS

    # =====================================

    st.markdown("---")

    col1, col2 = st.columns(2)

    # =====================================

    # INVENTORY RECOMMENDATIONS

    # =====================================

    with col1:

        st.subheader(

            "📦 Inventory Recommendations"

        )

        if recommendation_data:

            try:

                recommendation_df = pd.DataFrame(

                    recommendation_data

                )

                display_columns = [

                    "product_name",

                    "category",

                    "stock_quantity",

                    "reorder_level",

                    "recommendation"

                ]

                available_columns = [

                    column

                    for column in display_columns

                    if column in recommendation_df.columns

                ]

                st.write(

                    f"**{len(recommendation_df)} "

                    f"inventory recommendations found**"

                )

                st.dataframe(

                    recommendation_df[

                        available_columns

                    ],

                    use_container_width=True,

                    hide_index=True

                )

            except Exception:

                st.warning(

                    "Unable to display inventory recommendations."

                )

        else:

            st.info(

                "No inventory recommendations available."

            )

    # =====================================

    # CUSTOMER SEGMENTS

    # =====================================

    with col2:

        st.subheader(

            "👥 Customer Segments"

        )

        if segment_data:

            try:

                segment_df = pd.DataFrame(

                    segment_data

                )

                if "segment" in segment_df.columns:

                    segment_count = (

                        segment_df[

                            "segment"

                        ]

                        .value_counts()

                        .sort_values()

                    )

                    st.bar_chart(

                        segment_count,

                        horizontal=True

                    )

                    st.caption(

                        "Customers grouped based on purchasing behavior."

                    )

                else:

                    st.info(

                        "Customer segment data is available."

                    )

            except Exception:

                st.info(

                    "Unable to display customer segments."

                )

        else:

            st.info(

                "Customer segmentation data is not available."

            )

    # =====================================
    # MILESTONE 3: AI PRODUCT RECOMMENDATIONS
    # =====================================

    st.markdown("---")
    st.subheader("🛍️ AI Product Recommendations")
    st.caption(
        "Explore personalized product suggestions and products frequently "
        "purchased together."
    )

    personal_col, association_col = st.columns(2)

    with personal_col:
        st.markdown("### 👤 Personalized Recommendations")
        customer_id_input = st.text_input(
            "Customer ID",
            value="12346",
            key="milestone3_customer_id",
            help="Enter a customer ID present in the recommendation dataset.",
        )

        if st.button(
            "Get Personalized Recommendations",
            key="get_personalized_recommendations",
            use_container_width=True,
        ):
            if not customer_id_input.strip():
                st.warning("Please enter a customer ID.")
            else:
                try:
                    response = requests.get(
                        f"{API_URL}/recommendations/customer/"
                        f"{customer_id_input.strip()}",
                        params={"limit": 5},
                        timeout=15,
                    )
                    if response.status_code == 200:
                        payload = response.json()
                        recommendations = payload.get("recommendations", [])
                        if recommendations:
                            st.success(
                                f"{len(recommendations)} recommendations found "
                                f"for customer {payload.get('customer_id', customer_id_input)}."
                            )
                            personal_df = pd.DataFrame(recommendations)
                            rename_map = {
                                "stock_code": "Stock Code",
                                "product": "Recommended Product",
                                "recommendation_score": "Recommendation Score",
                                "method": "Method",
                            }
                            personal_df = personal_df.rename(columns=rename_map)
                            if "Recommendation Score" in personal_df.columns:
                                personal_df["Recommendation Score"] = (
                                    pd.to_numeric(
                                        personal_df["Recommendation Score"],
                                        errors="coerce",
                                    ).round(4)
                                )
                            st.dataframe(
                                personal_df,
                                use_container_width=True,
                                hide_index=True,
                            )
                        else:
                            st.info(
                                payload.get(
                                    "message",
                                    "No recommendations found for this customer.",
                                )
                            )
                    else:
                        try:
                            detail = response.json().get("detail", response.text)
                        except ValueError:
                            detail = response.text
                        st.error(
                            f"Recommendation API returned {response.status_code}: "
                            f"{detail}"
                        )
                except requests.RequestException as error:
                    st.error(
                        "Could not connect to the recommendation API. "
                        f"Check that FastAPI is running. Details: {error}"
                    )

    with association_col:
        st.markdown("### 🧺 Frequently Bought Together")
        stock_code_input = st.text_input(
            "Purchased Product Stock Code",
            value="23289",
            key="milestone3_stock_code",
            help="Enter a stock code present in the association rules dataset.",
        )

        if st.button(
            "Find Related Products",
            key="get_association_recommendations",
            use_container_width=True,
        ):
            if not stock_code_input.strip():
                st.warning("Please enter a stock code.")
            else:
                try:
                    response = requests.get(
                        f"{API_URL}/recommendations/product/"
                        f"{stock_code_input.strip()}",
                        params={
                            "limit": 5,
                            "min_confidence": 0.20,
                            "min_support": 0.005,
                        },
                        timeout=15,
                    )
                    if response.status_code == 200:
                        payload = response.json()
                        recommendations = payload.get("recommendations", [])
                        if recommendations:
                            st.success(
                                f"{len(recommendations)} related products found "
                                f"for stock code {payload.get('stock_code', stock_code_input)}."
                            )
                            association_df = pd.DataFrame(recommendations)
                            rename_map = {
                                "purchased_product": "Purchased Product",
                                "recommended_stock_code": "Recommended Stock Code",
                                "recommended_product": "Recommended Product",
                                "support": "Support",
                                "confidence": "Confidence",
                                "lift": "Lift",
                                "method": "Method",
                            }
                            association_df = association_df.rename(
                                columns=rename_map
                            )
                            for metric_column in [
                                "Support",
                                "Confidence",
                                "Lift",
                            ]:
                                if metric_column in association_df.columns:
                                    association_df[metric_column] = pd.to_numeric(
                                        association_df[metric_column],
                                        errors="coerce",
                                    ).round(4)
                            st.dataframe(
                                association_df,
                                use_container_width=True,
                                hide_index=True,
                            )
                            st.caption(
                                "Support measures how often products occur together; "
                                "confidence estimates the conditional frequency; lift "
                                "compares the association with independent occurrence. "
                                "Check support and transaction counts before interpreting "
                                "very high lift values."
                            )
                        else:
                            st.info(
                                payload.get(
                                    "message",
                                    "No matching product associations were found.",
                                )
                            )
                    else:
                        try:
                            detail = response.json().get("detail", response.text)
                        except ValueError:
                            detail = response.text
                        st.error(
                            f"Association API returned {response.status_code}: "
                            f"{detail}"
                        )
                except requests.RequestException as error:
                    st.error(
                        "Could not connect to the recommendation API. "
                        f"Check that FastAPI is running. Details: {error}"
                    )

    # =====================================

    # EXPORT DASHBOARD REPORT

    # =====================================

    st.markdown("---")

    st.subheader(

        "📄 Export Dashboard Report"

    )

    report_data = {

        "Metric": [

            "Total Revenue",

            "Total Sales",

            "Total Customers",

            "Total Products",

            "Low Stock Products"

        ],

        "Value": [

            summary_data.get(

                "revenue",

                0

            )

            if summary_data

            else 0,

            summary_data.get(

                "sales",

                0

            )

            if summary_data

            else 0,

            summary_data.get(

                "customers",

                0

            )

            if summary_data

            else 0,

            summary_data.get(

                "products",

                0

            )

            if summary_data

            else 0,

            inventory_data.get(

                "low_stock_products",

                0

            )

            if inventory_data

            else 0

        ]

    }

    report_df = pd.DataFrame(

        report_data

    )

    csv = (

        report_df

        .to_csv(index=False)

        .encode("utf-8")

    )

    st.download_button(

        label="📥 Export Dashboard CSV",

        data=csv,

        file_name="marketmind_report.csv",

        mime="text/csv"

    )

    # =====================================

    # BACKEND STATUS

    # =====================================

    st.markdown("---")

    if summary_data:

        st.success(

            "Backend connected successfully ✅"

        )

    else:

        st.error(

            "FastAPI backend is not running ❌"

        )

# =========================================

# MAIN APPLICATION

# =========================================

if st.session_state.logged_in:

    dashboard()

else:

    login_page()
