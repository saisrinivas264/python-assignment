# ps1c.py
# Assignment 1 - Part C
annual_salary = float(input("Enter the starting salary: "))
total_cost = 1000000
portion_down_payment = 0.25
annual_return = 0.04
semi_annual_raise = 0.07
months = 36
monthly_return = annual_return / 12
down_payment = total_cost * portion_down_payment
low = 0
high = 10000
steps = 0

current_savings = 0
annual_salary_temp = annual_salary
monthly_salary = annual_salary_temp / 12

for month in range(1, months + 1):
    current_savings += current_savings * monthly_return
    current_savings += monthly_salary
    if month % 6 == 0:
        annual_salary_temp += annual_salary_temp * semi_annual_raise
        monthly_salary = annual_salary_temp / 12

if current_savings < down_payment:
    print("It is not possible to pay the down payment in three years.")
else:
    best_rate = 0

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        rate = mid / 10000

        current_savings = 0
        annual_salary_temp = annual_salary
        monthly_salary = annual_salary_temp / 12

        for month in range(1, months + 1):
            current_savings += current_savings * monthly_return
            current_savings += monthly_salary * rate
            if month % 6 == 0:
                annual_salary_temp += annual_salary_temp * semi_annual_raise
                monthly_salary = annual_salary_temp / 12

        if abs(current_savings - down_payment) <= 100:
            best_rate = rate
            break
        elif current_savings < down_payment:
            low = mid + 1
        else:
            high = mid - 1
    percentage = best_rate * 100

    print("Best savings rate:", format(percentage, ".2f") + "%")
    print("Steps in bisection search:", steps)
