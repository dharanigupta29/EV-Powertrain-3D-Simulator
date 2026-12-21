
from regenerative_braking import calculate_regenerative_braking


def calculate_ev_energy_management(
    battery_capacity,
    initial_soc,
    driving_energy,
    vehicle_mass,
    initial_speed,
    final_speed,
    recovery_efficiency
):

    # Validate battery and driving energy
    if battery_capacity <= 0:
        return "Error: Battery capacity must be positive."

    if not 0 <= initial_soc <= 100:
        return "Error: SOC must be between 0 and 100."

    if driving_energy < 0:
        return "Error: Driving energy cannot be negative."

    # Initial battery energy
    initial_energy = battery_capacity * initial_soc / 100

    # Energy remaining after driving
    energy_after_driving = initial_energy - driving_energy

    if energy_after_driving < 0:
        return "Error: Insufficient battery energy."

    # Calculate regenerative braking energy
    braking_result = calculate_regenerative_braking(
        vehicle_mass,
        initial_speed,
        final_speed,
        recovery_efficiency
    )

    if not isinstance(braking_result, tuple):
        return braking_result

    braking_energy, recovered_energy, energy_lost = braking_result

    # Final battery energy
    final_energy = energy_after_driving + recovered_energy

    # Battery capacity limit
    final_energy = min(final_energy, battery_capacity)

    # Calculate final SOC
    final_soc = (final_energy / battery_capacity) * 100

    return (
        initial_energy,
        driving_energy,
        recovered_energy,
        final_energy,
        final_soc
    )
