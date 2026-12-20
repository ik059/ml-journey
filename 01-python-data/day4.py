import numpy as np

generator = np.random.default_rng(seed=42)
pressure_readings = generator.normal(loc=2.0,scale=0.1,size=1000)
print(f"First five reading: {pressure_readings[0:5].round(2)}")
mean_of_pressure_reading = pressure_readings.mean().round(2)
std_of_pressure_reading = pressure_readings.std().round(2)
print(f"Mean: {mean_of_pressure_reading}")
print(f"STD: {std_of_pressure_reading}")


pressure_readings[100] = 3.5
pressure_readings[500] = 0.5
pressure_readings[900] = 2.9

new_mean = pressure_readings.mean()
new_std = pressure_readings.std()
lower_bound = new_mean - 3 * new_std
upper_bound = new_mean + 3 * new_std
is_odd = (pressure_readings < lower_bound) | (pressure_readings > upper_bound)
print(f"New Mean : {new_mean.round(2)}")
print(f"New STD: {new_std.round(2)}")
print(f"Lower Bound: {lower_bound.round(2)}")
print(f"Upper Bound: {upper_bound.round(2)}")
print(f"Odd Values: {pressure_readings[is_odd].round(2)}")
print(f"Total odd values: {is_odd.sum()}")