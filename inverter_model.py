
def calculate_inverter_power(dc_input_power, inverter_efficiency):

    # Validate inputs
    if dc_input_power < 0:
        return "Error: DC input power cannot be negative."

    if inverter_efficiency <= 0 or inverter_efficiency > 100:
        return "Error: Efficiency must be between 0 and 100."

    # Calculate AC output power
    efficiency = inverter_efficiency / 100

    ac_output_power = dc_input_power * efficiency

    # Calculate inverter losses
    power_losses = dc_input_power - ac_output_power

    return ac_output_power, power_losses
