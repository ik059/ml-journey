import numpy as np

rng = np.random.default_rng(42)
readings = rng.normal(loc=50, scale=5, size=1000)
readings[10] = 120
readings[200] = -20
readings[750] = 490
print(f"mean: {readings.mean():.2f}")
print(f"Standard Dev: {readings.std():.2f}")
print(f"min: {readings.min():.2f}")
print(f"max: {readings.max():.2f}")
diff = readings - readings.mean()
z = diff / readings.std()
outliers = np.abs(z) > 3
print(outliers.sum())
print(np.where(outliers)[0])