
def estimate_range(battery_capacity, initial_soc, consumption):

    # Validate inputs
    if battery_capacity <= 0:
        return "Error: Battery capacity must be positive."

    if initial_soc <= 0 or initial_soc > 100:
        return "Error: SOC must be greater than 0 and up to 100."

    if consumption <= 0:
        return "Error: Energy consumption must be positive."

    # Calculate usable battery energy
    usable_energy = battery_capacity * (initial_soc / 100)

    # Calculate estimated driving range
    driving_range = usable_energy / consumption

    return usable_energy, driving_range
