import pandas as pd

# Load datasets
df = pd.read_csv("data/delivered_post.csv")
experiment = pd.read_csv("data/experiment.csv")
stores = pd.read_csv("data/stores.csv")

# Identify night and day orders
night = df[df["hour"].isin([0, 1, 2, 3])].copy()
day = df[~df["hour"].isin([0, 1, 2, 3])].copy()

# Variable contribution margin
df["variable_cm"] = df["net_revenue"] - df["variable_cost"]
night["variable_cm"] = night["net_revenue"] - night["variable_cost"]
day["variable_cm"] = day["net_revenue"] - day["variable_cost"]

# Calculate full night contribution margin
# Assumes the dataset covers every calendar date in the period.
df["order_date"] = pd.to_datetime(df["order_date"])
night["order_date"] = pd.to_datetime(night["order_date"])

number_of_nights = 57

night_stores = stores[stores["night_enabled"] == 1]
night_store_cost = len(night_stores) * 2300 * number_of_nights

night_full_cm = night["variable_cm"].sum() - night_store_cost

# City-level full contribution margin
city_stores = (
    night_stores.groupby("city")["store_id"]
    .nunique()
)

city_variable_cm = night.groupby("city")["variable_cm"].sum()

city_fixed_cost = city_stores * 2300 * number_of_nights

city_result = (
    city_variable_cm
    .subtract(city_fixed_cost, fill_value=0)
    .sort_values()
)


def answer_question(question):

    q = question.lower()

    # 1. City-wise night losses (check before general night questions)
    if "city" in q and ("night" in q or "loss" in q):

        worst_city = city_result.index[0]

        return (
            f"City with highest total night contribution loss: {worst_city}\n"
            f"Full contribution margin: ₹{city_result.iloc[0]:,.2f}\n\n"
            f"City-wise results:\n{city_result.to_string()}"
        )

    # 2. Total orders
    elif "total orders" in q or "how many orders" in q:
        return f"Total delivered orders: {len(df):,}"

    # 3. Night orders
    elif (
    "night orders" in q
    and "experiment" not in q
    and "free delivery" not in q
    and "increase" not in q
):
        return f"Total night orders: {len(night):,}"

    # 4. Day orders
    elif "day orders" in q:
        return f"Total day orders: {len(day):,}"

    # 5. Night contribution margin
    elif "night" in q and ("margin" in q or "profit" in q or "loss" in q):

        return (
            f"Night variable contribution margin: "
            f"₹{night['variable_cm'].sum():,.2f}\n"
            f"Night store cost: ₹{night_store_cost:,.2f}\n"
            f"Night full contribution margin: ₹{night_full_cm:,.2f}\n"
            f"Full CM per order: ₹{night_full_cm / len(night):,.2f}"
        )

    # 6. Day contribution margin
    elif "day" in q and ("margin" in q or "profit" in q):

        return (
            f"Day variable contribution margin: "
            f"₹{day['variable_cm'].sum():,.2f}\n"
            f"Day CM per order: ₹{day['variable_cm'].mean():,.2f}"
        )

    # 7. On-time delivery
    elif "on-time" in q or "on time" in q:

        percentage = df["on_time"].mean() * 100

        return f"Overall on-time delivery rate: {percentage:.2f}%"

    # 8. Night experiment results
    elif "free delivery" in q or "experiment" in q:

        night_orders = (
            night.groupby("customer_id")
            .size()
            .rename("night_orders")
        )

        experiment_result = experiment.set_index("customer_id").join(
            night_orders
        )

        experiment_result["night_orders"] = (
            experiment_result["night_orders"].fillna(0)
        )

        avg_orders = (
            experiment_result.groupby("experiment_group")["night_orders"]
            .mean()
        )

        control = avg_orders["control"]
        free = avg_orders["free_delivery"]

        lift = ((free - control) / control) * 100

        return (
            f"Average night orders per assigned customer:\n"
            f"{avg_orders.to_string()}\n\n"
            f"Percentage lift: {lift:.2f}%"
        )

    # 9. Average order value
    elif "aov" in q or "average order value" in q:

        return f"Average order value: ₹{df['gmv'].mean():.2f}"

    else:

        return (
            "I couldn't understand that question yet.\n"
            "Try asking about total orders, night orders, "
            "day orders, contribution margin, city losses, "
            "on-time delivery, experiment results, or AOV."
        )


# Test questions
if __name__ == "__main__":

    questions = [
        "How many total orders?",
        "How many night orders?",
        "What is the night contribution margin?",
        "Which city has the highest night loss?",
        "What is the on-time delivery rate?",
        "Did the free delivery experiment increase night orders?"
    ]

    for question in questions:
        print("\nQuestion:", question)
        print("Answer:", answer_question(question))