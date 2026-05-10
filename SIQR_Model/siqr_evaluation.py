import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
import pandas as pd
import os

# Setup output directory relative to script
script_dir = os.path.dirname(os.path.abspath(__file__))
output_dir = os.path.join(script_dir, 'outputs')
os.makedirs(output_dir, exist_ok=True)

def siqr_model(y, t, beta, alpha, delta, gamma):
    S, I, Q, R = y
    dSdt = -beta * S * I
    dIdt = beta * S * I - alpha * I - delta * I
    dQdt = delta * I - gamma * Q
    dRdt = alpha * I + gamma * Q
    return [dSdt, dIdt, dQdt, dRdt]

def run_scenario(name, beta, alpha, delta, gamma, y0, t):
    solution = odeint(siqr_model, y0, t, args=(beta, alpha, delta, gamma))
    S, I, Q, R = solution.T
    
    # Calculate metrics
    peak_idx = np.argmax(I)
    peak_time = t[peak_idx]
    peak_infected = I[peak_idx]
    
    # Time to elimination (I < 0.1)
    elim_idx = np.where(I < 0.1)[0]
    elim_time = t[elim_idx[0]] if len(elim_idx) > 0 and elim_idx[0] > peak_idx else "N/A"
    
    final_recovered = R[-1]
    
    return {
        "Scenario": name,
        "Peak Time": round(float(peak_time), 2),
        "Max Infected": round(float(peak_infected), 2),
        "Elimination Time": elim_time if isinstance(elim_time, str) else round(float(elim_time), 2),
        "Final Recovered": round(float(final_recovered), 2),
        "data": (S, I, Q, R)
    }

# Initial conditions and time
y0 = [900, 100, 0, 0]
t = np.linspace(0, 500, 2000)
gamma = 0.07

scenarios = [
    ("Baseline", 0.002, 0.1, 0.05),
    ("The Epidemic", 0.05, 0.02, 0.01),
    ("Rapid Response", 0.01, 0.1, 0.15),
    ("Stealth Worm", 0.002, 0.001, 0.005),
    ("Ideal Defense", 0.001, 0.2, 0.2)
]

results = []
plt.figure(figsize=(12, 8))

for name, b, a, d in scenarios:
    res = run_scenario(name, b, a, d, gamma, y0, t)
    results.append({k: v for k, v in res.items() if k != "data"})
    
    # Plot Infected curve for each
    plt.plot(t, res["data"][1], label=f"{name} (I)")

plt.title('SIQR Scenario Comparison: Infected Population Trends')
plt.xlabel('Time')
plt.ylabel('Number of Infected Computers (I)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)
plt.savefig(os.path.join(output_dir, 'siqr_scenario_comparison.png'))

# Create a clean report table
df = pd.DataFrame(results)
print("\n--- SIQR SCENARIO EVALUATION REPORT ---\n")
print(df.to_string(index=False))
print(f"\nPlot saved as '{os.path.join(output_dir, 'siqr_scenario_comparison.png')}'")

# Export to CSV for record keeping
df.to_csv(os.path.join(output_dir, 'siqr_evaluation_results.csv'), index=False)
