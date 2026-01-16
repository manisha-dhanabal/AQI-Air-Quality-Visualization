import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("aqi_data.csv", parse_dates=['date'])

print("AQI Dataset (first few rows):")
print(df.head())

plt.figure(figsize=(9,4))
for city in df['city'].unique():
    city_df = df[df['city'] == city]
    plt.plot(city_df['date'], city_df['AQI'], marker='o', label=city)

plt.title("Daily AQI Trend (7 Days)")
plt.xlabel("Date")
plt.ylabel("AQI")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

avg = df.groupby('city')['AQI'].mean().sort_values(ascending=False).reset_index()

def aqi_color(aqi):
    if aqi <= 50:
        return 'green'
    elif aqi <= 100:
        return 'yellow'
    elif aqi <= 200:
        return 'orange'
    else:
        return 'red'

colors = [aqi_color(x) for x in avg['AQI']]

plt.figure(figsize=(6,4))
plt.bar(avg['city'], avg['AQI'], color=colors)
plt.title("Average AQI by City (7 Days)")
plt.xlabel("City")
plt.ylabel("Average AQI")

for i, v in enumerate(avg['AQI']):
    plt.text(i, v + 3, f"{int(v)}", ha='center')

plt.ylim(0, max(avg['AQI']) + 30)
plt.tight_layout()
plt.show()

most_polluted = avg.iloc[0]
least_polluted = avg.iloc[-1]

print("INSIGHTS:")
print(f"Most Polluted City: {most_polluted['city']} (AQI = {int(most_polluted['AQI'])})")
print(f"Least Polluted City: {least_polluted['city']} (AQI = {int(least_polluted['AQI'])})")
