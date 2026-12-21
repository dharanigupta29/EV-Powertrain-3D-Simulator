
import math


def calculate_motor_characteristics(
    rpm,
    max_torque,
    base_rpm
):

    # Validate inputs
    if rpm < 0:
        return "Error: RPM cannot be negative."

    if max_torque <= 0 or base_rpm <= 0:
        return "Error: Torque and base RPM must be positive."

    # Calculate maximum motor power
    base_angular_velocity = (2 * math.pi * base_rpm) / 60

    max_power = max_torque * base_angular_velocity

    # Constant torque region
    if rpm <= base_rpm:
        torque = max_torque

    # Constant power region
    else:
        angular_velocity = (2 * math.pi * rpm) / 60
        torque = max_power / angular_velocity

    # Calculate actual mechanical power
    angular_velocity = (2 * math.pi * rpm) / 60

    mechanical_power = torque * angular_velocity

    return torque, mechanical_power / 1000
