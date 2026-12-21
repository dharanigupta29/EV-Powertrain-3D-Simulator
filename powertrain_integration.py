
from battery_model import calculate_battery_soc
from motor_model import calculate_motor_power
from drivetrain_model import calculate_drivetrain
from inverter_model import calculate_inverter_power


# ===== EV INPUT PARAMETERS =====

battery_capacity = 60
initial_soc = 80
simulation_time = 0.5

motor_torque = 150
motor_rpm = 3000
motor_efficiency = 90

inverter_efficiency = 97

gear_ratio = 9
wheel_radius = 0.3
gearbox_efficiency = 95


# ===== MOTOR CALCULATION =====

motor_result = calculate_motor_power(
    motor_torque,
    motor_rpm,
    motor_efficiency
)

if isinstance(motor_result, tuple):

    angular_velocity, mechanical_power, motor_electrical_power, motor_losses = motor_result

    # Motor electrical power is the inverter's AC output
    inverter_dc_input = (
        motor_electrical_power / (inverter_efficiency / 100)
    )

    # Calculate inverter output and losses
    inverter_result = calculate_inverter_power(
        inverter_dc_input,
        inverter_efficiency
    )

    if isinstance(inverter_result, tuple):

        inverter_ac_output, inverter_losses = inverter_result

        # Battery supplies inverter DC input power
        battery_result = calculate_battery_soc(
            battery_capacity,
            initial_soc,
            inverter_dc_input,
            simulation_time
        )

        # Calculate drivetrain
        drivetrain_result = calculate_drivetrain(
            motor_rpm,
            motor_torque,
            gear_ratio,
            wheel_radius,
            gearbox_efficiency
        )

        if isinstance(battery_result, tuple) and isinstance(drivetrain_result, tuple):

            energy_used, remaining_energy, final_soc = battery_result

            wheel_rpm, wheel_torque, vehicle_speed = drivetrain_result

            print("===== INTEGRATED EV POWERTRAIN SIMULATOR =====")

            print("\n----- BATTERY RESULTS -----")
            print("Initial SOC:", initial_soc, "%")
            print("Energy Used:", round(energy_used, 3), "kWh")
            print("Remaining Energy:", round(remaining_energy, 3), "kWh")
            print("Final SOC:", round(final_soc, 3), "%")

            print("\n----- INVERTER RESULTS -----")
            print("DC Input Power:", round(inverter_dc_input, 2), "kW")
            print("AC Output Power:", round(inverter_ac_output, 2), "kW")
            print("Inverter Losses:", round(inverter_losses, 2), "kW")

            print("\n----- MOTOR RESULTS -----")
            print("Mechanical Power:", round(mechanical_power, 2), "kW")
            print("Electrical Power:", round(motor_electrical_power, 2), "kW")
            print("Motor Losses:", round(motor_losses, 2), "kW")

            print("\n----- DRIVETRAIN RESULTS -----")
            print("Wheel RPM:", round(wheel_rpm, 2))
            print("Wheel Torque:", round(wheel_torque, 2), "Nm")
            print("Vehicle Speed:", round(vehicle_speed, 2), "km/h")

        else:
            print(battery_result if not isinstance(battery_result, tuple) else drivetrain_result)

    else:
        print(inverter_result)

else:
    print(motor_result)
