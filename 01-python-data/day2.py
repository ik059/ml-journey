import numpy as np
readings = [2.0,2.4,2.2,3.6,2.8,2.6]
np_readings = np.array(readings)
print(np_readings[0])
print(np_readings[-1])
print(np_readings[1:4])
print(np_readings[-3:])
last_three = np_readings[-3:]
print(last_three.mean())

timestamps = np.arange(0,60,10)
zeros = np.zeros(6)
evenly_spaced = np.linspace(0,1,5)

print(f"timestamps:{timestamps}")
print(f"zeros:{zeros}")
print(f"evenly spaced:{evenly_spaced}")
print(f"timestamp shape: {timestamps.shape}")

pressure_sensors = [[2.0,2.2,2.1,2.3],[3.0,3.3,3.2,3.6],[1.0,1.1,0.9,1.2]]
np_pressure_sensors = np.array(pressure_sensors)
print(f"NP array shape: {np_pressure_sensors.shape}")
print(f"Sesnsor B readings: {np_pressure_sensors[1:2][0]}")
print(f"Sensor B at time step 2: {np_pressure_sensors[1,2]}")
print(f"Latest reading for each sensors: {np_pressure_sensors[:,-1]}")
print(f"Mean for each sensor: {np_pressure_sensors.mean(axis=1)}")
print(f"Highest reading for each time step: {np_pressure_sensors.max(axis=0)}")