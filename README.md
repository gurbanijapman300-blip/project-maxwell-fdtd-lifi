# Project Maxwell: 2D TMz FDTD Solver & Li-Fi Hardware Comparison

A first-principles, vectorized 2D $\text{TM}_z$ Finite-Difference Time-Domain (FDTD) electromagnetic wave solver written in Python (NumPy), paired with a physical LED–photodiode breadboard prototype to evaluate dielectric signal attenuation in Visible Light Communication (Li-Fi).

## Quantitative Summary
| Metric | 2D FDTD Simulation ($\sum E_z^2$) | Hardware Prototype (Net $V$) |
| :--- | :---: | :---: |
| **Unobstructed Baseline** | $3.8954\text{ (V/m)}^2$ | $0.68\text{ V}$ |
| **Dielectric Barrier** | $1.8441\text{ (V/m)}^2$ | $0.28\text{ V}$ |
| **Net Attenuation** | **52.66%** | **58.8%** |

## Repository Contents
* [`Project_Maxwell.pdf`](Project_Maxwell.pdf) — IEEE-formatted technical paper covering the Yee grid formulation, CFL stability, hardware configuration ($1.01\text{ cm}$ LED–photodiode spacing, $6.83\text{ M}\Omega$ load resistor, Arduino Nano 10-bit ADC), and model–hardware error analysis.
* [`fdtd_solver.py`](fdtd_solver.py) — Vectorized 2D $\text{TM}_z$ FDTD solver ($200 \times 200$ grid, $\delta = 50\text{ nm}$, $\Delta t = 0.1168\text{ fs}$, $1,500$ steps, $f_0 = 300\text{ THz}$, $\epsilon_r = 4.0$ barrier).
* [`lifi_receiver.ino`](lifi_receiver.ino) — Arduino Nano 10-bit ADC receiver telemetry sketch ($4.88\text{ mV/step}$).
* [`fdtd_simulation_results.png`](fdtd_simulation_results.png) — Simulated $E_z$ field response at receiver node $(180, 100)$.
* [`hardware_results.png`](hardware_results.png) — Empirical photodiode voltage measurements across the polymer barrier.

## Results Preview
![FDTD Simulation Results](fdtd_simulation_results.png)
![Hardware Results](hardware_results.png)

## Reproducibility
```bash
pip install numpy matplotlib
python fdtd_solver.py
```

---
*Copyright © 2026 Japman Singh. All rights reserved.*
