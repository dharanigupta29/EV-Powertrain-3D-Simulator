
from drivetrain_model import calculate_drivetrain

result = calculate_drivetrain(3000, 150, 9, 0.3, 95)

if isinstance(result, tuple):
    wheel_rpm, wheel_torque, speed = result

    print("----- Drivetrain Results -----")
    print("Wheel RPM:", round(wheel_rpm, 2))
    print("Wheel Torque:", round(wheel_torque, 2), "Nm")
    print("Vehicle Speed:", round(speed, 2), "km/h")
else:
    print(result)
