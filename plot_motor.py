
import matplotlib.pyplot as plt

from motor_characteristics import calculate_motor_characteristics

# Motor specifications
max_torque = 250
base_rpm = 3000

# Generate RPM values
rpms = list(range(0, 7001, 100))

torques = []
powers = []

# Calculate torque and power
for rpm in rpms:

    torque, power = calculate_motor_characteristics(
        rpm,
        max_torque,
        base_rpm
    )

    torques.append(torque)
    powers.append(power)


# Graph 1: Torque vs RPM
plt.figure(figsize=(8, 5))

plt.plot(rpms, torques, label="Motor Torque")

plt.axvline(
    x=base_rpm,
    linestyle="--",
    label="Base RPM"
)

plt.title("EV Motor Torque vs RPM")
plt.xlabel("Motor Speed (RPM)")
plt.ylabel("Torque (Nm)")
plt.legend()
plt.grid(True)

plt.show()


# Graph 2: Power vs RPM
plt.figure(figsize=(8, 5))

plt.plot(rpms, powers, label="Mechanical Power")

plt.axvline(
    x=base_rpm,
    linestyle="--",
    label="Base RPM"
)

plt.title("EV Motor Power vs RPM")
plt.xlabel("Motor Speed (RPM)")
plt.ylabel("Power (kW)")
plt.legend()
plt.grid(True)

plt.show()
