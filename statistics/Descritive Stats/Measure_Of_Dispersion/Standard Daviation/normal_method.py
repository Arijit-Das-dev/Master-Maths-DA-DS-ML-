"""
- We use standard daviation to measure the spread of the data around the mean.
- It use std to measure how much data is concentrate around the average.
- After calculating std we measure the co-efficient variance (CV) to know the consistancy of the data.
- if cv -  

            Co-Efficient Variance
            ----------------------

            0  - 10 = very high consistancy
            10 - 20 = high consistancy
            20 - 30 = moderate consistancy
            30 - 50 = low consistancy
            50 above = very low consistancy
"""
import math

# GETTING AVERAGE
def get_average(data: list) -> float:

    total = 0
    for i in range(0, len(data)):
        total += data[i]

    avg = total/len(data)
    return avg

# GETTING STANDARD DAVIATION
def standard_daviation(data: list) -> float:
    """
        σ² = √ Σ(xᵢ - μ)² / N

        xᵢ = Each data point
        μ = Average or mean
        N = data size
        σ² = Standard Daviation
    """
    average = get_average(data=data)

    summ = 0
    N = 0
    for i in range(0, len(data)):

        N = N + 1
        summ = summ + (data[i]-average)**2

    variance = summ/N
    std = math.sqrt(variance)
    return std

def coefficient_variance(data):
    import numpy as np

    stddev = np.std(data)
    cv = stddev*100/np.mean(data)

    print("Data : ", np.sort(data))
    print("average : ", np.mean(data))
    print("standard daviation : ", np.std(data))
    print("Co-efficient variance : ", cv)

    if 0 <= cv <= 10:
        return "Very high consistancy"
    
    elif 10 < cv <= 20:
        return "High consistancy"

    elif 20 < cv <= 30:
        return "Mderate consistancy"

    elif 30 < cv <= 50:
        return "Low consistancy"

    else:
        return "Very low consistancy"
    
sales = [120, 980, 150, 760, 210, 1300, 90, 650, 180, 1100]

print(standard_daviation(data=sales))
print(coefficient_variance(data=sales))