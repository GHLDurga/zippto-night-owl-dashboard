import pandas as pd

# Load data
df = pd.read_csv("data/delivered_post.csv")

df["hour"] = pd.to_numeric(df["hour"])

# Identify customer groups
all_users = set(df["customer_id"].dropna().unique())

night_users = set(
    df.loc[df["hour"].isin([0, 1, 2, 3]), "customer_id"].unique()
)

non_night_users = all_users - night_users

# Count daytime orders per customer
day_orders = (
    df[df["hour"].isin([4, 5, 6, 7, 8, 9, 10, 11,
                        12, 13, 14, 15, 16, 17,
                        18, 19, 20, 21, 22, 23])]
    .groupby("customer_id")["order_id"]
    .nunique()
)

# Include customers with zero daytime orders
night_day_orders = day_orders.reindex(
    list(night_users), fill_value=0
)

non_night_day_orders = day_orders.reindex(
    list(non_night_users), fill_value=0
)

# Calculate averages
night_avg = night_day_orders.mean()
non_night_avg = non_night_day_orders.mean()

difference = non_night_avg - night_avg
percentage = (difference / non_night_avg) * 100

print("BONUS 1 VERIFICATION")
print("--------------------")

print("Total customers:", len(all_users))
print("Night users:", len(night_users))
print("Non-night users:", len(non_night_users))

print("\nAverage daytime orders:")
print("Night users:", round(night_avg, 6))
print("Non-night users:", round(non_night_avg, 6))

print("\nDifference:", round(difference, 6))
print("Night users' daytime orders are",
      round(percentage, 2), "% lower.")

# Compare with saved result
saved = pd.read_csv(
    "bonus_outputs/bonus1_daytime_behavior.csv"
)

print("\nPREVIOUS SAVED RESULTS:")
print(saved.to_string(index=False))