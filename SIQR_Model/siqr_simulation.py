import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
import os

# Ensure output directory exists
os.makedirs('outputs', exist_ok=True)

def siqr_model(y, t, beta, alpha, delta, gamma):
    """
    SIQR Model differential equations.
    y = [S, I, Q, R]
    S: Susceptible computers
    I: Infected computers
    Q: Quarantined computers
    R: Recovered/Restored computers
    """
    S, I, Q, R = y
    
    # Differential equations
    dSdt = -beta * S * I
    dIdt = beta * S * I - alpha * I - delta * I
    dQdt = delta * I - gamma * Q
    dRdt = alpha * I + gamma * Q
    
    return [dSdt, dIdt, dQdt, dRdt]

def run_simulation(beta, alpha, delta, gamma, y0, t):
    solution = odeint(siqr_model, y0, t, args=(beta, alpha, delta, gamma))
    return solution.T

# Initial conditions
S0 = 900
I0 = 100
Q0 = 0
R0 = 0
y0 = [S0, I0, Q0, R0]

# Time grid
t = np.linspace(0, 100, 500)

# Baseline Parameters
beta_base = 0.002
alpha_base = 0.1
delta_base = 0.05
gamma_base = 0.07

# 1. Baseline Simulation
S, I, Q, R = run_simulation(beta_base, alpha_base, delta_base, gamma_base, y0, t)

# Plotting Baseline
plt.figure(figsize=(12, 8))
plt.subplot(2, 2, 1)
plt.plot(t, S, label='S', color='blue')
plt.plot(t, I, label='I', color='red')
plt.plot(t, Q, label='Q', color='orange')
plt.plot(t, R, label='R', color='green')
plt.title('Baseline Simulation\n(β=0.01, α=0.1, δ=0.05, γ=0.07)')
plt.xlabel('Time')
plt.ylabel('Population')
plt.legend()
plt.grid(True)

# 2. Varying Infection Rate (beta)
plt.subplot(2, 2, 2)
for b in [0.005, 0.01, 0.02]:
    _, I_v, _, _ = run_simulation(b, alpha_base, delta_base, gamma_base, y0, t)
    plt.plot(t, I_v, label=f'β={b}')
plt.title('Varying Infection Rate (Infected Population)')
plt.xlabel('Time')
plt.ylabel('Infected (I)')
plt.legend()
plt.grid(True)

# 3. Varying Quarantine Rate (delta)
plt.subplot(2, 2, 3)
for d in [0.01, 0.05, 0.1]:
    _, I_v, _, _ = run_simulation(beta_base, alpha_base, d, gamma_base, y0, t)
    plt.plot(t, I_v, label=f'δ={d}')
plt.title('Varying Quarantine Rate (Infected Population)')
plt.xlabel('Time')
plt.ylabel('Infected (I)')
plt.legend()
plt.grid(True)

# 4. Varying Recovery Rate (alpha)
plt.subplot(2, 2, 4)
for a in [0.05, 0.1, 0.2]:
    _, I_v, _, _ = run_simulation(beta_base, a, delta_base, gamma_base, y0, t)
    plt.plot(t, I_v, label=f'α={a}')
plt.title('Varying Recovery Rate (Infected Population)')
plt.xlabel('Time')
plt.ylabel('Infected (I)')
plt.legend()
plt.grid(True)

plt.tight_layout()
# Save the plot
plt.savefig(os.path.join(output_dir, 'siqr_parameter_variation.png'))
print(f"Simulation complete. Results saved to '{os.path.join(output_dir, 'siqr_parameter_variation.png')}'.")
plt.show()
