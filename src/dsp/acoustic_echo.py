import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import fftconvolve

# Sampling frequency
sample_rate = 16000

# Duration of the simulated room response
duration = 0.25

# Number of samples
num_samples = int(sample_rate * duration)

# Create an impulse response
h = np.zeros(num_samples)

# Direct sound
h[0] = 1.0

# Simulated room reflections
h[400] = 0.5
h[900] = 0.3
h[1800] = 0.2
h[3000] = 0.1

# Add exponentially decaying reflections
rng = np.random.default_rng(42)
reflection_noise = rng.normal(0, 0.015, num_samples)

decay = np.exp(-np.arange(num_samples) / 1200)

h += reflection_noise * decay

# Normalize the impulse response
h /= np.max(np.abs(h))

# Visualize the impulse response
plt.figure(figsize=(12, 4))
plt.plot(np.arange(num_samples) / sample_rate, h)

plt.title("Simulated Acoustic Room Impulse Response")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()