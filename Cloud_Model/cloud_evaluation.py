import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
import pandas as pd
import os

# Setup output directory relative to script
script_dir = os.path.dirname(os.path.abspath(__file__))
output_dir = os.path.join(script_dir, 'outputs')
os.makedirs(output_dir, exist_ok=True)

def cloud_model(y, t, a, b, lambd, mu, eta, theta):
    u, q, s, c = y
    dudt = a - b * u
    dqdt = lambd * u - mu * s * q
    dsdt = eta * q - theta * s
    dcdt = mu * s * q
    return [dudt, dqdt, dsdt, dcdt]

def run_scenario(name, a, b, lambd, mu, eta, theta, y0, t):
    solution = odeint(cloud_model, y0, t, args=(a, b, lambd, mu, eta, theta))
    u, q, s, c = solution.T
    
    # Calculate metrics
    q_max = np.max(q)
    s_max = np.max(s)
    c_final = c[-1]
    
    # Find stabilization (simple heuristic: when 1st derivative of q is near zero)
    dqdt = np.gradient(q, t)
    stab_idx = np.where(np.abs(dqdt) < 1e-4)[0]
    stab_time = t[stab_idx[0]] if len(stab_idx) > 0 else "N/A"
    
    return {
        "Scenario": name,
        "Max Queue": round(float(q_max), 2),
        "Max Servers": round(float(s_max), 2),
        "Final Throughput": round(float(c_final), 2),
        "Stab. Time": round(float(stab_time), 2) if isinstance(stab_time, (int, float)) else stab_time,
        "data": (u, q, s, c)
    }

# Initial conditions
u0, q0, s0, c0 = 100, 0, 10, 0
y0 = [u0, q0, s0, c0]
t = np.linspace(0, 500, 2000)

scenarios = [
    ("Baseline", 0.01, 0.05, 0.02, 0.02, 0.01, 0.01),
    ("Flash Crowd", 0.10, 0.05, 0.02, 0.02, 0.01, 0.01),
    ("Slow Provision", 0.01, 0.05, 0.02, 0.02, 0.001, 0.01),
    ("High Throughput", 0.01, 0.05, 0.02, 0.10, 0.01, 0.01),
    ("Aggr. Scaling", 0.01, 0.05, 0.02, 0.02, 0.05, 0.05)
]

results = []
fig, axes = plt.subplots(2, 2, figsize=(15, 12))
axes = axes.flatten()

for name, a_v, b_v, l_v, m_v, e_v, t_v in scenarios:
    res = run_scenario(name, a_v, b_v, l_v, m_v, e_v, t_v, y0, t)
    results.append({k: v for k, v in res.items() if k != "data"})
    
    u, q, s, c = res["data"]
    axes[0].plot(t, u, label=name)
    axes[1].plot(t, q, label=name)
    axes[2].plot(t, s, label=name)
    axes[3].plot(t, c, label=name)

axes[0].set_title('Users (u) Over Time')
axes[1].set_title('Queue Depth (q) Over Time')
axes[2].set_title('Active Servers (s) Over Time')
axes[3].set_title('Completed Requests (c) Over Time')

for ax in axes:
    ax.legend(prop={'size': 8})
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.set_xlabel('Time')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'cloud_scenario_comparison.png'))

# Create report
df = pd.DataFrame(results)
print("\n--- CLOUD SCENARIO EVALUATION REPORT ---\n")
print(df.to_string(index=False))
print(f"\nPlot saved as '{os.path.join(output_dir, 'cloud_scenario_comparison.png')}'")

df.to_csv(os.path.join(output_dir, 'cloud_evaluation_results.csv'), index=False)
