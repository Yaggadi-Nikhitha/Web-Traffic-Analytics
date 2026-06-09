import pandas as pd

# Load dataset
df = pd.read_csv("data/web_traffic.csv")

print("🔹 Dataset Preview:\n")
print(df.head())

# -----------------------------
# 1. Key Metrics
# -----------------------------

# Total page views
page_views = len(df)
print(f"\n🔹 Total Page Views: {page_views}")

# Avg session duration
avg_session = df['SessionDuration'].mean()
print(f"🔹 Average Session Duration: {avg_session}")

# Avg time spent per page
avg_time = df['TimeSpent'].mean()
print(f"🔹 Average Time per Page: {avg_time}")

# -----------------------------
# 2. Drop-off Analysis
# -----------------------------

drop_off = df[df['ExitPage'] == 'Yes']
print("\n🔹 Drop-off Pages:")
print(drop_off['Page'].value_counts())

# -----------------------------
# 3. User Journey Mapping
# -----------------------------

print("\n🔹 User Journeys:")
journeys = df.groupby('UserID')['Page'].apply(list)
print(journeys)

# -----------------------------
# 4. Engagement Analysis
# -----------------------------

print("\n🔹 Click Analysis:")
print(df['Clicks'].describe())

# -----------------------------
# 5. Insights Generation
# -----------------------------

insights = []

# Drop-off insight
top_exit = drop_off['Page'].value_counts().idxmax()
insights.append(f"Most users drop off at {top_exit} page.")

# Engagement insight
if avg_time < 30:
    insights.append("Low average time spent indicates low engagement.")

# Session insight
if avg_session < 150:
    insights.append("Short session duration suggests users are not exploring much.")

insights.append("Users often leave after initial pages like Home or Products.")

# Save insights
with open("outputs/insights.txt", "w") as f:
    for i in insights:
        f.write(i + "\n")

print("\n✅ Insights Generated & Saved!")