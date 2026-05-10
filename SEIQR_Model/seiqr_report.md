# SEIQR Model and Stochastic Processes Report

## Part 1: SEIQR Model Formulation

### (a) System of Equations
The virus propagation in a network of 1,030 computers is modeled using a five-compartment SEIQR model:
- **S (Susceptible)**: Computers at risk of infection.
- **E (Exposed)**: Computers that have received the virus but are not yet active/spreading.
- **I (Infected)**: Computers actively spreading the virus.
- **Q (Quarantined)**: Infected computers that have been isolated.
- **R (Recovered)**: Computers that have been cleaned, patched, and are now immune.

The dynamics are described by the following system of ordinary differential equations (ODEs):

$$ \frac{dS}{dt} = -\beta \frac{S I}{N} $$
$$ \frac{dE}{dt} = \beta \frac{S I}{N} - \sigma E $$
$$ \frac{dI}{dt} = \sigma E - (\gamma + \delta) I $$
$$ \frac{dQ}{dt} = \delta I - \rho Q $$
$$ \frac{dR}{dt} = \gamma I + \rho Q $$

Where:
- $N = S + E + I + Q + R = 1030$
- $\beta$: Infection rate (0.3 per day)
- $\sigma$: Rate of activation for exposed computers (0.2 per day)
- $\gamma$: Rate of direct cleaning for infected computers (0.4 per day)
- $\delta$: Rate of quarantine for infected computers (0.1 per day)
- $\rho$: Rate of cleaning for quarantined computers (0.05 per day)

---

## Part 2: Simulation Interpretations

Based on the simulations performed in `SEIQR_Model/seiqr_simulation.py`:

### Scenario 1: Standard Parameters ($\beta = 0.3$)
In this scenario, the infection spreads moderately. The number of **Exposed (E)** computers peaks early, followed by a peak in **Infected (I)** computers. Because the cleaning rate ($\gamma = 0.4$) and quarantine rate ($\delta = 0.1$) combined (0.5) are higher than the infection rate ($\beta = 0.3$), the virus does not overwhelm the network. The system reaches a steady state where most computers move to the **Recovered (R)** state over time, and the infection dies out.

### Scenario 2: High Infection Rate ($\beta = 0.6$)
When the infection rate is doubled, the virus spreads much more rapidly. The peak number of infected computers is significantly higher and occurs much sooner. The **Quarantine (Q)** compartment also sees a higher peak, as more computers are being isolated simultaneously. Despite the high spread, the recovery mechanisms eventually stabilize the network, but a much larger portion of the population is infected in a shorter duration, which could stress the network's maintenance resources.

---

## Part 3: Definitions

### (a) A Stochastic Process
A stochastic process is a collection of random variables $\{X_t, t \in T\}$ defined on a common probability space, where $T$ is an index set (usually representing time). It represents the evolution of a system over time according to probabilistic laws.

### (b) State Space S
The state space $S$ is the set of all possible values that the random variables $X_t$ can take. For example, in our virus model, the state space is the set of possible counts for each compartment $[0, N]$.

### (c) Index Parameter T
The index parameter $T$ is the set over which the process is indexed. If $T$ is a set of integers (e.g., $\{0, 1, 2, \dots\}$), the process is discrete-time. If $T$ is an interval (e.g., $[0, \infty)$), the process is continuous-time.

---

## Part 4: Mathematical Notations

### (a) Markov Processes
A stochastic process $\{X_t, t \in T\}$ is a Markov process if the conditional probability distribution of future states depends only upon the current state:
$$ P(X_{t+h} = x | X_s = x_s, s \le t) = P(X_{t+h} = x | X_t = x_t) $$

### (b) Process with Stationary Independent Increments
A process $\{X_t\}$ has:
- **Independent Increments**: If for any $t_1 < t_2 < \dots < t_n$, the increments $(X_{t_2} - X_{t_1}), (X_{t_3} - X_{t_2}), \dots, (X_{t_n} - X_{t_{n-1}})$ are independent.
- **Stationary Increments**: If the distribution of $(X_{t+h} - X_t)$ depends only on the time interval $h$, not on the start time $t$.

### (c) Martingales
A stochastic process $\{X_n, n \ge 0\}$ is a martingale if for all $n$:
1. $E[|X_n|] < \infty$
2. $E[X_{n+1} | X_0, X_1, \dots, X_n] = X_n$
This implies that the "fair" expectation of the next value is the current value.

### (d) Birth and Death Processes
A Birth and Death process is a continuous-time Markov process with state space $\{0, 1, 2, \dots\}$ where transitions are only allowed between $n \to n+1$ (birth) and $n \to n-1$ (death).
- Transition rate $n \to n+1$: $\lambda_n$ (birth rate)
- Transition rate $n \to n-1$: $\mu_n$ (death rate)
The transition rates determine the probability $P_{ij}(t)$ of moving between states.
