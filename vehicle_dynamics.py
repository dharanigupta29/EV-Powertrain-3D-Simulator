
import math

from motor_characteristics import calculate_motor_characteristics


def simulate_vehicle(
    vehicle_mass,
    max_torque,
    base_rpm,
    gear_ratio,
    wheel_radius,
    gearbox_efficiency,
    target_speed_kmh,
    road_angle_deg=0,
    motor_efficiency=90
):

    # Validate inputs
    if vehicle_mass <= 0 or max_torque <= 0:
        return "Error: Mass and torque must be positive."

    if base_rpm <= 0 or gear_ratio <= 0:
        return "Error: Base RPM and gear ratio must be positive."

    if wheel_radius <= 0:
        return "Error: Wheel radius must be positive."

    if not 0 < gearbox_efficiency <= 100:
        return "Error: Gearbox efficiency must be between 0 and 100."

    if not 0 < motor_efficiency <= 100:
        return "Error: Motor efficiency must be between 0 and 100."

    if target_speed_kmh <= 0:
        return "Error: Target speed must be positive."

    if not -30 <= road_angle_deg <= 30:
        return "Error: Road angle must be between -30 and 30 degrees."

    # Vehicle parameters
    dt = 0.1
    gravity = 9.81
    rolling_coefficient = 0.01
    air_density = 1.225
    drag_coefficient = 0.29
    frontal_area = 2.2

    target_speed = target_speed_kmh / 3.6
    angle_rad = math.radians(road_angle_deg)

    speed = 0
    distance = 0
    elapsed_time = 0
    energy_used = 0

    time_data = []
    speed_data = []
    distance_data = []
    energy_data = []

    gearbox_eff = gearbox_efficiency / 100
    motor_eff = motor_efficiency / 100

    while speed < target_speed and elapsed_time < 300:

        # Calculate motor RPM
        motor_rpm = (
            speed / wheel_radius
        ) * (60 / (2 * math.pi)) * gear_ratio

        result = calculate_motor_characteristics(
            motor_rpm, max_torque, base_rpm
        )

        if not isinstance(result, tuple):
            return result

        motor_torque, motor_power = result

        # Calculate tractive force
        wheel_torque = motor_torque * gear_ratio * gearbox_eff
        tractive_force = wheel_torque / wheel_radius

        # Calculate resistance forces
        rolling_force = (
            rolling_coefficient * vehicle_mass
            * gravity * math.cos(angle_rad)
        )

        drag_force = (
            0.5 * air_density * drag_coefficient
            * frontal_area * speed ** 2
        )

        grade_force = (
            vehicle_mass * gravity * math.sin(angle_rad)
        )

        # Net force and acceleration
        net_force = (
            tractive_force - rolling_force
            - drag_force - grade_force
        )

        acceleration = net_force / vehicle_mass

        # Update speed
        new_speed = max(0, speed + acceleration * dt)

        # Average speed during this time step
        average_speed = (speed + new_speed) / 2

        # Calculate electrical power in kW
        wheel_power = tractive_force * average_speed / 1000

        motor_mechanical_power = wheel_power / gearbox_eff
        electrical_power = motor_mechanical_power / motor_eff

        # Calculate energy consumed in kWh
        energy_used += electrical_power * dt / 3600

        # Update distance and time
        distance += average_speed * dt
        speed = new_speed
        elapsed_time += dt

        # Store results
        time_data.append(elapsed_time)
        speed_data.append(speed * 3.6)
        distance_data.append(distance)
        energy_data.append(energy_used)

    if speed < target_speed:
        return "Target speed was not reached within the simulation limit."

    return time_data, speed_data, distance_data, energy_data



