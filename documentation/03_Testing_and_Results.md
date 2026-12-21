# EV Powertrain Simulator — Testing and Results

## 1. Introduction

Testing was performed to verify the individual powertrain calculation modules and the integrated EV simulation dashboard.

The testing process included numerical calculations, simulation feature checks and CSV export verification.

## 2. Battery Model Testing

### Objective
To verify battery energy consumption and remaining State of Charge.

### Parameters
- Battery capacity: 60 kWh
- Initial SOC: 80%
- Example energy consumed: 26.1799 kWh

### Result
- Initial energy: 48 kWh
- Remaining energy: 21.8201 kWh
- Final SOC: 36.37%

### Status
Passed in the tested example.

## 3. Motor Model Testing

### Objective
To verify angular velocity, mechanical power, electrical power and motor losses.

### Test Case

| Parameter | Value |
|---|---:|
| Torque | 150 Nm |
| Speed | 3000 RPM |
| Motor efficiency | 90% |
| Angular velocity | 314.16 rad/s |
| Mechanical power | 47.12 kW |
| Electrical power | 52.36 kW |
| Motor losses | 5.24 kW |

### Status
Passed in the tested example.

## 4. Inverter Model Testing

### Objective
To verify inverter conversion efficiency and power losses.

### Test Case

| Parameter | Value |
|---|---:|
| DC input power | 52.36 kW |
| Inverter efficiency | 97% |
| AC output power | 50.79 kW |
| Power losses | 1.57 kW |

### Status
Passed in the tested example.

## 5. Drivetrain Model Testing

### Objective
To verify the conversion of motor speed and torque into wheel speed and torque.

### Test Case

| Parameter | Value |
|---|---:|
| Motor RPM | 3000 RPM |
| Gear ratio | 9 |
| Motor torque | 150 Nm |
| Gearbox efficiency | 95% |
| Wheel RPM | 333.33 RPM |
| Wheel torque | 1282.5 Nm |
| Vehicle speed | 37.7 km/h |

### Status
Passed in the tested example.

## 6. Vehicle Performance Testing

The vehicle simulation was tested under different road conditions.

| Road condition | Acceleration time | Distance |
|---|---:|---:|
| Flat road | 4.0 s | 35.96 m |
| Uphill (5°) | 5.1 s | 47.02 m |
| Downhill (-5°) | 3.3 s | 29.21 m |

These results demonstrate how road gradient affects the simulated vehicle performance.

## 7. Regenerative Braking Testing

### Example Result

- Energy released: 0.0579 kWh
- Energy recovered: 0.0405 kWh
- Energy lost: 0.0174 kWh

The simulation demonstrated energy recovery during regenerative braking.

## 8. Drive-Cycle Testing

### Example Results

| Parameter | Result |
|---|---:|
| Total simulation time | 39.0 s |
| Total distance | 578.14 m |
| Final speed | 0 |
| Motor-side energy | 0.11182 kWh |
| Net energy | 0.07124 kWh |

The drive-cycle simulation was tested and its graph and numerical outputs were verified.

## 9. Functional Testing

The following application features were checked:

| Test | Status |
|---|---|
| Battery calculations | Passed |
| Motor calculations | Passed |
| Inverter calculations | Passed |
| Drivetrain calculations | Passed |
| Interactive 3D viewer | Passed |
| Component selection | Passed |
| Energy flow animation | Passed |
| Regenerative braking visualization | Passed |
| Road-condition comparison | Passed |
| Drive-cycle simulation | Passed |
| CSV data export | Passed |

## 10. Conclusion

The individual calculation modules and major dashboard features were tested successfully in the recorded examples.

The simulator demonstrates the relationship between battery energy, power conversion, motor performance, drivetrain output and vehicle behaviour.

**Note:** Numerical results are example simulation outputs, not experimentally measured vehicle data. Testing confirms the specified examples and functional checks, not complete validation against a physical electric vehicle.