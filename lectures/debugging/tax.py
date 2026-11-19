"""
Calculate USA tax owed based on income (2026).

Can you find all of the bugs in this code?
    - Using print statement debugging?
    - Using the debugger?
"""

import math


# No tax is owed on this amount
STANDARD_DEDUCTION = 16100

# Tax is levied on income minus the standard deduction
TAX_BRACKETS = [
    (0.10, 12400),   # 10% tax up to $12,400
    (0.12, 50400),   # 12% tax up to $50,400
    (0.22, 105700),  # 22% tax up to $105,700
    (0.24, 201775),  # 24% tax up to $201,775
    (0.32, 256225),  # 32% tax up to $256,225
    (0.35, 640600),  # 34% tax up to $640,600
    (0.37, math.inf) # 37% tax above $640,600
]

# Returns the tax owed on the given income, to the nearest dollar
def tax_owed(income):
    tax = 0
    last_income_bracket = 0

    # Reduce taxable income by the standard deduction
    income = income - STANDARD_DEDUCTION

    for bracket in TAX_BRACKETS:
        tax += bracket[0] * min(income, bracket[1])  # Calculate tax
        income -= (bracket[1] - last_income_bracket) # Reduce income
        last_income_bracket = bracket[1]             # Move to next bracket
        if income == 0:
            break   # Stop if we run out of income

    return tax

if __name__ == '__main__':
    print(tax_owed(25000))
