import math

from vehicle_dynamics import simulate_vehicle
from motor_characteristics import calculate_motor_characteristics


def simulate_drive_cycle(
    vehicle_mass,
    max_torque,
    base_rpm,
    gear_ratio,
    wheel_radius,
    gearbox_efficiency,
    target_speed_kmh,
    motor_efficiency,
    cruise_duration,
    braking_duration,
    recovery_efficiency,
    road_angle_deg=0
):
    if cruise_duration <= 0 or braking_duration <= 0:
        return "Cruising and braking durations must be positive."

    if not 0 <= recovery_efficiency <= 100:
        return "Recovery efficiency must be between 0 and 100."

    dt = 0.1

    # PHASE 1: ACCELERATION
    result = simulate_vehicle(
        vehicle_mass=vehicle_mass,
        max_torque=max_torque,
        base_rpm=base_rpm,
        gear_ratio=gear_ratio,
        wheel_radius=wheel_radius,
        gearbox_efficiency=gearbox_efficiency,
        target_speed_kmh=target_speed_kmh,
        road_angle_deg=road_angle_deg,
        motor_efficiency=motor_efficiency
    )

    if not isinstance(result, tuple):
        return result

    time_data, speed_data, distance_data, energy_data = result

    acceleration_time = time_data[-1]
    current_time = time_data[-1]
    current_distance = distance_data[-1]
    current_energy = energy_data[-1]

    speed_ms = speed_data[-1] / 3.6

    # PHASE 2: CRUISING
    cruise_steps = int(round(cruise_duration / dt))

    angle_rad = math.radians(road_angle_deg)

    gravity = 9.81
    rolling_coefficient = 0.01
    air_density = 1.225
    drag_coefficient = 0.29
    frontal_area = 2.2

    rolling_force = (
        rolling_coefficient * vehicle_mass
        * gravity * math.cos(angle_rad)
    )

    drag_force = (
        0.5 * air_density * drag_coefficient
        * frontal_area * speed_ms ** 2
    )

    grade_force = (
        vehicle_mass * gravity * math.sin(angle_rad)
    )

    required_force = (
        rolling_force + drag_force + grade_force
    )

    gearbox_eff = gearbox_efficiency / 100
    motor_eff = motor_efficiency / 100

    motor_rpm = (
        speed_ms / wheel_radius
    ) * (60 / (2 * math.pi)) * gear_ratio

    motor_torque_available, _ = calculate_motor_characteristics(
        motor_rpm,
        max_torque,
        base_rpm
    )

    required_motor_torque = (
        max(0, required_force)
        * wheel_radius
        / (gear_ratio * gearbox_eff)
    )

    if required_motor_torque > motor_torque_available:
        return (
            "Motor cannot maintain the selected cruising speed "
            "under these conditions."
        )

    wheel_power = max(0, required_force) * speed_ms / 1000

    motor_mechanical_power = wheel_power / gearbox_eff

    motor_electrical_power = motor_mechanical_power / motor_eff

    cruise_energy = (
        motor_electrical_power * cruise_duration / 3600
    )

    for _ in range(cruise_steps):

        current_time += dt

        current_distance += speed_ms * dt

        current_energy += motor_electrical_power * dt / 3600

        time_data.append(current_time)
        speed_data.append(speed_ms * 3.6)
        distance_data.append(current_distance)
        energy_data.append(current_energy)

    # PHASE 3: REGENERATIVE BRAKING
    braking_steps = max(1, int(round(braking_duration / dt)))

    initial_braking_speed = speed_ms

    kinetic_energy = (
        0.5 * vehicle_mass * initial_braking_speed ** 2
    )

    recovered_energy = (
        kinetic_energy * recovery_efficiency / 100
    ) / 3600000

    for i in range(1, braking_steps + 1):

        fraction = i / braking_steps

        new_speed = initial_braking_speed * (1 - fraction)

        average_speed = (speed_ms + new_speed) / 2

        current_distance += average_speed * dt

        current_time += dt

        speed_ms = new_speed

        time_data.append(current_time)
        speed_data.append(speed_ms * 3.6)
        distance_data.append(current_distance)
        energy_data.append(current_energy)

    # FINAL ENERGY
    total_energy_consumed = current_energy

    net_energy = max(
        0,
        total_energy_consumed - recovered_energy
    )

    return {
        "time": time_data,
        "speed": speed_data,
        "distance": distance_data,
        "energy": energy_data,
        "recovered_energy": recovered_energy,
        "cruise_energy": cruise_energy,
        "acceleration_time": acceleration_time,
        "total_energy": total_energy_consumed,
        "net_energy": net_energy,
        "total_distance": current_distance
    }

