import numpy as np
import pandas as pd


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
