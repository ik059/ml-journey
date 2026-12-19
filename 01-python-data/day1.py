import numpy as np

readings = [1.5,2.5,3.5,4.5,5.5]

doubled_readings = readings * 2

print(doubled_readings)

np_array = np.array(readings)

doubled_np_array = np_array * 2
print(doubled_np_array)

print(f"Shape:{np_array.shape}, dType:{np_array.dtype}")

to_kPa = np_array * 100
print(f"To kPa:{to_kPa}")
print(f"mean:{np_array.mean()}")
print(f"max:{np_array.max()}")

threshold = 4.0
is_alarm = threshold <= np_array
print(is_alarm)
result = np_array[is_alarm]
print(result)
print(f"Sum of masked:{len(result)}")