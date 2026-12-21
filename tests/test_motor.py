
from motor_model import calculate_motor_power

result = calculate_motor_power(150, 3000, 90)

if isinstance(result, tuple):
    angular_velocity, mechanical, electrical, losses = result

    print("----- Motor Results -----")
    print("Angular Velocity:", round(angular_velocity, 2), "rad/s")
    print("Mechanical Power:", round(mechanical, 2), "kW")
    print("Electrical Input Power:", round(electrical, 2), "kW")
    print("Motor Losses:", round(losses, 2), "kW")
else:
    print(result)
