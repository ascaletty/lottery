import numpy as np
from scipy.optimize import fsolve

# constants (example values)
hc = 150          # W/m^2K
As = 0.0006        # m^2
eps = 0.5
sigma = 5.67e-8
Tf = 15+273         # K
Ts = 25+273         # K
W = -5          # W

def f(T):
    return hc*As*(T-Tf) + eps*sigma*As*(T**4 - Ts**4) + W

T_guess = 330
T_solution = fsolve(f, T_guess)

print("Chip temperature:", T_solution[0], "K")

