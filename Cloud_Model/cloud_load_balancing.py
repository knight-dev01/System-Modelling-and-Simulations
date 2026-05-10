import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
import os

# Setup output directory relative to script
script_dir = os.path.dirname(os.path.abspath(__file__))
output_dir = os.path.join(script_dir, 'outputs')
os.makedirs(output_dir, exist_ok=True)

def cloud_model(y, t, a, b, lambd, mu, eta, theta):
    """
    Cloud Server Load Balancing Model.
    y = [u, q, s, c]
    u: users sending requests
    q: queue of request
    s: active servers
    c: completed requests
    """
    u, q, s, c = y
    
    # Differential equations
    dudt = a - b * u
    dqdt = lambd * u - mu * s * q
    dsdt = eta * q - theta * s
    dcdt = mu * s * q
    
    return [dudt, dqdt, dsdt, dcdt]

# Initial conditions (from user notes)
u0 = 100
q0 = 0
s0 = 10
c0 = 0
y0 = [u0, q0, s0, c0]

# Parameters (from user notes)
a = 0.01      # user arrival rate
b = 0.05      # user leaving rate
lambd = 0.02  # request arrival rate
mu = 0.02     # service rate
eta = 0.01    # server activation rate
theta = 0.01  # server shutdown rate

# Time grid (0 to 500 units to see stabilization)
t = np.linspace(0, 500, 1000)

# Solve the differential equations
solution = odeint(cloud_model, y0, t, args=(a, b, lambd, mu, eta, theta))
u, q, s, c = solution.T

# Plotting the results
plt.figure(figsize=(10, 8))

# First plot: Users, Queue, and Servers
plt.subplot(2, 1, 1)
plt.plot(t, u, label='Users (u)', color='blue', linewidth=2)
plt.plot(t, q, label='Queue (q)', color='red', linewidth=2)
plt.plot(t, s, label='Servers (s)', color='orange', linewidth=2)
plt.title('Cloud Load Balancing: Users, Queue, and Active Servers')
plt.ylabel('Count')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)

# Second plot: Completed Requests
plt.subplot(2, 1, 2)
plt.plot(t, c, label='Completed Requests (c)', color='green', linewidth=2)
plt.title('Accumulated Completed Requests')
plt.xlabel('Time')
plt.ylabel('Count')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'cloud_load_balancing_plot.png'))
print(f"Simulation complete. Results saved to '{os.path.join(output_dir, 'cloud_load_balancing_plot.png')}'.")

# Attempt to show the plot (requires interactive environment)
try:
    plt.show()
except Exception as e:
    print(f"Could not display plot interactively: {e}")
