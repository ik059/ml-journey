import numpy as np

stable_sensor = [2.0,2.1,1.9,2.0]
noisy_sensor = [1.0,3.0,1.0,3.0]
two_d_array = [stable_sensor,noisy_sensor]
np_array = np.array(two_d_array)
mean_per_sensor = np_array.mean(axis=1)
std_per_sensor = np_array.std(axis=1)

print(f"Mean per sensor: {mean_per_sensor.round(2)}")
print(f"STD per sensor: {std_per_sensor.round(2)}")

noisy_sensor_argmax = std_per_sensor.argmax()
print(f"Nosiy snsor is: {noisy_sensor_argmax}")
first_time_step_highest_reading = np_array[noisy_sensor_argmax].argmax()
print(f"First time step for highest reading :{first_time_step_highest_reading}")
