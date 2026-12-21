# EV Powertrain 3D Simulator

An interactive Electric Vehicle (EV) Powertrain Simulator developed using Python and Streamlit. The project combines electrical engineering concepts with software development and 3D visualization.

## Project Overview

The EV Powertrain 3D Simulator demonstrates how electrical energy flows through the major components of an electric vehicle and how different powertrain parameters affect vehicle performance.

It provides simplified mathematical models, interactive simulation controls, performance analysis, and a 3D electric vehicle visualization.

## Features

- Interactive 3D electric vehicle visualization.
- Battery state-of-charge calculations.
- Electric motor power and efficiency calculations.
- Inverter power conversion and loss calculations.
- Drivetrain and wheel performance calculations.
- Integrated EV powertrain simulation.
- Vehicle performance analysis.
- Flat, uphill, and downhill road-condition comparisons.
- Regenerative braking energy analysis.
- Drive-cycle simulation.
- CSV data export.

## Technologies Used

- Python
- Streamlit
- Pandas
- Matplotlib
- Three.js
- HTML, CSS and JavaScript

## Project Structure

```text
EV_Powertrain_Simulator/
│
├── assets/
│   └── electric_sedan.glb
│
├── documentation/
│
├── screenshots/
│
├── tests/
│
├── old versions/
│
├── powertrain_viewer.py
├── battery_model.py
├── motor_model.py
├── inverter_model.py
├── drivetrain_model.py
├── drive_cycle.py
├── vehicle_dynamics.py
├── motor_characteristics.py
├── regenerative_braking.py
├── range_estimator.py
├── ev_energy_management.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd EV_Powertrain_Simulator
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run powertrain_viewer.py
```

The application will open in your web browser.

## Powertrain Energy Flow

During normal driving:

Battery → Inverter → Electric Motor → Gearbox → Wheels

During regenerative braking, energy flow is reversed towards the battery.

## Documentation

Detailed project information is available in the `documentation` folder:

- Project overview
- System architecture
- Testing and results
- User guide

## Project Scope

This is an educational simulation project intended to demonstrate EV powertrain concepts and software-based performance analysis.

The mathematical models use simplified assumptions and are not intended for vehicle control or safety-critical engineering applications.

## Future Improvements

- More detailed battery and motor models.
- Additional drive-cycle analysis.
- Improved 3D visualization.
- Expanded performance metrics.
- More comprehensive model validation.

## Author

Developed as an Electrical and Electronics Engineering project combining electrical engineering concepts, Python programming, and interactive visualization.
