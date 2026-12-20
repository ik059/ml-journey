import numpy as np

generator = np.random.default_rng(seed=42)
pressure_readings = generator.normal(loc=2.0,scale=0.1,size=1000)
print(len(pressure_readings))