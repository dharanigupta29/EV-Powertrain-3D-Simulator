# EV Powertrain Simulator — System Architecture

## 1. Overview

The EV Powertrain Simulator follows a modular software architecture. Each Python module performs a specific calculation, while the main Streamlit application connects the modules and displays the results.

## 2. System Architecture Diagram

```text
             USER INPUTS
                  |
                  v
       STREAMLIT DASHBOARD
                  |
        +---------+---------+
        |         |         |
        v         v         v
     Battery    Motor    Drivetrain
      Model     Model      Model
        |         |         |
        |         v         |
        |      Inverter     |
        |       Model       |
        |         |         |
        +---------+---------+
                  |
                  v
          POWERTRAIN RESULTS
                  |
        +---------+----------+
        |         |          |
        v         v          v
     Performance  Drive    3D Vehicle
      Analysis    Cycle    Visualization
        |         |          |
        +---------+----------+
                  |
                  v
          CSV DATA EXPORT
```

## 3. Software Modules

### 3.1 Main Application — powertrain_viewer.py

The main application connects the individual simulation modules.

Responsibilities:

- Collects user inputs.
- Calls the powertrain calculation functions.
- Displays simulation results.
- Provides interactive 3D visualization.
- Displays performance graphs.
- Supports CSV data export.

### 3.2 Battery Model — battery_model.py

Calculates:

- Battery energy consumption.
- Remaining battery energy.
- Final State of Charge (SOC).

### 3.3 Motor Model — motor_model.py

Calculates:

- Angular velocity.
- Mechanical power.
- Electrical power.
- Motor power losses.

### 3.4 Inverter Model — inverter_model.py

Calculates:

- Power conversion.
- AC output power.
- Inverter losses.

### 3.5 Drivetrain Model — drivetrain_model.py

Calculates:

- Wheel RPM.
- Wheel torque.
- Estimated vehicle speed.

### 3.6 Drive Cycle Model — drive_cycle.py

Simulates vehicle behaviour over a selected drive cycle.

Calculates:

- Vehicle speed over time.
- Distance travelled.
- Energy consumption.
- Regenerative energy recovery.
- Net energy consumption.

## 4. 3D Visualization Architecture

The interactive vehicle viewer uses:

- Three.js for 3D rendering.
- HTML for the viewer structure.
- CSS for styling.
- JavaScript for interaction.
- GLB format for the electric vehicle model.

The viewer provides normal vehicle view, cutaway view, component inspection, energy flow animation and regenerative braking visualization.

## 5. Powertrain Energy Flow

During normal vehicle operation:

```text
Battery Pack
     |
     v
   Inverter
     |
     v
 Electric Motor
     |
     v
   Gearbox
     |
     v
    Wheels
```

During regenerative braking, the energy flow is represented in the reverse direction towards the battery.

## 6. Data Flow

1. The user enters simulation parameters in the Streamlit dashboard.
2. The main application sends the required parameters to the calculation modules.
3. Each module performs its respective calculations.
4. The main application combines and displays the results.
5. Performance graphs and drive-cycle results are generated.
6. Simulation data can be exported as CSV files.

## 7. Technologies Used

| Technology | Application |
|---|---|
| Python | Simulation calculations |
| Streamlit | Interactive dashboard |
| Pandas | Data handling and CSV export |
| Matplotlib | Performance graphs |
| Three.js | 3D visualization |
| JavaScript | 3D interaction |
| HTML and CSS | Viewer structure and styling |

## 8. Architecture Summary

The modular architecture makes the simulator easier to understand, test, maintain and extend.

Each calculation module can be tested independently, while the main application integrates the results into a single interactive EV simulation platform.

**Note:** The motor controller is represented in the 3D visualization. It is not currently implemented as a separate Python calculation module.qa