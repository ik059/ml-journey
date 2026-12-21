import numpy as np
import pandas as pd
def generate_sensor(rng, sensor_id, mean, std, n, start):
    sensor_data = rng.normal(loc=mean,scale=std,size=n)
    timestamp = pd.date_range(start=start, periods=n, freq='10s')
    sensor_dataframe = pd.DataFrame({
        "sensor_id": sensor_id,
        "pressure": sensor_data,
        "timestamp":timestamp
    })
    return sensor_dataframe

def main():
    rng = np.random.default_rng(seed=42)
    sensor_a = generate_sensor(rng,"A",2.0,0.1,1000,"2026-12-21 08:00:00")
    sensor_b = generate_sensor(rng,"B",3.0,0.2,1000,"2026-12-21 08:00:00")
    sensor_c = generate_sensor(rng,"C",1.0,0.05,1000,"2026-12-21 08:00:00")
    sensor_dataframe = pd.concat([sensor_a,sensor_b,sensor_c], ignore_index=True)
    print(f"Shape: {sensor_dataframe.shape}")
    print(f"Head 3:")
    print(sensor_dataframe.head(3))
    sensor_dataframe.to_csv('data/sensor_data.csv', index=False)
    

if __name__ == "__main__":
    main()