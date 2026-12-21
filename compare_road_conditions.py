
from vehicle_dynamics import simulate_vehicle

# Common EV parameters
vehicle_mass = 1500
max_torque = 250
base_rpm = 3000
gear_ratio = 9
wheel_radius = 0.3
gearbox_efficiency = 95
target_speed = 60
motor_efficiency = 90

# Battery parameters
battery_capacity = 60
initial_soc = 80

# Different road conditions
road_conditions = {
    "Flat Road": 0,
    "Uphill Road": 5,
    "Downhill Road": -5
}

print("===== EV ROAD CONDITION COMPARISON =====")

for condition, angle in road_conditions.items():

    result = simulate_vehicle(
        vehicle_mass=vehicle_mass,
        max_torque=max_torque,
        base_rpm=base_rpm,
        gear_ratio=gear_ratio,
        wheel_radius=wheel_radius,
        gearbox_efficiency=gearbox_efficiency,
        target_speed_kmh=target_speed,
        road_angle_deg=angle,
        motor_efficiency=motor_efficiency
    )

    if isinstance(result, tuple):

        time_data, speed_data, distance_data, energy_data = result

        energy_used = energy_data[-1]

        remaining_energy = (
            battery_capacity * initial_soc / 100
        ) - energy_used

        final_soc = (
            remaining_energy / battery_capacity
        ) * 100

        print("\n", condition)
        print("------------------------------")
        print("Road Angle:", angle, "degrees")
        print("Time Taken:", round(time_data[-1], 2), "seconds")
        print("Distance:", round(distance_data[-1], 2), "meters")
        print("Energy Used:", round(energy_used, 5), "kWh")
        print("Final Battery SOC:", round(final_soc, 3), "%")

    else:
        print(condition, ":", result)
