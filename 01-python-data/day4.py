import numpy as np

generator = np.random.default_rng(seed=42)
pressure_readings = generator.normal(loc=2.0,scale=0.1,size=1000)
print(f"First five reading: {pressure_readings[0:5].round(2)}")
mean_of_pressure_reading = pressure_readings.mean().round(2)
std_of_pressure_reading = pressure_readings.std().round(2)
print(f"Mean: {mean_of_pressure_reading}")
print(f"STD: {std_of_pressure_reading}")
