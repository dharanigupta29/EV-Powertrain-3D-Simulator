
import matplotlib.pyplot as plt

from vehicle_dynamics import simulate_vehicle

# Vehicle simulation
result = simulate_vehicle(
    vehicle_mass=1500,
    max_torque=250,
    base_rpm=3000,
    gear_ratio=9,
    wheel_radius=0.3,
    gearbox_efficiency=95,
    target_speed_kmh=60
)

if isinstance(result, tuple):

    time_data, speed_data, distance_data = result

    # Speed vs Time graph
    plt.figure(figsize=(8, 5))
    plt.plot(time_data, speed_data, label="Vehicle Speed")

    plt.title("EV Vehicle Speed vs Time")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Speed (km/h)")
    plt.grid(True)
    plt.legend()
    plt.show()

    # Distance vs Time graph
    plt.figure(figsize=(8, 5))
    plt.plot(time_data, distance_data, label="Distance Travelled")

    plt.title("EV Distance vs Time")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Distance (meters)")
    plt.grid(True)
    plt.legend()
    plt.show()

else:
    print(result)
