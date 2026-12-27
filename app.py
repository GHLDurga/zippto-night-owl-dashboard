import streamlit as st
import pandas as pd
import plotly.express as px
from bonus3_chat import answer_question

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Zippto Night Owl Dashboard",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl – Business Dashboard")
st.markdown("### Night Delivery Performance & Experiment Analysis")

# ==========================================
# 2. LOAD DATA
# ==========================================

@st.cache_data
def load_data():

    orders = pd.read_csv("data/delivered_post.csv")
    experiment = pd.read_csv("data/experiment.csv")
    stores = pd.read_csv("data/stores.csv")

    orders['created_at'] = pd.to_datetime(orders['created_at'])
    orders['order_date'] = pd.to_datetime(orders['order_date'])

    experiment = experiment.drop_duplicates(
        subset='customer_id'
    )

    stores['night_enabled'] = (
        stores['night_enabled']
        .astype(str)
        .str.lower()
        .isin(['true', '1', 'yes'])
    )

    orders = orders.merge(
        experiment[['customer_id', 'experiment_group']],
        on='customer_id',
        how='left',
        validate='many_to_one'
    )

    orders['experiment_group'] = (
        orders['experiment_group'].fillna('Unassigned')
    )

    orders['week'] = (
        orders['order_date']
        .dt.strftime('%G-W%V')
    )

    return orders, experiment, stores


orders, experiment, stores = load_data()

# ==========================================
# 3. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Filters")

city_options = ["All"] + sorted(
    orders['city'].dropna().unique().tolist()
)

selected_city = st.sidebar.selectbox(
    "Select City",
    city_options
)

period_options = ["All", "Day", "Night"]

selected_period = st.sidebar.selectbox(
    "Select Hour Band",
    period_options
)

week_options = sorted(orders['week'].dropna().unique())

selected_weeks = st.sidebar.multiselect(
    "Select Week",
    week_options,
    default=[]
)

group_options = [
    "All",
    "control",
    "free_delivery"
]

selected_group = st.sidebar.selectbox(
    "Select Experiment Group",
    group_options
)

# ==========================================
# 4. APPLY FILTERS
# ==========================================

filtered = orders.copy()

if selected_city != "All":
    filtered = filtered[
        filtered['city'] == selected_city
    ]

if selected_period != "All":
    filtered = filtered[
        filtered['time_period'] == selected_period
    ]

if selected_weeks:
    filtered = filtered[
        filtered['week'].isin(selected_weeks)
    ]

if selected_group != "All":
    filtered = filtered[
        filtered['experiment_group'] == selected_group
    ]

# ==========================================
# 5. KPI CALCULATIONS
# ==========================================

total_orders = filtered['order_id'].nunique()

total_gmv = filtered['gmv'].sum()

aov = (
    total_gmv / total_orders
    if total_orders > 0 else 0
)

total_revenue = filtered['net_revenue'].sum()

total_rider_cost = filtered['rider_cost'].sum()

total_packaging_cost = filtered['packaging_cost'].sum()

variable_cm = (
    total_revenue
    - total_rider_cost
    - total_packaging_cost
)

cm_per_order = (
    variable_cm / total_orders
    if total_orders > 0 else 0
)

on_time_percentage = (
    filtered['on_time'].mean() * 100
    if not filtered.empty else 0
)

# ==========================================
# 6. FIXED NIGHT STORE COST
# ==========================================

# Build a complete calendar, including dates
# on which no orders were placed.

all_dates = pd.date_range(
    start=orders['order_date'].min(),
    end=orders['order_date'].max(),
    freq='D'
)

calendar = pd.DataFrame({
    'order_date': all_dates
})

calendar['week'] = (
    calendar['order_date'].dt.strftime('%G-W%V')
)

if selected_weeks:
    calendar = calendar[
        calendar['week'].isin(selected_weeks)
    ]

