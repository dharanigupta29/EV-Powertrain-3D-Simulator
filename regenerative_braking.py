
def calculate_regenerative_braking(
    vehicle_mass,
    initial_speed_kmh,
    final_speed_kmh,
    recovery_efficiency
):

    # Validate inputs
    if vehicle_mass <= 0:
        return "Error: Vehicle mass must be positive."

    if initial_speed_kmh < 0 or final_speed_kmh < 0:
        return "Error: Speed cannot be negative."

    if final_speed_kmh > initial_speed_kmh:
        return "Error: Final speed cannot exceed initial speed."

    if recovery_efficiency < 0 or recovery_efficiency > 100:
        return "Error: Efficiency must be between 0 and 100."

    # Convert speed from km/h to m/s
    initial_speed = initial_speed_kmh / 3.6
    final_speed = final_speed_kmh / 3.6

    # Calculate kinetic energy
    initial_energy = 0.5 * vehicle_mass * initial_speed ** 2
    final_energy = 0.5 * vehicle_mass * final_speed ** 2

    # Energy released during braking
    braking_energy = initial_energy - final_energy

    # Calculate recovered energy
    recovered_energy = braking_energy * recovery_efficiency / 100

    # Calculate energy lost
    energy_lost = braking_energy - recovered_energy

    # Convert Joules to kWh
    braking_energy_kwh = braking_energy / 3600000
    recovered_energy_kwh = recovered_energy / 3600000
    energy_lost_kwh = energy_lost / 3600000

    return (
        braking_energy_kwh,
        recovered_energy_kwh,
        energy_lost_kwh
    )
