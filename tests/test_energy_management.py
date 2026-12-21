
from ev_energy_management import calculate_ev_energy_management

result = calculate_ev_energy_management(
    battery_capacity=60,
    initial_soc=80,
    driving_energy=2,
    vehicle_mass=1500,
    initial_speed=60,
    final_speed=0,
    recovery_efficiency=70
)

if isinstance(result, tuple):

    initial, consumed, recovered, final, soc = result

    print("===== EV ENERGY MANAGEMENT =====")

    print("Initial Battery Energy:", round(initial, 4), "kWh")
    print("Driving Energy Consumed:", round(consumed, 4), "kWh")
    print("Regenerative Energy Recovered:", round(recovered, 4), "kWh")
    print("Final Battery Energy:", round(final, 4), "kWh")
    print("Final Battery SOC:", round(soc, 3), "%")

else:
    print(result)
