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