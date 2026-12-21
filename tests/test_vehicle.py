
from vehicle_dynamics import simulate_vehicle

# Battery details
battery_capacity = 60
initial_soc = 80

# Run EV simulation
result = simulate_vehicle(
    vehicle_mass=1500,
    max_torque=250,
    base_rpm=3000,
    gear_ratio=9,
    wheel_radius=0.3,
    gearbox_efficiency=95,
    target_speed_kmh=60,
    road_angle_deg=0,
    motor_efficiency=90
)

if isinstance(result, tuple):

    time_data, speed_data, distance_data, energy_data = result

    # Final simulation results
    energy_used = energy_data[-1]
    distance_km = distance_data[-1] / 1000

    remaining_energy = (
        battery_capacity * initial_soc / 100
    ) - energy_used

    final_soc = (
        remaining_energy / battery_capacity
    ) * 100

    if distance_km > 0:
        consumption = energy_used / distance_km
    else:
        consumption = 0

    print("===== EV ENERGY CONSUMPTION ANALYSIS =====")

    print("\n----- VEHICLE RESULTS -----")
    print("Target Speed: 60 km/h")
    print("Time Taken:", round(time_data[-1], 2), "seconds")
    print("Distance Travelled:", round(distance_data[-1], 2), "meters")

    print("\n----- ENERGY RESULTS -----")
    print("Energy Consumed:", round(energy_used, 5), "kWh")
    print("Energy Consumption:", round(consumption, 3), "kWh/km")

    print("\n----- BATTERY RESULTS -----")
    print("Initial SOC:", initial_soc, "%")
    print("Remaining Energy:", round(remaining_energy, 4), "kWh")
    print("Final SOC:", round(final_soc, 3), "%")

else:
    print(result)


