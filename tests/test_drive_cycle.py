
from drive_cycle import simulate_drive_cycle

result = simulate_drive_cycle(
    vehicle_mass=1500,
    max_torque=250,
    base_rpm=3000,
    gear_ratio=9,
    wheel_radius=0.3,
    gearbox_efficiency=95,
    target_speed_kmh=60,
    motor_efficiency=90,
    cruise_duration=30,
    braking_duration=5,
    recovery_efficiency=70,
    road_angle_deg=0
)

if isinstance(result, tuple):

    (
        time_data,
        speed_data,
        distance_data,
        energy_data,
        recovered_energy,
        cruise_energy,
        acceleration_time
    ) = result

    net_energy = energy_data[-1] - recovered_energy

    print("\n===== EV DRIVE CYCLE RESULTS =====")

    print("\n----- ACCELERATION -----")
    print("Acceleration Time:",
          round(acceleration_time, 2), "seconds")

    print("\n----- CRUISING -----")
    print("Cruising Duration: 30 seconds")
    print("Cruising Energy:",
          round(cruise_energy, 5), "kWh")

    print("\n----- REGENERATIVE BRAKING -----")
    print("Recovered Energy:",
          round(recovered_energy, 5), "kWh")

    print("\n----- FINAL RESULTS -----")
    print("Total Time:",
          round(time_data[-1], 2), "seconds")

    print("Total Distance:",
          round(distance_data[-1], 2), "meters")

    print("Final Speed:",
          round(speed_data[-1], 2), "km/h")

    print("Total Motor-side Energy:",
          round(energy_data[-1], 5), "kWh")

    print("Estimated Net Energy (simplified):",
          round(net_energy, 5), "kWh")

else:
    print("Error:", result)
