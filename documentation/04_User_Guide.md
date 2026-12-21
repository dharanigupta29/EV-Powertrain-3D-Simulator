# EV Powertrain Simulator — User Guide

## 1. Introduction

This guide explains how to install, launch and use the EV Powertrain Simulator.

The application provides an interactive dashboard for exploring electric vehicle powertrain calculations and vehicle performance.

## 2. System Requirements

- Windows, Linux or macOS computer.
- Python installed.
- Visual Studio Code or another code editor.
- Internet connection for loading the Three.js 3D viewer from its CDN.
- Required Python libraries.

## 3. Project Setup

### Step 1: Open the Project

Open the EV Powertrain Simulator project folder in Visual Studio Code.

### Step 2: Open the Terminal

Select Terminal → New Terminal.

### Step 3: Install Dependencies

Run:

```bash
pip install streamlit pandas matplotlib
```

### Step 4: Launch the Application

Run:

```bash
python -m streamlit run powertrain_viewer.py
```

The simulator will open in your default web browser.

## 4. Using the Dashboard

### 4.1 Simulation Parameters

Use the sidebar to enter:

- Battery capacity.
- Initial battery SOC.
- Simulation time.
- Motor torque.
- Motor RPM.
- Motor efficiency.
- Inverter efficiency.
- Gear ratio.
- Wheel radius.
- Gearbox efficiency.
- Regenerative braking efficiency.

Click Apply Parameters to apply the inputs.

### 4.2 Interactive 3D Vehicle

The 3D viewer provides the following controls:

- Normal Car View: Displays the vehicle with its normal exterior.
- Installed Cutaway: Displays the internal powertrain components.
- Transparent Body: Toggles the vehicle body transparency.
- Start Energy Flow: Starts the energy flow animation.
- Regenerative Braking: Displays the regenerative braking flow.
- Zoom In and Zoom Out: Adjusts the viewing distance.
- Reset View: Restores the default viewing position.

You can rotate the vehicle using the mouse.

### 4.3 Component Inspection

In Installed Cutaway view, select an available powertrain component to view its name and description.

### 4.4 Run EV Simulation

Use the Run EV Simulation button to execute the powertrain calculations using the selected parameters.

### 4.5 Performance Analysis

Review the calculated powertrain and vehicle performance results, including:

- Battery energy consumption.
- Motor power.
- Inverter losses.
- Wheel torque.
- Vehicle speed.
- Estimated driving range.

### 4.6 Road Condition Comparison

Compare simulated vehicle behaviour under:

- Flat road.
- Uphill conditions.
- Downhill conditions.

### 4.7 Drive-Cycle Simulation

Run the drive-cycle simulation to examine:

- Vehicle speed over time.
- Distance travelled.
- Energy consumption.
- Recovered energy.
- Net energy consumption.

### 4.8 CSV Data Export

Use the CSV download buttons to export:

1. Drive Cycle Data.
2. Performance Summary.

The downloaded CSV files can be opened using Microsoft Excel or other spreadsheet applications.

## 5. Troubleshooting

### Application does not start

Check whether Python and Streamlit are installed.

### ModuleNotFoundError

Install the missing Python package using pip.

### 3D model does not appear

Check that the following file exists:

```text
assets/electric_sedan.glb
```

Also check your internet connection because the viewer loads Three.js from a CDN.

### Changes are not visible

Save the Python file and refresh the Streamlit application.

## 6. Important Note

This simulator is an educational software project. Its simplified mathematical models are intended for learning and demonstration and should not be used as a substitute for physical EV testing or safety-critical engineering analysis.

## 7. Conclusion

The EV Powertrain Simulator provides an interactive environment to explore electric vehicle powertrain operation, analyse simulated performance and understand important electrical engineering concepts.