
from inverter_model import calculate_inverter_power

print("===== EV INVERTER MODEL =====")

dc_power = 52.36
efficiency = 97

result = calculate_inverter_power(dc_power, efficiency)

if isinstance(result, tuple):

    ac_power, losses = result

    print("DC Input Power:", dc_power, "kW")
    print("Inverter Efficiency:", efficiency, "%")
    print("AC Output Power:", round(ac_power, 2), "kW")
    print("Inverter Power Losses:", round(losses, 2), "kW")

else:
    print(result)
