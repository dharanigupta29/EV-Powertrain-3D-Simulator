
import matplotlib.pyplot as plt

from vehicle_dynamics import simulate_vehicle

# EV parameters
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

    # Calculate acceleration
    acceleration_data = []

    for i in range(len(speed_data)):
        if i == 0:
            acceleration_data.append(speed_data[i] / 3.6 / 0.1)
        else:
            acceleration = (
                (speed_data[i] - speed_data[i - 1]) / 3.6
            ) / 0.1

            acceleration_data.append(acceleration)

    # Graph 1: Speed vs Time
    plt.figure(figsize=(8, 5))
    plt.plot(time_data, speed_data)
    plt.title("EV Speed vs Time")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Speed (km/h)")
    plt.grid(True)
    plt.show()

    # Graph 2: Distance vs Time
    plt.figure(figsize=(8, 5))
    plt.plot(time_data, distance_data)
    plt.title("EV Distance vs Time")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Distance (meters)")
    plt.grid(True)
    plt.show()

    # Graph 3: Acceleration vs Time
    plt.figure(figsize=(8, 5))
    plt.plot(time_data, acceleration_data)
    plt.title("EV Acceleration vs Time")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Acceleration (m/s²)")
    plt.grid(True)
    plt.show()

else:
    print(result)
