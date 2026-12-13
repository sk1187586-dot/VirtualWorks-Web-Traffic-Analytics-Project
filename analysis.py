

import pandas as pd

# Load datasets
sessions = pd.read_csv("web_sessions.csv")
views = pd.read_csv("page_views.csv")

# Key Metrics
users = sessions["user_id"].nunique()
total_sessions = len(sessions)
page_views = len(views)

avg_engagement = sessions["engagement_time_sec"].mean()
engagement_rate = (sessions["engaged_session"] == "Yes").mean() * 100
bounce_rate = 100 - engagement_rate
conversion_rate = (sessions["purchased"] == "Yes").mean() * 100

print("WEB TRAFFIC ANALYTICS REPORT")
print("Date: 1-31 October 2026")
print("--------------------------------")
print("Users:", users)
print("Sessions:", total_sessions)
print("Page Views:", page_views)
print("Average Engagement Time:", round(avg_engagement, 2), "seconds")
print("Engagement Rate:", round(engagement_rate, 2), "%")
print("Bounce Rate:", round(bounce_rate, 2), "%")
print("Conversion Rate:", round(conversion_rate, 2), "%")

# Top 5 Pages
print("\nTOP 5 PAGES")
print(views["page_path"].value_counts().head(5))

# Top 3 Traffic Sources
print("\nTOP 3 TRAFFIC SOURCES")
print(sessions["channel"].value_counts().head(3))

# Visitor Journey
steps = {
    "Product Page": views[views["page_path"].str.startswith("/product/")]["session_id"].nunique(),
    "Cart": views[views["page_path"] == "/cart"]["session_id"].nunique(),
    "Checkout": views[views["page_path"] == "/checkout"]["session_id"].nunique(),
    "Payment": views[views["page_path"] == "/checkout/payment"]["session_id"].nunique(),
    "Order Confirmed": views[views["page_path"] == "/order-confirmed"]["session_id"].nunique()
}

print("\nVISITOR JOURNEY")
for step, count in steps.items():
    print(step, ":", count)

# Device Comparison
print("\nDEVICE COMPARISON")
print(sessions.groupby("device").agg(
    Sessions=("session_id", "count"),
    Purchases=("purchased", lambda x: (x == "Yes").sum()),
    Engagement_Time=("engagement_time_sec", "mean")
))
