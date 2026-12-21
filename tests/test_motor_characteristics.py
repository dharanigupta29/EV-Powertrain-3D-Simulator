
from motor_characteristics import calculate_motor_characteristics

max_torque = 250
base_rpm = 3000

test_rpms = [1000, 2000, 3000, 4000, 5000, 6000]

print("----- MOTOR TORQUE-SPEED RESULTS -----")

for rpm in test_rpms:

    result = calculate_motor_characteristics(
        rpm,
        max_torque,
        base_rpm
    )

    torque, power = result

    print("\nRPM:", rpm)
    print("Torque:", round(torque, 2), "Nm")
    print("Mechanical Power:", round(power, 2), "kW")