eligible_stores = stores[
    stores['night_enabled']
].copy()

if selected_city != "All":
    eligible_stores = eligible_stores[
        eligible_stores['city'] == selected_city
    ]

if selected_period == "Day":
    fixed_store_cost = 0
else:
    eligible_store_nights = (
        len(calendar) * len(eligible_stores)
    )

    fixed_store_cost = (
        eligible_store_nights * 2300
    )

# Only calculate full business CM when both
# experiment groups are included.

if selected_group == "All":
    full_cm = variable_cm - fixed_store_cost

    full_cm_per_order = (
        full_cm / total_orders
        if total_orders > 0 else 0
    )
else:
    full_cm = None
    full_cm_per_order = None

# ==========================================
# 7. REPEAT CUSTOMER RATE
# ==========================================

if not filtered.empty:

    customer_orders = (
        filtered.groupby('customer_id')['order_id']
        .nunique()
    )

    active_customers = len(customer_orders)

    repeat_customers = (
        customer_orders >= 2
    ).sum()

    repeat_rate = (
        repeat_customers / active_customers * 100
        if active_customers > 0 else 0
    )

else:
    active_customers = 0
    repeat_customers = 0
    repeat_rate = 0

# ==========================================
# 8. DISPLAY KPI CARDS
# ==========================================

st.subheader("Business Performance")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Orders",
    f"{total_orders:,}"
)

c2.metric(
    "Total GMV",
    f"₹{total_gmv:,.2f}"
)

c3.metric(
    "Average Order Value",
    f"₹{aov:,.2f}"
)

c4.metric(
    "Variable CM",
    f"₹{variable_cm:,.2f}"
)

c5, c6, c7, c8 = st.columns(4)

c5.metric(
    "Full Contribution Margin",
    f"₹{full_cm:,.2f}" if full_cm is not None else "N/A"
)

c6.metric(
    "Fixed Night Store Cost",
    f"₹{fixed_store_cost:,.2f}"
)

c7.metric(
    "On-Time Delivery",
    f"{on_time_percentage:.2f}%"
)

c8.metric(
    "Repeat Customer Rate",
    f"{repeat_rate:.2f}%"
)

if selected_group != "All":
    st.info(
        "Full contribution margin is not allocated "
        "to individual experiment groups. "
        "Variable CM is shown separately."
    )

# ==========================================
# 9. ORDERS BY CITY
# ==========================================

st.subheader("📍 Orders by City")

