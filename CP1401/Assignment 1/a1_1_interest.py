"""
CP1401 2025 TR3 Assignment 1
Program 1 - Simple Interest Calculator
Name: Shehzad Rashid Chowdhury
Date started: 23/10/2025

Pseudocode:
display "Simple Interest Calculator"
get starting_balance
get time_period
set INTEREST_RATE = 0.064
calculate total_interest = starting_balance * INTEREST_RATE * time_period
calculate future_balance = starting_balance + total_interest
display results in formatted upto 2 decimal places:
display "Based on {time_period} time periods at 6.4% per period"
display "Total interest = $"
display "Future balance = $"

"""

INTEREST_RATE = 0.064

print("Simple Interest Calculator")
starting_balance = float(input("Starting balance: "))
time_period = float(input("Time period: "))

total_interest = starting_balance * INTEREST_RATE * time_period
future_balance = starting_balance + total_interest

print(f"Based on {time_period} time periods at 6.4% per period")
print(f"Total interest = $ {total_interest:.2f}")
print(f"Future balance = $ {future_balance:.2f}")