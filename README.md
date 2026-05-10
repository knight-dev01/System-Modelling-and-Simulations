# Computer Science Simulation Project

This project contains mathematical models and simulations for Computer Virus Propagation (SIQR) and Cloud Server Load Balancing.

## Project Structure

- **`SIQR_Model/`**: Simulations for computer virus propagation.
  - `siqr_simulation.py`: Baseline simulation with parameter variation support.
  - `siqr_evaluation.py`: Experimental script for scenario analysis.
  - `outputs/`: Contains all generated plots and CSV reports for the SIQR model.

- **`SEIQR_Model/`**: Advanced SEIQR simulations for computer virus propagation.
  - `seiqr_simulation.py`: Simulation script with SEIQR dynamics and scenario analysis.
  - `seiqr_report.md`: Comprehensive report with mathematical formulations and definitions.
  - `outputs/`: Generated plots for the SEIQR model.

- **`Cloud_Model/`**: Simulations for server load balancing.
  - `cloud_load_balancing.py`: Baseline simulation of user/queue/server dynamics.
  - `cloud_evaluation.py`: Experimental script for cloud scaling scenarios.
  - `outputs/`: Contains all generated plots and CSV reports for the Cloud model.

- **`simulation variables.txt`**: The original source document containing model equations and baseline parameters.

## Getting Started

1.  **Environment**: Use the provided `.venv` virtual environment to run scripts.
2.  **Execution**: 
    - Run SIQR evaluation: `.\.venv\Scripts\python.exe SIQR_Model/siqr_evaluation.py`
    - Run Cloud evaluation: `.\.venv\Scripts\python.exe Cloud_Model/cloud_evaluation.py`
3.  **Results**: Check the respective `outputs/` folders for visual and data results.

## Simulation Results

### 1. SIQR Model (Computer Virus Propagation)
#### Baseline Simulation
![SIQR Simulation Plot](SIQR_Model/outputs/siqr_simulation_plot.png)

#### Scenario Comparison
![SIQR Scenario Comparison](SIQR_Model/outputs/siqr_scenario_comparison.png)

### 2. SEIQR Model (Advanced Virus Propagation)
#### Standard Scenario
![SEIQR Standard Scenario](SEIQR_Model/outputs/standard_scenario.png)

#### High Infection Scenario
![SEIQR High Infection Scenario](SEIQR_Model/outputs/high_infection_scenario.png)

### 3. Cloud Load Balancing Model
#### Baseline Server Load Dynamics
![Cloud Load Balancing Plot](Cloud_Model/outputs/cloud_load_balancing_plot.png)

#### Scaling Scenario Comparison
![Cloud Scenario Comparison](Cloud_Model/outputs/cloud_scenario_comparison.png)
