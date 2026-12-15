import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# Project Maxwell: 2D TMz FDTD Core Solver
# Physics: Maxwell's Curl Equations in 2D (Ez, Hx, Hy)
# Method: Staggered Yee Grid, Central-Difference Space/Time
# =============================================================

# 1. Fundamental Physical Constants
c = 2.99792458e8          # Speed of light in vacuum (m/s)
mu_0 = 4 * np.pi * 1e-7   # Vacuum permeability (H/m)
eps_0 = 8.85418782e-12    # Vacuum permittivity (F/m)

# 2. Grid & Discretization Setup
Nx, Ny = 200, 200         # Spatial grid dimensions
delta = 50e-9             # Spatial resolution: dx = dy = 50 nm

# CFL Stability Condition for 2D: dt <= dx / (c * sqrt(2))
# Using a Courant factor of 0.99 for stable numerical integration
dt = 0.99 * delta / (c * np.sqrt(2.0))
max_time_steps = 1500     # Total number of iterations

# 3. Material Properties Grid
# eps_r initialized to 1.0 (vacuum) everywhere
eps_r = np.ones((Nx, Ny))

# Insert Dielectric Barrier (e.g., lens/obstruction)
# x = 80 to 120, spanning the y-axis, eps_r = 4.0
eps_r[80:121, :] = 4.0

# Calculate physical permittivity array
eps_grid = eps_r * eps_0

# 4. FDTD Update Coefficients
# H-field update coefficient (vacuum permeability everywhere)
# H_new = H_old +/- (dt / (mu * delta)) * dE
C_H = dt / (mu_0 * delta)

# E-field update coefficient (spatially dependent on permittivity)
# E_new = E_old + (dt / (eps * delta)) * (dH)
C_E = dt / (eps_grid * delta)

# 5. Field Array Initialization (Staggered Yee Grid)
Ez = np.zeros((Nx, Ny))
Hx = np.zeros((Nx, Ny))
Hy = np.zeros((Nx, Ny))

# 6. Source and Sensor Definitions
source_x, source_y = 20, 100
sensor_x, sensor_y = 180, 100
sensor_data = np.zeros(max_time_steps)

# Modulated Gaussian Pulse Parameters
# Wavelength choice: 1 um (in vacuum) -> freq = 300 THz
f0 = 300e12
tau = 20 * dt             # Pulse width
t0 = 5 * tau              # Delay to ensure smooth turn-on

# 7. Main Time-Stepping Loop
for n in range(max_time_steps):
    t = n * dt

    # -------------------------------------------------------------------------
    # Magnetic Field (H) Updates (Vectorized)
    # -------------------------------------------------------------------------
    # Hx equation: dHx/dt = -(1/mu) * dEz/dy
    # Central difference: Hx[i, j] relies on Ez[i, j+1] and Ez[i, j]
    Hx[:, :-1] -= C_H * (Ez[:, 1:] - Ez[:, :-1])

    # Hy equation: dHy/dt = (1/mu) * dEz/dx
    # Central difference: Hy[i, j] relies on Ez[i+1, j] and Ez[i, j]
    Hy[:-1, :] += C_H * (Ez[1:, :] - Ez[:-1, :])

    # -------------------------------------------------------------------------
    # Electric Field (E) Update (Vectorized)
    # -------------------------------------------------------------------------
    # Ez equation: dEz/dt = (1/eps) * (dHy/dx - dHx/dy)
    # Slicing [1:-1, 1:-1] explicitly skips the boundaries (index 0 and N-1).
    # Leaving edges at 0 implicitly enforces Perfect Electrical Conductor (PEC)
    Ez[1:-1, 1:-1] += C_E[1:-1, 1:-1] * (
        (Hy[1:-1, 1:-1] - Hy[:-2, 1:-1]) - (Hx[1:-1, 1:-1] - Hx[1:-1, :-2])
    )

    # -------------------------------------------------------------------------
    # Hard Source Injection
    # -------------------------------------------------------------------------
    # Hard source replaces the calculated field value at the node
    pulse = np.exp(-0.5 * ((t - t0) / tau)**2) * np.sin(2 * np.pi * f0 * t)
    Ez[source_x, source_y] = pulse

    # -------------------------------------------------------------------------
    # Data Extraction
    # -------------------------------------------------------------------------
    # Record E-field intensity at photodiode receiver coordinate
    sensor_data[n] = Ez[sensor_x, sensor_y]

# 8. Visualization of Receiver Data
time_axis = np.arange(max_time_steps) * dt * 1e15 # Convert to femtoseconds
plt.figure(figsize=(10, 5))
plt.plot(time_axis, sensor_data, color='darkred', linewidth=1.5)
plt.title(f"Receiver Photodiode Response at ({sensor_x}, {sensor_y})")
plt.xlabel("Time (femtoseconds)")
plt.ylabel(r"Electric Field $E_z$ (V/m)")
plt.grid(True, linestyle='--', alpha=0.7)
plt.axvline(t0*1e15, color='gray', linestyle=':', label='Pulse Center Emission')
plt.legend()
plt.tight_layout()
plt.savefig("fdtd_simulation_results.png", dpi=300)
plt.show()
