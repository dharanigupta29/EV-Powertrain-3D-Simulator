
from regenerative_braking import calculate_regenerative_braking

result = calculate_regenerative_braking(
    vehicle_mass=1500,
    initial_speed_kmh=60,
    final_speed_kmh=0,
    recovery_efficiency=70
)

if isinstance(result, tuple):

    braking, recovered, lost = result

    print("===== REGENERATIVE BRAKING RESULTS =====")

    print("Energy Released:",
          round(braking, 4), "kWh")

    print("Energy Recovered:",
          round(recovered, 4), "kWh")

    print("Energy Lost:",
          round(lost, 4), "kWh")

else:
    print(result)
