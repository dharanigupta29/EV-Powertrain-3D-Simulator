
def calculate_battery_soc(capacity, initial_soc, power, time):

    # Validate inputs
    if capacity <= 0:
        return "Error: Battery capacity must be greater than zero."

    if initial_soc < 0 or initial_soc > 100:
        return "Error: SOC must be between 0 and 100."

    if power < 0 or time < 0:
        return "Error: Power and time cannot be negative."

    # Calculate available battery energy
    available_energy = capacity * (initial_soc / 100)

    # Calculate energy consumed
    energy_used = power * time

    # Check battery energy availability
    if energy_used > available_energy:
        return "Warning: Insufficient battery energy."

    # Calculate remaining energy and SOC
    remaining_energy = available_energy - energy_used
    final_soc = (remaining_energy / capacity) * 100

    return energy_used, remaining_energy, final_soc

