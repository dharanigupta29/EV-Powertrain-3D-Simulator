
from range_estimator import estimate_range

print("===== EV DRIVING RANGE ESTIMATOR =====")

battery_capacity = float(input("Enter battery capacity (kWh): "))
initial_soc = float(input("Enter initial battery SOC (%): "))
consumption = float(input("Enter average consumption (kWh/km): "))

result = estimate_range(
    battery_capacity,
    initial_soc,
    consumption
)

if isinstance(result, tuple):

    usable_energy, driving_range = result

    print("\n----- RANGE RESULTS -----")

    print("Usable Battery Energy:",
          round(usable_energy, 2), "kWh")

    print("Estimated Driving Range:",
          round(driving_range, 2), "km")

else:
    print(result)
