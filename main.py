
from battery_model import calculate_battery_soc
from motor_model import calculate_motor_power
from drivetrain_model import calculate_drivetrain


# Function to accept positive numbers
def get_positive_input(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Please enter a value greater than zero.")
            else:
                return value

        except ValueError:
            print("Invalid input! Please enter a number.")


# Function to accept percentages
def get_percentage_input(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0 or value > 100:
                print("Please enter a value greater than 0 and up to 100.")
            else:
                return value

        except ValueError:
            print("Invalid input! Please enter a number.")


print("===== EV POWERTRAIN SIMULATOR =====")


# BATTERY INPUTS
print("\n----- BATTERY INPUTS -----")

capacity = get_positive_input("Enter battery capacity (kWh): ")
initial_soc = get_percentage_input("Enter initial battery SOC (%): ")
time = get_positive_input("Enter simulation time (hours): ")


# MOTOR INPUTS
print("\n----- MOTOR INPUTS -----")

motor_torque = get_positive_input("Enter motor torque (Nm): ")
motor_rpm = get_positive_input("Enter motor RPM: ")
motor_efficiency = get_percentage_input("Enter motor efficiency (%): ")


# DRIVETRAIN INPUTS
print("\n----- DRIVETRAIN INPUTS -----")

gear_ratio = get_positive_input("Enter gear ratio: ")
wheel_radius = get_positive_input("Enter wheel radius (m): ")
gearbox_efficiency = get_percentage_input("Enter gearbox efficiency (%): ")


# MOTOR CALCULATION
motor_result = calculate_motor_power(
    motor_torque,
    motor_rpm,
    motor_efficiency
)


# BATTERY CALCULATION
if isinstance(motor_result, tuple):

    angular_velocity, mechanical, electrical, losses = motor_result

    # Connect motor electrical power to battery
    battery_power = electrical

    battery_result = calculate_battery_soc(
        capacity,
        initial_soc,
        battery_power,
        time
    )

else:
    battery_result = motor_result


# DRIVETRAIN CALCULATION
drivetrain_result = calculate_drivetrain(
    motor_rpm,
    motor_torque,
    gear_ratio,
    wheel_radius,
    gearbox_efficiency
)


# DISPLAY RESULTS
if not isinstance(battery_result, tuple):
    print("\n", battery_result)

elif not isinstance(drivetrain_result, tuple):
    print("\n", drivetrain_result)

else:

    energy, remaining, final_soc = battery_result

    wheel_rpm, wheel_torque, speed = drivetrain_result

    print("\n----- BATTERY RESULTS -----")
    print("Energy Used:", round(energy, 2), "kWh")
    print("Remaining Energy:", round(remaining, 2), "kWh")
    print("Final SOC:", round(final_soc, 2), "%")

    print("\n----- MOTOR RESULTS -----")
    print("Mechanical Power:", round(mechanical, 2), "kW")
    print("Electrical Power:", round(electrical, 2), "kW")
    print("Motor Losses:", round(losses, 2), "kW")

    print("\n----- DRIVETRAIN RESULTS -----")
    print("Wheel RPM:", round(wheel_rpm, 2))
    print("Wheel Torque:", round(wheel_torque, 2), "Nm")
    print("Vehicle Speed:", round(speed, 2), "km/h")


