# Reproduce the finite checks

From the repository root, use Python 3.10 or newer with the packages below.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify_flux.py
python3 verification/verify_finite_strength.py
python3 verification/verify_caged_rings.py
python3 verification/verify_holonomy_drive.py
g++ -O3 -std=c++17 verification/verify_covariance_bound.cpp -o /tmp/verify_covariance_bound
/tmp/verify_covariance_bound
```

| Script | Checks |
| --- | --- |
| `verify_flux.py` | Extracts the tagged Fourier coefficient in a graph with three competing arms, measures squared Hellinger slopes for ideal and noisy ring readout, and computes the exact Smith normal form of the projective-plane triangle lattice. A two-sheet search independently finds the shortest negative loop. |
| `verify_finite_strength.py` | Checks bounded onsite control using finite rings and controlled propagation. |
| `verify_caged_rings.py` | Checks the finite caged-ring construction and its dependence on phase-kick depth. |
| `verify_holonomy_drive.py` | Reproduces the midpoint, triangle-common and independent-site readouts with the full six-site, two-component walk. |
| `verify_covariance_bound.cpp` | Checks the exact rational quadrature inequality in the sitewise lower bound. Requires a C++17 compiler with 128-bit integer support. |

The scripts use finite matrices and explicit phase schedules. The integer lattice check uses exact arithmetic. The numerical checks use floating-point propagation and test the indicated examples and short-time slopes. The [scientific account](../science/README.md) gives the all-graph proofs and the scope of the control assumptions.
