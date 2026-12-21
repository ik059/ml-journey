import pandas as pd
import numpy as np

generator = np.random.default_rng(seed=42)
sensor_a = generator.normal(loc=2, scale=0.1, size=200)
sensor_b = generator.normal(loc=3, scale=0.2, size=200)
sensor_c = generator.normal(loc=1, scale=0.05, size=200)
timestamp = pd.date_range(start="2026-12-21 08:00:00", periods=200, freq="10s")

print(len(sensor_a),len(sensor_b),len(sensor_c),len(timestamp))

sensor_a_data = pd.DataFrame({
    "sensor_id" : "A",
    "pressure" : sensor_a,
    "timestamp" : timestamp
})
sensor_b_data = pd.DataFrame({
    "sensor_id" : "B",
    "pressure" : sensor_b,
    "timestamp" : timestamp
})
sensor_c_data = pd.DataFrame({
    "sensor_id" : "C",
    "pressure" : sensor_c,
    "timestamp" : timestamp
})

sensor_data = pd.concat([sensor_a_data,sensor_b_data,sensor_c_data], ignore_index=True)
print(f"Shape of the DataFrame: {sensor_data.shape}")
print(f"First three rows")
print(sensor_data.head(3))
print(f"Value counts: {sensor_data['sensor_id'].value_counts()}")
print(f"Mean, STD and Count by each Sensor: ")
print(sensor_data.groupby('sensor_id')['pressure'].agg(['mean','std','count']))

sensor_data.loc[50, 'pressure'] = 2.5
sensor_data.loc[250, 'pressure'] = 2.2
sensor_data.loc[450, 'pressure'] = 1.3
global_mean = sensor_data['pressure'].mean()
global_std = sensor_data['pressure'].std()
lower_bound = global_mean - 2 * global_std
upper_bound = global_mean + 2 * global_std
print(lower_bound, upper_bound)
filtered = (sensor_data['pressure'] < lower_bound) | (sensor_data['pressure'] > upper_bound)
print(f"Flagged rows:")
print(filtered.sum())
print("Data groupby:")
print(sensor_data.groupby('sensor_id')['pressure'].agg(['mean','std','count']))

sensor_data['sensor_mean'] = sensor_data.groupby('sensor_id')['pressure'].transform('mean')
sensor_data['sensor_std'] = sensor_data.groupby('sensor_id')['pressure'].transform('std')
sensor_data['lower'] = sensor_data.groupby('sensor_id')['pressure'].transform('mean') - 2 * sensor_data.groupby('sensor_id')['pressure'].transform('std')
sensor_data['upper'] = sensor_data.groupby('sensor_id')['pressure'].transform('mean') + 2 * sensor_data.groupby('sensor_id')['pressure'].transform('std') 
sensor_data['is_anomaly'] = (sensor_data['pressure'] < sensor_data['lower']) | (sensor_data['pressure'] > sensor_data['upper'])
print(f"Anomalies per sensor: {sensor_data.groupby('sensor_id')['is_anomaly'].sum()}")
print(f"Fault datas : {sensor_data.loc[[50,250,450]]}")