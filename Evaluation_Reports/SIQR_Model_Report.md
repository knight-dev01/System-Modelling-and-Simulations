# SIQR Model Evaluation Report

This report evaluates the **SIQR (Computer Virus Propagation)** model performance after the latest baseline recalibration ($\beta = 0.002$).

## Scenario Comparison Table

| Scenario | Peak Time | Max Infected | Elimination Time | Final Recovered |
| :--- | :--- | :--- | :--- | :--- |
| **Baseline** | 2.50 | 737.43 | 62.78 | 1000.00 |
| **The Epidemic** | 0.25 | 993.86 | 307.15 | 1000.00 |
| **Rapid Response** | 0.75 | 872.56 | 37.27 | 1000.00 |
| **Stealth Worm** | 4.00 | 979.88 | N/A | 945.95 |
| **Ideal Defense** | 4.00 | 275.57 | 32.77 | 906.72 |

## Key Findings

1.  **Baseline Resilience**: With $\beta=0.002$, the system reaches peak infection later (Time=2.50) compared to previous versions, allowing more time for response.
2.  **Quarantine Efficiency**: "Rapid Response" (doubled $\delta$) eliminates the virus significantly faster than the baseline (37.27 vs 62.78).
3.  **The Threat of Persistence**: In the "Stealth Worm" scenario, extremely low recovery rates lead to long-term infection persistence.

---
*Results generated via `SIQR_Model/siqr_evaluation.py`.*