if not filtered.empty:

    city_data = filtered.groupby('city').agg(
        total_orders=('order_id', 'nunique')
    ).reset_index()

    fig1 = px.bar(
        city_data,
        x='city',
        y='total_orders',
        color='city',
        title='Total Orders by City'
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

else:
    st.info("No orders available for selected filters.")

# ==========================================
# 10. DAY VS NIGHT PERFORMANCE
# ==========================================

st.subheader("☀️ Day vs 🌙 Night Performance")

if not filtered.empty:

    period_data = filtered.groupby('time_period').agg(
        total_orders=('order_id', 'nunique'),
        total_gmv=('gmv', 'sum')
    ).reset_index()

    fig2 = px.bar(
        period_data,
        x='time_period',
        y='total_orders',
        color='time_period',
        title='Day vs Night Orders'
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ==========================================
# 11. CONTRIBUTION MARGIN BY CITY
# ==========================================

st.subheader("💰 Variable Contribution Margin by City")

if not filtered.empty:

    margin_data = filtered.groupby('city').agg(
        net_revenue=('net_revenue', 'sum'),
        rider_cost=('rider_cost', 'sum'),
        packaging_cost=('packaging_cost', 'sum')
    ).reset_index()

    margin_data['variable_cm'] = (
        margin_data['net_revenue']
        - margin_data['rider_cost']
        - margin_data['packaging_cost']
    )

    fig3 = px.bar(
        margin_data,
        x='city',
        y='variable_cm',
        color='variable_cm',
        title='Variable Contribution Margin by City'
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

# ==========================================
# 12. DELIVERY PERFORMANCE
# ==========================================

st.subheader("🚚 On-Time Delivery Performance")

if not filtered.empty:

    delivery_data = filtered.groupby('time_period').agg(
        on_time_percentage=('on_time', 'mean')
    ).reset_index()

    delivery_data['on_time_percentage'] *= 100

    fig4 = px.bar(
        delivery_data,
        x='time_period',
        y='on_time_percentage',
        title='On-Time Delivery Percentage'
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

# ==========================================
# 13. WEEKLY EXPERIMENT PERFORMANCE
# ==========================================

st.subheader("🧪 Weekly Experiment Performance")

# Use all post-launch night orders for this chart.
# Denominator includes all assigned users,
# including users who placed zero orders.

night_experiment = orders[
    orders['time_period'] == 'Night'
].copy()

weekly_data = night_experiment.groupby(
    ['week', 'experiment_group']
).agg(
    total_night_orders=('order_id', 'nunique')
).reset_index()

group_sizes = experiment.groupby(
    'experiment_group'
)['customer_id'].nunique()

weekly_data['assigned_users'] = (
    weekly_data['experiment_group'].map(group_sizes)
)

weekly_data['orders_per_user'] = (
    weekly_data['total_night_orders']
    / weekly_data['assigned_users']
)

weekly_pivot = weekly_data.pivot(
    index='week',
    columns='experiment_group',
    values='orders_per_user'
).fillna(0)

weekly_pivot = weekly_pivot.reset_index()

if {'free_delivery', 'control'}.issubset(
    weekly_pivot.columns
):

    weekly_pivot['lift_percentage'] = (
        (
            weekly_pivot['free_delivery']
            - weekly_pivot['control']
        )
        / weekly_pivot['control'].replace(0, float('nan'))
    ) * 100

    fig5 = px.line(
        weekly_pivot,
        x='week',
        y=['free_delivery', 'control'],
        markers=True,
        title='Weekly Night Orders per Assigned User'
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )

    st.write("Weekly experiment lift:")

    st.dataframe(
        weekly_pivot,
        use_container_width=True
    )

st.caption(
    "Weekly experiment chart uses all assigned users "
    "and all post-launch night orders, independently "
    "of the dashboard filters."
)

# ==========================================
# 14. DETAILED ORDER DATA
# ==========================================

st.subheader("📋 Detailed Order Data")

display_columns = [
    'order_id',
    'customer_id',
    'city',
    'created_at',
    'time_period',
    'experiment_group',
    'gmv',
    'net_revenue',
    'rider_cost',
    'packaging_cost',
    'on_time'
]

st.dataframe(
    filtered[display_columns],
    use_container_width=True
)

# ==========================================
# 15. DOWNLOAD FILTERED DATA
# ==========================================

csv_data = filtered.to_csv(
    index=False
).encode('utf-8')

st.download_button(
    label="Download Filtered Data",
    data=csv_data,
    file_name="zippto_filtered_data.csv",
    mime="text/csv"
)

# ==========================================
# 16. FOOTER
# ==========================================

st.divider()

st.markdown(
    "**Zippto Night Owl | Business Analytics Dashboard**"
)

st.caption(
    "Built using Python, Pandas, Streamlit and Plotly."
)
# ==========================================
# BONUS 3 - ASK THE DATA
# ==========================================

st.divider()

st.header("🤖 Ask the Data")
st.write(
    "Ask questions about Zippto Night Owl business performance."
)

# Store chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display previous messages
for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_question = st.chat_input(
    "Ask something about your Zippto data..."
)

if user_question:

    # Display user question
    with st.chat_message("user"):
        st.markdown(user_question)

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_question
    })

    # Generate answer
    response = answer_question(user_question)

    # Display assistant answer
    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": response
    })

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()