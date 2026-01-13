import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# Monte Carlo Simulation of Exoplanet Transit Detection
# --------------------------------------------------

# Create a time axis (30 days of observation)
time = np.linspace(0, 30, 1000)

# Transit and noise parameters
transit_depth = 0.01      # Brightness drop during transit
noise_level = 0.005       # Observational noise
num_simulations = 500     # Number of Monte Carlo runs

# Store detected signal strengths
detected_signal_strengths = []

# Monte Carlo loop
for _ in range(num_simulations):

    # Start with constant stellar brightness
    flux = np.ones_like(time)

    # Randomly choose transit parameters
    transit_center = np.random.uniform(5, 25)
    transit_duration = np.random.uniform(0.3, 0.8)

    # Apply the transit dip
    in_transit = np.abs(time - transit_center) < (transit_duration / 2)
    flux[in_transit] -= transit_depth

    # Add Gaussian observational noise
    noisy_flux = flux + np.random.normal(
        loc=0,
        scale=noise_level,
        size=len(time)
    )

    # Use the minimum flux as a simple detection metric
    detected_signal_strengths.append(np.min(noisy_flux))

# Plot distribution of detected signals
plt.figure(figsize=(8, 5))
plt.hist(detected_signal_strengths, bins=30)
plt.xlabel("Minimum Observed Flux")
plt.ylabel("Number of Simulations")
plt.title("Monte Carlo Distribution of Exoplanet Transit Signals")
plt.show()

# Plot one example light curve
plt.figure(figsize=(10, 4))
plt.plot(time, noisy_flux)
plt.xlabel("Time (days)")
plt.ylabel("Normalized Flux")
plt.title("Example Simulated Light Curve with Transit and Noise")
plt.show()
