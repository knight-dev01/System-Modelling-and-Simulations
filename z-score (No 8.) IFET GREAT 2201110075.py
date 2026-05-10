# Import math library for basic math functions
import math

# -------------------------------
# ASSUMPTIONS
# -------------------------------
# 1. Students' completion times follow a normal distribution
# 2. Mean completion time (mu) = 50 seconds
# 3. Standard deviation (sigma) = 5 seconds
# 4. Intervals:
#    - "< 30 seconds" means strictly less than 30
#    - "30–45 seconds" includes 30 and 45

mu = 50       # mean
sigma = 5     # standard deviation

# -------------------------------
# FUNCTION TO CALCULATE NORMAL CDF PROBABILITY
# -------------------------------
# Formula: P(X <= x) = 0.5 * [1 + erf((x - mu)/(sigma * sqrt(2)))]
def normal_cdf(x):
    return 0.5 * (1 + math.erf((x - mu) / (sigma * math.sqrt(2))))

# -------------------------------
# CALCULATE Z-SCORES AND PROBABILITIES
# -------------------------------

# X = 30
z_30 = (30 - mu) / sigma          
p_30 = normal_cdf(30)             

# X = 45
z_45 = (45 - mu) / sigma          
p_45 = normal_cdf(45)             

# Probability for intervals
prob_less_30 = p_30                
prob_30_45 = p_45 - p_30           

# -------------------------------
# DISPLAY RESULTS PROMINENTLY
# -------------------------------

print("\n" + "="*50)
print("STUDENT COMPLETION TIME PROBABILITIES")
print("="*50)
print(f"1. Proportion of students finishing in LESS THAN 30 seconds: {prob_less_30:.5f}")
print(f"   (Z-score for 30 seconds: {z_30:.2f})")
print("-"*50)
print(f"2. Proportion of students finishing BETWEEN 30 AND 45 seconds: {prob_30_45:.5f}")
print(f"   (Z-scores for 30 and 45 seconds: {z_30:.2f}, {z_45:.2f})")
print("="*50 + "\n")