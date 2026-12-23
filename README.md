# ⚡ EV Powertrain 3D Simulator
## 🚀 Live Demo

Try the interactive 3D EV Powertrain Simulator:

[Launch EV Powertrain Simulator](https://ev-powertrain-3d-simulator-acvmf5yj7spxpxhmzc4uxc.streamlit.app/)

An interactive **Electric Vehicle (EV) Powertrain Simulator** developed using Python, Streamlit, and Three.js. This project combines Electrical and Electronics Engineering concepts with software development, simulation, and 3D visualization.

The simulator demonstrates how electrical energy flows through an electric vehicle powertrain and explores how different operating conditions affect vehicle performance.

## 🚗 Project Overview

The EV Powertrain 3D Simulator provides an interactive environment to explore the major components of an electric vehicle and understand their individual and integrated performance.

It includes simplified mathematical models, interactive simulation controls, performance analysis, regenerative braking analysis, drive-cycle simulation, and a 3D electric vehicle visualization.

It helps engineers study EV performance, compare different operating conditions, and identify ways to improve efficiency without needing to build a physical electric vehicle.

## ✨ Key Features

- Interactive 3D electric vehicle visualization.
- Normal vehicle view and installed powertrain cutaway view.
- Interactive powertrain component selection.
- Battery state-of-charge (SOC) calculations.
- Electric motor power and efficiency calculations.
- Inverter power conversion and loss analysis.
- Drivetrain and wheel performance calculations.
- Integrated EV powertrain simulation.
- Vehicle acceleration and performance analysis.
- Flat, uphill, and downhill road-condition comparisons.
- Regenerative braking energy analysis.
- Drive-cycle simulation.
- Performance graphs and data visualization.
- CSV export of simulation results.

## 🖥️ Project Screenshots

### Normal Electric Vehicle View

![Normal Car View](screenshots/Normal_Car_View_1.png.png)

### 3D Powertrain Cutaway

![Powertrain Cutaway](screenshots/Powertrain_Cutaway_1.png.png)

### Simulation Results

![Simulation Results](screenshots/Simulation_Results.png.png)

### Drive Cycle Analysis

![Drive Cycle Results](screenshots/Drive_Cycle_Results.png.png)
## Project Demonstration

Watch the complete demonstration of the EV Powertrain 3D Simulator:

[▶ Watch EV Powertrain Demo](DEMO/EV_Powertrain_Demo.mp4)
## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Simulation logic and mathematical models |
| Streamlit | Interactive application interface |
| Pandas | Data handling and CSV export |
| Matplotlib | Performance graphs |
| Three.js | 3D vehicle visualization |
| HTML, CSS and JavaScript | Interactive 3D viewer and interface |

## ⚡ Powertrain Energy Flow

**Normal Driving:**

Battery → Inverter → Electric Motor → Gearbox → Wheels

**Regenerative Braking:**

Wheels → Gearbox → Electric Motor → Inverter → Battery

The simulator demonstrates these energy-flow concepts through its powertrain visualization and simplified calculations.

## 📁 Project Structure

```text
EV-Powertrain-3D-Simulator/
│
├── assets/
│   └── electric_sedan.glb
│
├── documentation/
│   ├── 01_Project_Overview.md
│   ├── 02_System_Architecture.md
│   ├── 03_Testing_and_Results.md
│   └── 04_User_Guide.md
│
├── screenshots/
│
├── tests/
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

Additional Python scripts for analysis and experimentation are also included in the repository.

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/dharanigupta29/EV-Powertrain-3D-Simulator.git
```

### 2. Navigate to the project folder

```bash
cd EV-Powertrain-3D-Simulator
```

### 3. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run powertrain_viewer.py
```

The application will open in your default web browser.

**Note:** An internet connection is required for the browser-based 3D viewer to load its externally hosted Three.js modules.

## 📊 Testing and Results

The project includes separate test files for major simulation modules, including:

- Battery model
- Motor model
- Inverter model
- Drivetrain model
- Vehicle dynamics
- Drive-cycle simulation
- Regenerative braking
- Range estimation

The implemented models and integrated simulation features were tested using selected input scenarios.

Refer to `documentation/03_Testing_and_Results.md` for example calculations and recorded results.

## 📚 Documentation

Detailed project documentation is available in the `documentation/` directory:

1. Project Overview
2. System Architecture
3. Testing and Results
4. User Guide

## 🎯 Project Scope and Limitations

This is an educational software simulation project designed to demonstrate EV powertrain concepts and software-based vehicle performance analysis.

The mathematical models use simplified assumptions. The simulator is not intended for real vehicle control, battery management, or safety-critical engineering applications.

## 🔮 Future Improvements

- More detailed battery modelling.
- Improved motor performance modelling.
- Additional drive-cycle analysis.
- Expanded vehicle performance metrics.
- Improved 3D visualization and component interaction.
- More comprehensive validation against reference data.

## 👩‍💻 Author

Developed as an Electrical and Electronics Engineering project combining electrical engineering fundamentals, Python programming, mathematical modelling, and interactive 3D visualization.

**GitHub Repository:**  
https://github.com/dharanigupta29/EV-Powertrain-3D-Simulator
