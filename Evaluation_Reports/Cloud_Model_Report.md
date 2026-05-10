# Cloud Load Balancing Evaluation Report

Performance assessment of the **Cloud Server Load Balancing Model** across dynamic traffic conditions.

## Scenario Comparison Table

| Scenario | Max Queue | Max Servers | Final Throughput | Stab. Time |
| :--- | :--- | :--- | :--- | :--- |
| **Baseline** | 6.48 | 10.0 | 41.51 | 169.08 |
| **Flash Crowd** | 6.52 | 10.0 | 57.78 | 120.56 |
| **Slow Provision** | 6.61 | 10.0 | 41.26 | 175.34 |
| **High Throughput** | 1.74 | 10.0 | 41.74 | 146.07 |
| **Aggr. Scaling** | 7.14 | 10.0 | 41.47 | 285.64 |

## Key Findings

1.  **Throughput > Scaling**: Increasing server service rate ($\mu$) reduces peak queue size far more effectively than aggressive activation/shutdown logic.
2.  **Oscillation Risks**: Aggressive auto-scaling triggers system "hunting," where server counts fluctuate excessively, delaying equilibrium.
3.  **Surge Capacity**: The model handles 10x traffic surges well by increasing request processing volume without massive queue explosions.

---
*Results generated via `Cloud_Model/cloud_evaluation.py`.*
