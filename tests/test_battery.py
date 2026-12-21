
from battery_model import calculate_battery_soc

result = calculate_battery_soc(60, 120, 20, 1)

if isinstance(result, tuple):
    energy, remaining, final_soc = result

    print("----- Battery Results -----")
    print("Energy Used:", energy, "kWh")
    print("Remaining Energy:", remaining, "kWh")
    print("Final SOC:", round(final_soc, 2), "%")
else:
    print(result)
