# monte-carlo-exoplanet-transit
Monte Carlo simulation of exoplanet transit signals to study detection uncertainty under observational noise.
# Monte Carlo Simulation of Exoplanet Transit Detection

## Overview
This project uses Monte Carlo simulation to study how exoplanet transit signals
can be detected under realistic observational noise. By repeatedly simulating
stellar light curves with randomly generated planetary transits, the project
explores how uncertainty and noise affect transit detectability.

The focus of this project is on simulation, probabilistic thinking, and
visual analysis rather than complex detection algorithms.

---

## Objectives
- Simulate stellar light curves with exoplanet transits
- Introduce observational noise to mimic real measurements
- Use Monte Carlo methods to study detection variability
- Analyze how noise impacts transit signal strength

---

## Methodology
1. Generate a time series representing stellar brightness
2. Randomly inject transit events with varying parameters
3. Add Gaussian noise to simulate observational uncertainty
4. Repeat the simulation multiple times (Monte Carlo approach)
5. Analyze and visualize the distribution of detected signals

---

## Tools & Libraries
- Python
- NumPy
- Matplotlib

---

## Results
The Monte Carlo simulations show a distribution of transit signal strengths.
Some transits remain clearly detectable, while others are partially or fully
masked by noise, highlighting the role of uncertainty in exoplanet detection.

---

## Disclaimer
This project is exploratory and educational in nature.
It does not claim real exoplanet discovery and is intended to demonstrate
simulation and uncertainty modeling techniques used in astrophysics.
