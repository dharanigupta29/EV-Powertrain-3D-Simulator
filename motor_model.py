

import math

def calculate_motor_power(torque, rpm, efficiency):

    # Validate inputs
    if torque < 0 or rpm < 0:
        return "Error: Torque and RPM cannot be negative."

    if efficiency <= 0 or efficiency > 100:
        return "Error: Efficiency must be between 0 and 100."

    # Calculate angular velocity
    angular_velocity = (2 * math.pi * rpm) / 60

    # Calculate mechanical power
    mechanical_power = torque * angular_velocity
    mechanical_power_kw = mechanical_power / 1000

    # Calculate electrical input power
    efficiency_decimal = efficiency / 100
    electrical_power = mechanical_power_kw / efficiency_decimal

    # Calculate motor losses
    losses = electrical_power - mechanical_power_kw

    return angular_velocity, mechanical_power_kw, electrical_power, losses
