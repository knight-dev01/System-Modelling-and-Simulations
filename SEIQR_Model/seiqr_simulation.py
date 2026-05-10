import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
import os

# SEIQR Model for Computer Virus Propagation
# -------------------------------------------
# S: Susceptible computers
# E: Exposed (virus received, not active)
# I: Infected (actively spreading)
# Q: Quarantined
# R: Recovered (cleaned and patched)

def seiqr_model(y, t, beta, sigma, gamma, delta, rho, N):
    S, E, I, Q, R = y
    dSdt = -beta * (I * S) / N
    dEdt = beta * (I * S) / N - sigma * E
    dIdt = sigma * E - (gamma + delta) * I
    dQdt = delta * I - rho * Q
    dRdt = gamma * I + rho * Q
    return [dSdt, dEdt, dIdt, dQdt, dRdt]

# Parameters
N = 1030
beta = 0.3      # Infection rate (30% per day)
sigma = 0.2     # Rate of becoming active (20% per day)
gamma = 0.4     # Rate of cleaning infected (40% per day)
delta = 0.1     # Rate of quarantine (10% per day)
rho = 0.05      # Rate of cleaning quarantined (5% per day)

# Initial conditions
S0 = 1000
E0 = 20
I0 = 10
Q0 = 0
R0 = 0
y0 = [S0, E0, I0, Q0, R0]

# Time vector (days)
t = np.linspace(0, 100, 1000)

def run_simulation(beta_val, label, filename):
    # Integrate the equations
    ret = odeint(seiqr_model, y0, t, args=(beta_val, sigma, gamma, delta, rho, N))
    S, E, I, Q, R = ret.T

    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(t, S, 'b', alpha=0.7, linewidth=2, label='Susceptible')
    plt.plot(t, E, 'y', alpha=0.7, linewidth=2, label='Exposed')
    plt.plot(t, I, 'r', alpha=0.7, linewidth=2, label='Infected')
    plt.plot(t, Q, 'g', alpha=0.7, linewidth=2, label='Quarantined')
    plt.plot(t, R, 'k', alpha=0.7, linewidth=2, label='Recovered')
    
    plt.xlabel('Time (days)')
    plt.ylabel('Number of Computers')
    plt.title(f'SEIQR Virus Spread Model: {label}')
    plt.legend()
    plt.grid(True)
    
    # Ensure output directory exists
    output_dir = 'SEIQR_Model/outputs'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    plt.savefig(f'{output_dir}/{filename}.png')
    plt.close()
    print(f"Simulation '{label}' saved to {output_dir}/{filename}.png")

if __name__ == "__main__":
    # Scenario 1: Standard Parameters (30% Infection rate)
    run_simulation(beta, "Standard Parameters (Beta=0.3)", "standard_scenario")
    
    # Scenario 2: High Infection Rate (60% Infection rate)
    run_simulation(0.6, "High Infection Rate (Beta=0.6)", "high_infection_scenario")
