import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


sensors = pd.DataFrame({
    "sensors" : ["A", "B", "C"],
    "location" : ["pump", "tank", "valve"],
    "pressure" : [2.1,3.4,1.0]
})
print(f"Dataframe:")
print(sensors)
print(f"Shape: {sensors.shape}")
print(f"Pressures: {sensors['pressure']}")
print(f"Pressure Mean: {sensors['pressure'].mean().round(2)}")

print("________________________________")
generate = np.random.default_rng(seed=42)
pressure_readings = generate.normal(loc=2.0,scale=0.1,size=1000)
timestamps = pd.date_range(start="2026-12-20 08:00:00", periods= 1000, freq="10s")

df = pd.DataFrame({
    "sensor"   : "Pressure",
    "pressure" : pressure_readings,
    "timestamp" : timestamps
})

print(f"First five rows:")
print(df.head())
print(f"Last three rows:")
print(df.tail(3))
print(f"Describe:")
print(df.describe())
print("Timestamp and Pressure")
print(df[['pressure','timestamp']].head(3))
print("Rows position at 10 to 14")
print(df.iloc[10:15])
print("Filter pressure more than 2.25 and count:")
print(df[df['pressure'] > 2.25])
print(len(df[df['pressure'] > 2.25]))
pd_mean = df['pressure'].mean()
pd_std = df['pressure'].std()
lower_bound = pd_mean - 2 * pd_std
upper_bound = pd_mean + 2 * pd_std
filered = (df["pressure"] < lower_bound) | (df["pressure"] > upper_bound)
print(df[['pressure','timestamp']][filered].head(5))

df.to_csv("sensor_data.csv",index=False)
csv_without_parse_date = pd.read_csv("sensor_data.csv")
print(csv_without_parse_date.dtypes)
csv_with_parse_date = pd.read_csv("sensor_data.csv", parse_dates=["timestamp"])
print(csv_with_parse_date.dtypes)
df.to_csv("sensor_data_2.csv")

# print(df.describe())
# plt.figure(figsize=(10,4))
# plt.plot(df['timestamp'], df["pressure"])
# plt.xlabel("Time")
# plt.ylabel("Bar")
# plt.title("Pressure Over Time")
# plt.savefig("Pressure.png", dpi=150, bbox_inches="tight")
# plt.show()

# plt.figure(figsize=(10,4))
# plt.plot(df['timestamp'], df["pressure"], label="Pressure")
# plt.xlabel("Time")
# plt.ylabel("Bar")
# plt.title("Pressure anomalies (mean ± 2 std)")
# plt.scatter(df['timestamp'][filered], df["pressure"][filered], color="red", label="Anomaly", zorder=3)
# plt.axhline(upper_bound, color="gray",linestyle="--", label="Upper Bound")
# plt.axhline(lower_bound, color="gray",linestyle="--", label="Lower Bound")
# plt.text(0.01,0.99,f"Upper anomaly count {(df['pressure'] > upper_bound).sum()}", transform=plt.gca().transAxes,fontsize=9,verticalalignment="top")
# plt.text(0.01,0.11,f"Lower anomaly count {(df['pressure'] < lower_bound).sum()}", transform=plt.gca().transAxes,fontsize=9,verticalalignment="top")
# plt.legend(loc="upper right", bbox_to_anchor=(1.01, 0.15), ncol=1)
# plt.savefig("Anomalies.png", dpi=150, bbox_inches="tight")
# plt.show()


df_indexed = df.set_index("timestamp")
per_min = df_indexed['pressure'].resample('min').mean()
per_15_min = df_indexed['pressure'].resample('15min').mean()
print(len(per_min))
print(len(per_15_min))
smooth = df_indexed['pressure'].rolling(30).mean()
print(f"Smoot: {len(smooth)},{smooth.isna().sum()}")
print(smooth.head())

plt.figure(figsize=(10,5))
plt.plot(df_indexed.index, df_indexed['pressure'], alpha=0.3, label="Raw")
plt.plot(smooth.index, smooth, label="Rolling Mean (5 min)")
plt.xlabel("Time")
plt.ylabel("Pressure")
plt.title("Pressure according to time(Rooling Mean)")
plt.legend()
plt.savefig("Rooling.png", dpi=150, bbox_inches="tight")
plt.show()

copied_pressure_sensor = df["pressure"].copy()
copied_pressure_sensor.iloc[300:320] = np.nan
print(f"Number of is NaN: {copied_pressure_sensor.isna().sum()}")
#copied_pressure_sensor = copied_pressure_sensor.dropna()
print(f"Length after drop NA: {len(copied_pressure_sensor)}")
before_rows_around_the_gap = copied_pressure_sensor.iloc[298:302]
after_rows_around_the_gap = copied_pressure_sensor.iloc[318:322]
print("Before rows around the Gap: ")
print(before_rows_around_the_gap)
print("After rows arounf the Gap: ")
print(after_rows_around_the_gap)
with_ffill = copied_pressure_sensor.ffill()
with_interpolate = copied_pressure_sensor.interpolate()
print(with_ffill.iloc[300:320])
print(with_interpolate.iloc[300:320])