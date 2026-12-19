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