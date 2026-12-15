"""
Use case of RANGE :

- We use range to know the difference between max and min value [max - min]
- Used plot - histogram
"""

temparature = [22, 22, 25, 34, 43, 21, 45]

max_temp = max(temparature)
min_temp = min(temparature)

print("Maximum temparature : ",max_temp)
print("Minimum temparature : ", min_temp)

# difference between max and min temp
difference = max_temp - min_temp    # range
print("\nDifference between max temparature and min temparature : ", difference, "\n")