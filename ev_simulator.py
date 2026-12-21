
from battery_model import calculate_battery_soc
from motor_model import calculate_motor_power
from drivetrain_model import calculate_drivetrain
from inverter_model import calculate_inverter_power


def get_positive_input(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Enter a value greater than zero.")
            else:
                return value

        except ValueError:
            print("Invalid input. Enter a number.")


def get_percentage_input(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0 or value > 100:
                print("Enter a value between 0 and 100.")
            else:
                return value

        except ValueError:
            print("Invalid input. Enter a number.")


print("\n======================================")
print("       EV POWERTRAIN SIMULATOR")
print("======================================")

# Battery inputs
print("\n----- BATTERY INPUTS -----")

capacity = get_positive_input("Battery capacity (kWh): ")
initial_soc = get_percentage_input("Initial battery SOC (%): ")
simulation_time = get_positive_input("Simulation time (hours): ")

# Motor inputs
print("\n----- MOTOR INPUTS -----")

torque = get_positive_input("Motor torque (Nm): ")
rpm = get_positive_input("Motor RPM: ")
motor_efficiency = get_percentage_input("Motor efficiency (%): ")

# Inverter inputs
print("\n----- INVERTER INPUTS -----")

inverter_efficiency = get_percentage_input(
    "Inverter efficiency (%): "
)

# Drivetrain inputs
print("\n----- DRIVETRAIN INPUTS -----")

gear_ratio = get_positive_input("Gear ratio: ")
wheel_radius = get_positive_input("Wheel radius (m): ")
gearbox_efficiency = get_percentage_input(
    "Gearbox efficiency (%): "
)

# Motor calculation
motor_result = calculate_motor_power(
    torque, rpm, motor_efficiency
)

if not isinstance(motor_result, tuple):
    print("\n", motor_result)

else:

    angular_velocity, mechanical, motor_electrical, motor_losses = motor_result

    # Inverter calculation
    inverter_dc = motor_electrical / (
        inverter_efficiency / 100
    )

    inverter_result = calculate_inverter_power(
        inverter_dc, inverter_efficiency
    )

    # Battery calculation
    battery_result = calculate_battery_soc(
        capacity,
        initial_soc,
        inverter_dc,
        simulation_time
    )

    # Drivetrain calculation
    drivetrain_result = calculate_drivetrain(
        rpm,
        torque,
        gear_ratio,
        wheel_radius,
        gearbox_efficiency
    )

    if not isinstance(battery_result, tuple):
        print("\n", battery_result)

    elif not isinstance(drivetrain_result, tuple):
        print("\n", drivetrain_result)

    else:

        ac_power, inverter_losses = inverter_result

        energy, remaining, final_soc = battery_result

        wheel_rpm, wheel_torque, speed = drivetrain_result

        print("\n======================================")
        print("          SIMULATION RESULTS")
        print("======================================")

        print("\n----- BATTERY -----")
        print("Energy Used:", round(energy, 3), "kWh")
        print("Remaining Energy:", round(remaining, 3), "kWh")
        print("Final SOC:", round(final_soc, 2), "%")

        print("\n----- INVERTER -----")
        print("DC Input Power:", round(inverter_dc, 2), "kW")
        print("AC Output Power:", round(ac_power, 2), "kW")
        print("Inverter Losses:", round(inverter_losses, 2), "kW")

        print("\n----- MOTOR -----")
        print("Mechanical Power:", round(mechanical, 2), "kW")
        print("Electrical Power:", round(motor_electrical, 2), "kW")
        print("Motor Losses:", round(motor_losses, 2), "kW")

        print("\n----- DRIVETRAIN -----")
        print("Wheel RPM:", round(wheel_rpm, 2))
        print("Wheel Torque:", round(wheel_torque, 2), "Nm")
        print("Vehicle Speed:", round(speed, 2), "km/h")

        print("\n======================================")
        print("         SIMULATION COMPLETED")
        print("======================================")
