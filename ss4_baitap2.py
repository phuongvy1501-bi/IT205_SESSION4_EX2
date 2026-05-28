total_revenue = 0
target_days = 0

for day in range(1, 8):
    revenue = int(input(f"Enter revenue for Day {day}: "))

    total_revenue += revenue

    if revenue >= 5000000:
        target_days += 1

average_revenue = total_revenue / 7

print("\n--- RIKKEI STORE WEEKLY REVENUE REPORT ---")
print(f"Total weekly revenue: {total_revenue:.0f} VND")
print(f"Average daily revenue: {average_revenue:.0f} VND")
print(f"Days reaching target revenue (≥ 5,000,000 VND): {target_days} days")