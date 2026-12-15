"""
- IQR is a method which is used to identify the spread of the middle 50 % of the data.
- Used to detect outliers
"""

def iqr(data):

    Q1 = None
    Q2 = None
    Q3 = None