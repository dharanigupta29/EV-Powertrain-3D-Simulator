
import math

def calculate_drivetrain(motor_rpm, motor_torque,
                         gear_ratio, wheel_radius,
                         gearbox_efficiency):

    # Validate inputs
    if motor_rpm < 0 or motor_torque < 0:
        return "Error: RPM and torque cannot be negative."

    if gear_ratio <= 0 or wheel_radius <= 0:
        return "Error: Gear ratio and wheel radius must be positive."

    if gearbox_efficiency <= 0 or gearbox_efficiency > 100:
        return "Error: Efficiency must be between 0 and 100."

    # Calculate wheel RPM
    wheel_rpm = motor_rpm / gear_ratio

    # Calculate wheel torque
    efficiency = gearbox_efficiency / 100
    wheel_torque = motor_torque * gear_ratio * efficiency

    # Calculate vehicle speed
    angular_velocity = (2 * math.pi * wheel_rpm) / 60
    speed_ms = angular_velocity * wheel_radius
    speed_kmh = speed_ms * 3.6

    return wheel_rpm, wheel_torque, speed_kmh
