
import streamlit as st
import pandas as pd
import math
import json
import streamlit.components.v1 as components

from drive_cycle import simulate_drive_cycle
from motor_characteristics import calculate_motor_characteristics


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="EV Powertrain Simulator",
    page_icon="🚗",
    layout="wide"
)

st.title("EV Powertrain & Vehicle Performance Simulator")

st.write(
    "An interactive electric vehicle simulator for analysing "
    "vehicle performance, energy consumption and powertrain efficiency."
)


# =========================================================
# 2. MODERN ELECTRIC SEDAN DISPLAY
# =========================================================

def render_sedan(live_data=None):

    if live_data is None:
        live_data = {
            "Battery Pack": {
                "description": "Stores electrical energy and supplies DC power.",
                "values": {
                    "Function": "Energy storage",
                    "Location": "Under the vehicle floor"
                }
            },
            "Inverter": {
                "description": "Converts battery DC power into AC power for the motor.",
                "values": {
                    "Function": "DC to AC conversion",
                    "Location": "Near the motor"
                }
            },
            "Electric Motor": {
                "description": "Converts electrical energy into mechanical rotation.",
                "values": {
                    "Function": "Vehicle propulsion",
                    "Location": "Front powertrain area"
                }
            },
            "Controller": {
                "description": "Manages motor operation based on driver demand.",
                "values": {
                    "Function": "Powertrain control",
                    "Location": "Electronic control unit"
                }
            },
            "Gearbox": {
                "description": "Transfers motor torque to the driving wheels.",
                "values": {
                    "Function": "Torque transmission",
                    "Location": "Connected to the motor"
                }
            },
            "Wheels": {
                "description": "Convert drivetrain torque into vehicle movement.",
                "values": {
                    "Function": "Vehicle movement",
                    "Location": "Four corners of the vehicle"
                }
            }
        }

    live_json = json.dumps(live_data)

    sedan_html = r"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <style>
        * { box-sizing: border-box; }

        body {
            margin: 0;
            padding: 18px;
            background: #101827;
            color: white;
            font-family: Arial, sans-serif;
        }

        .main {
            display: grid;
            grid-template-columns: minmax(0, 2fr) minmax(230px, 1fr);
            gap: 20px;
            align-items: center;
        }

        .car-panel {
            background: linear-gradient(145deg, #18263a, #0c1422);
            border: 1px solid #334155;
            border-radius: 16px;
            padding: 14px;
            min-width: 0;
        }

        .details {
            background: #1d2a3d;
            border: 1px solid #334155;
            border-radius: 14px;
            padding: 18px;
            min-height: 260px;
        }

        h3 {
            color: #60a5fa;
            margin-top: 0;
        }

        .subtitle {
            color: #aabbd0;
            font-size: 13px;
        }

        svg {
            width: 100%;
            height: auto;
            display: block;
        }

        .part {
            cursor: pointer;
            stroke: #e2e8f0;
            stroke-width: 2;
            transition: 0.2s;
        }

        .part:hover {
            stroke: #facc15;
            stroke-width: 5;
            filter: brightness(1.2);
        }

        .selected {
            stroke: #facc15;
            stroke-width: 5;
        }

        .component-value {
            background: #293950;
            border-radius: 7px;
            padding: 9px;
            margin: 7px 0;
            font-size: 13px;
        }

        .hint {
            color: #aabbd0;
            font-size: 12px;
            margin-top: 10px;
        }

        .legend {
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
            color: #cbd5e1;
            font-size: 12px;
            margin-top: 10px;
        }

        .legend span {
            display: flex;
            align-items: center;
            gap: 5px;
        }

        .dot {
            width: 10px;
            height: 10px;
            border-radius: 50%;
            display: inline-block;
        }

        @media(max-width: 760px) {
            .main { grid-template-columns: 1fr; }
        }
    </style>
    </head>

    <body>

    <div class="main">

        <div class="car-panel">

            <h3>Modern Electric Sedan – Interactive Powertrain</h3>

            <p class="subtitle">
                Select a highlighted component to explore its location and function.
            </p>

            <svg viewBox="0 0 900 440"
                 xmlns="http://www.w3.org/2000/svg">

                <defs>
                    <linearGradient id="carPaint" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stop-color="#dbeafe"/>
                        <stop offset="25%" stop-color="#60a5fa"/>
                        <stop offset="65%" stop-color="#2563eb"/>
                        <stop offset="100%" stop-color="#172554"/>
                    </linearGradient>

                    <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1">
                        <stop offset="0%" stop-color="#dbeafe"/>
                        <stop offset="45%" stop-color="#7dd3fc"/>
                        <stop offset="100%" stop-color="#164e63"/>
                    </linearGradient>

                    <linearGradient id="batteryColor" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stop-color="#86efac"/>
                        <stop offset="100%" stop-color="#15803d"/>
                    </linearGradient>

                    <linearGradient id="metal" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stop-color="#e2e8f0"/>
                        <stop offset="100%" stop-color="#475569"/>
                    </linearGradient>

                    <filter id="shadow">
                        <feGaussianBlur stdDeviation="9"/>
                    </filter>

                    <filter id="glow">
                        <feGaussianBlur stdDeviation="4"/>
                    </filter>
                </defs>

                <!-- Ground -->
                <ellipse cx="450" cy="356" rx="355" ry="23"
                         fill="#020617" opacity="0.8" filter="url(#shadow)"/>

                <line x1="35" y1="372" x2="865" y2="372"
                      stroke="#475569" stroke-width="2"/>

                <!-- Car lower chassis -->
                <path d="
                    M90 284
                    Q105 245 155 229
                    L226 207
                    Q280 128 365 111
                    L542 111
                    Q619 116 686 193
                    L762 224
                    Q808 240 824 272
                    L820 307
                    Q812 333 775 335
                    L126 335
                    Q87 326 90 284 Z"
                    fill="url(#carPaint)"
                    stroke="#bfdbfe"
                    stroke-width="4"/>

                <!-- Sculpted body highlight -->
                <path d="M120 263 Q270 225 440 232 Q640 224 790 266"
                      fill="none" stroke="#dbeafe"
                      stroke-width="3" opacity="0.4"/>

                <!-- Roof and panoramic glass -->
                <path d="
                    M244 204
                    Q301 133 368 124
                    L536 124
                    Q607 131 664 201
                    L678 215
                    L230 215 Z"
                    fill="url(#glass)"
                    stroke="#e0f2fe"
                    stroke-width="4"/>

                <!-- Glass reflections -->
                <path d="M290 190 L355 130 L389 130 L340 202 Z"
                      fill="#ffffff" opacity="0.16"/>

                <path d="M476 128 L530 128 L590 204 L540 204 Z"
                      fill="#ffffff" opacity="0.12"/>

                <!-- Window divider -->
                <path d="M453 124 L453 214"
                      stroke="#172554" stroke-width="6"/>

                <!-- Side windows -->
                <path d="M238 215 L676 215"
                      stroke="#dbeafe" stroke-width="3"/>

                <!-- Door panels -->
                <path d="M249 218 L237 310 M453 217 L453 313 M675 216 L692 309"
                      stroke="#1e3a8a" stroke-width="2.5" fill="none"/>

                <!-- Door handles -->
                <rect x="334" y="237" width="43" height="5"
                      rx="2.5" fill="#e2e8f0"/>

                <rect x="543" y="237" width="43" height="5"
                      rx="2.5" fill="#e2e8f0"/>

                <!-- Rear LED light -->
                <path d="M97 256 Q125 245 153 247 L151 268 L98 281 Z"
                      fill="#ef4444" stroke="#fecaca" stroke-width="2"/>

                <path d="M105 260 L145 254"
                      stroke="#ffffff" stroke-width="3"/>

                <!-- Front LED light -->
                <path d="M766 247 Q797 251 822 269 L817 282 L761 270 Z"
                      fill="#e0f2fe" stroke="#ffffff" stroke-width="2"/>

                <path d="M777 258 L814 272"
                      stroke="#ffffff" stroke-width="3"/>

                <!-- Front bumper -->
                <path d="M793 292 Q815 286 825 294 L815 317 L785 316"
                      fill="#172554" stroke="#60a5fa" stroke-width="3"/>

                <!-- Underbody -->
                <path d="M155 318 L750 318 L755 335 L155 335 Z"
                      fill="#0f172a" opacity="0.9"/>

                <!-- Battery Pack -->
                <g onclick="showPart('Battery Pack', this)">
                    <rect class="part" x="300" y="282"
                          width="300" height="36" rx="7"
                          fill="url(#batteryColor)"/>
                    <text x="450" y="306" text-anchor="middle"
                          font-size="16" font-weight="bold"
                          fill="#052e16" pointer-events="none">
                        BATTERY PACK
                    </text>
                </g>

                <!-- Controller -->
                <g onclick="showPart('Controller', this)">
                    <rect class="part" x="376" y="240"
                          width="91" height="31" rx="6"
                          fill="#c084fc"/>
                    <text x="421" y="260" text-anchor="middle"
                          font-size="12" font-weight="bold"
                          fill="#1e1b4b" pointer-events="none">
                        CONTROL
                    </text>
                </g>

                <!-- Inverter -->
                <g onclick="showPart('Inverter', this)">
                    <rect class="part" x="602" y="270"
                          width="80" height="37" rx="6"
                          fill="#f59e0b"/>
                    <text x="642" y="293" text-anchor="middle"
                          font-size="13" font-weight="bold"
                          fill="#451a03" pointer-events="none">
                        INV
                    </text>
                </g>

                <!-- Electric Motor -->
                <g onclick="showPart('Electric Motor', this)">
                    <circle class="part" cx="720" cy="298"
                            r="27" fill="#38bdf8"/>
                    <circle cx="720" cy="298" r="15"
                            fill="#075985" pointer-events="none"/>
                    <text x="720" y="302" text-anchor="middle"
                          font-size="9" font-weight="bold"
                          fill="#ffffff" pointer-events="none">
                        MOTOR
                    </text>
                </g>

                <!-- Gearbox -->
                <g onclick="showPart('Gearbox', this)">
                    <rect class="part" x="745" y="306"
                          width="47" height="27" rx="5"
                          fill="#fb7185"/>
                    <text x="768" y="323" text-anchor="middle"
                          font-size="10" font-weight="bold"
                          fill="#4c0519" pointer-events="none">
                        GEAR
                    </text>
                </g>

                <!-- Rear wheel -->
                <g onclick="showPart('Wheels', this)">
                    <circle class="part" cx="205" cy="326"
                            r="51" fill="#080d18"/>
                    <circle cx="205" cy="326" r="37"
                            fill="#334155" stroke="#cbd5e1" stroke-width="4"
                            pointer-events="none"/>
                    <circle cx="205" cy="326" r="12"
                            fill="url(#metal)" pointer-events="none"/>
                    <path d="M205 290 L205 362 M169 326 L241 326
                             M180 301 L230 351 M230 301 L180 351"
                          stroke="#cbd5e1" stroke-width="5"
                          pointer-events="none"/>
                </g>

                <!-- Front wheel -->
                <g onclick="showPart('Wheels', this)">
                    <circle class="part" cx="700" cy="326"
                            r="51" fill="#080d18"/>
                    <circle cx="700" cy="326" r="37"
                            fill="#334155" stroke="#cbd5e1" stroke-width="4"
                            pointer-events="none"/>
                    <circle cx="700" cy="326" r="12"
                            fill="url(#metal)" pointer-events="none"/>
                    <path d="M700 290 L700 362 M664 326 L736 326
                             M675 301 L725 351 M725 301 L675 351"
                          stroke="#cbd5e1" stroke-width="5"
                          pointer-events="none"/>
                </g>

                <!-- Wheel arches -->
                <path d="M151 326 A54 54 0 0 1 259 326"
                      fill="none" stroke="#172554" stroke-width="8"/>

                <path d="M646 326 A54 54 0 0 1 754 326"
                      fill="none" stroke="#172554" stroke-width="8"/>

                <!-- Side mirror -->
                <path d="M250 202 L225 196 L215 207 L245 215 Z"
                      fill="#1e40af" stroke="#bfdbfe" stroke-width="2"/>

                <!-- Illustration label -->
                <text x="450" y="414" text-anchor="middle"
                      fill="#cbd5e1" font-size="14">
                    Conceptual electric sedan – interactive component view
                </text>

            </svg>

            <div class="legend">
                <span><i class="dot" style="background:#22c55e"></i> Battery</span>
                <span><i class="dot" style="background:#f59e0b"></i> Inverter</span>
                <span><i class="dot" style="background:#38bdf8"></i> Motor</span>
                <span><i class="dot" style="background:#c084fc"></i> Controller</span>
                <span><i class="dot" style="background:#fb7185"></i> Gearbox</span>
            </div>

        </div>

        <div class="details">

            <h3 id="partTitle">Battery Pack</h3>

            <p id="partDescription">
                Click a component in the vehicle illustration to explore it.
            </p>

            <div id="partValues"></div>

            <p class="hint">
                The illustration is a simplified educational cutaway,
                not a manufacturer-specific vehicle design.
            </p>

        </div>

    </div>

    <script>

        const liveData = __LIVE_DATA__;

        function showPart(name, element) {

            document.querySelectorAll(".part").forEach(part => {
                part.classList.remove("selected");
            });

            if (element) {
                element.classList.add("selected");
            }

            const data = liveData[name];

            document.getElementById("partTitle").innerText = name;

            document.getElementById("partDescription").innerText =
                data.description;

            let html = "";

            for (const [key, value] of Object.entries(data.values)) {
                html += `
                    <div class="component-value">
                        <strong>${key}</strong><br>
                        ${value}
                    </div>
                `;
            }

            document.getElementById("partValues").innerHTML = html;
        }

        showPart("Battery Pack", null);

    </script>

    </body>
    </html>
    """

    sedan_html = sedan_html.replace("__LIVE_DATA__", live_json)

    components.html(
        sedan_html,
        height=590,
        scrolling=False
    )


# Show the car before the simulation is run.
st.subheader("Explore the Electric Vehicle")
render_sedan()

st.divider()


# =========================================================
# 3. SIDEBAR - VEHICLE PARAMETERS
# =========================================================

st.sidebar.header("Vehicle Parameters")

st.sidebar.subheader("Battery")

battery_capacity = st.sidebar.number_input(
    "Battery Capacity (kWh)",
    min_value=1.0,
    max_value=200.0,
    value=48.0,
    step=1.0
)

initial_soc = st.sidebar.slider(
    "Initial Battery SOC (%)",
    10, 100, 100
)

st.sidebar.subheader("Motor")

max_torque = st.sidebar.number_input(
    "Maximum Motor Torque (Nm)",
    min_value=10,
    max_value=1000,
    value=250,
    step=10
)

base_rpm = st.sidebar.number_input(
    "Base Motor RPM",
    min_value=500,
    max_value=15000,
    value=3000,
    step=100
)

motor_efficiency = st.sidebar.slider(
    "Motor Efficiency (%)",
    50, 100, 90
)

st.sidebar.subheader("Inverter")

inverter_efficiency = st.sidebar.slider(
    "Inverter Efficiency (%)",
    50, 100, 97
)

st.sidebar.subheader("Drivetrain")

gear_ratio = st.sidebar.number_input(
    "Gear Ratio",
    min_value=1.0,
    max_value=20.0,
    value=9.0,
    step=0.5
)

wheel_radius = st.sidebar.number_input(
    "Wheel Radius (m)",
    min_value=0.1,
    max_value=1.0,
    value=0.3,
    step=0.05
)

gearbox_efficiency = st.sidebar.slider(
    "Gearbox Efficiency (%)",
    50, 100, 95
)

st.sidebar.subheader("Vehicle")

vehicle_mass = st.sidebar.number_input(
    "Vehicle Mass (kg)",
    min_value=500,
    max_value=5000,
    value=1500,
    step=100
)

target_speed = st.sidebar.number_input(
    "Target Speed (km/h)",
    min_value=5,
    max_value=200,
    value=60,
    step=5
)

road_angle = st.sidebar.slider(
    "Road Angle (degrees)",
    -15, 15, 0
)

st.sidebar.divider()

st.sidebar.header("Drive Cycle Parameters")

cruise_duration = st.sidebar.number_input(
    "Cruising Duration (seconds)",
    min_value=1,
    max_value=600,
    value=30,
    step=5
)

braking_duration = st.sidebar.number_input(
    "Braking Duration (seconds)",
    min_value=1,
    max_value=60,
    value=5
)

recovery_efficiency = st.sidebar.slider(
    "Regenerative Braking Recovery (%)",
    0, 100, 70
)


# =========================================================
# 4. SESSION STATE
# =========================================================

if "simulation_result" not in st.session_state:
    st.session_state.simulation_result = None

if "simulation_parameters" not in st.session_state:
    st.session_state.simulation_parameters = None


# =========================================================
# 5. COMPARISON FUNCTION
# =========================================================

def run_comparison(mass, speed, angle):

    result = simulate_drive_cycle(
        vehicle_mass=mass,
        max_torque=max_torque,
        base_rpm=base_rpm,
        gear_ratio=gear_ratio,
        wheel_radius=wheel_radius,
        gearbox_efficiency=gearbox_efficiency,
        target_speed_kmh=speed,
        motor_efficiency=motor_efficiency,
        cruise_duration=cruise_duration,
        braking_duration=braking_duration,
        recovery_efficiency=recovery_efficiency,
        road_angle_deg=angle
    )

    if not isinstance(result, tuple):
        return None

    (
        comp_time,
        comp_speed,
        comp_distance,
        comp_energy,
        comp_recovered,
        comp_cruise,
        comp_acceleration
    ) = result

    inverter_eff = inverter_efficiency / 100

    battery_energy = comp_energy[-1] / inverter_eff

    net_energy = max(0, battery_energy - comp_recovered)

    distance_km = comp_distance[-1] / 1000

    consumption = (
        net_energy / distance_km
        if distance_km > 0 else 0
    )

    return {
        "Acceleration Time (s)": round(comp_acceleration, 2),
        "Distance (m)": round(comp_distance[-1], 2),
        "Energy Consumption (kWh/km)": round(consumption, 4)
    }


# =========================================================
# 6. RUN SIMULATION
# =========================================================

if st.button("Run EV Simulation", type="primary"):

    result = simulate_drive_cycle(
        vehicle_mass=vehicle_mass,
        max_torque=max_torque,
        base_rpm=base_rpm,
        gear_ratio=gear_ratio,
        wheel_radius=wheel_radius,
        gearbox_efficiency=gearbox_efficiency,
        target_speed_kmh=target_speed,
        motor_efficiency=motor_efficiency,
        cruise_duration=cruise_duration,
        braking_duration=braking_duration,
        recovery_efficiency=recovery_efficiency,
        road_angle_deg=road_angle
    )

    if isinstance(result, tuple):

        st.session_state.simulation_result = result

        st.session_state.simulation_parameters = {
            "battery_capacity": battery_capacity,
            "initial_soc": initial_soc,
            "max_torque": max_torque,
            "base_rpm": base_rpm,
            "motor_efficiency": motor_efficiency,
            "inverter_efficiency": inverter_efficiency,
            "gear_ratio": gear_ratio,
            "wheel_radius": wheel_radius,
            "gearbox_efficiency": gearbox_efficiency,
            "vehicle_mass": vehicle_mass,
            "target_speed": target_speed,
            "road_angle": road_angle,
            "cruise_duration": cruise_duration,
            "braking_duration": braking_duration,
            "recovery_efficiency": recovery_efficiency
        }

    else:
        st.error(result)


# =========================================================
# 7. DISPLAY RESULTS
# =========================================================

if st.session_state.simulation_result is None:

    st.info(
        "Adjust the vehicle parameters in the sidebar "
        "and click Run EV Simulation to begin."
    )

    st.subheader("Simulation Workflow")

    st.write(
        "Battery → Inverter → Motor → Drivetrain → Vehicle"
    )

    st.write(
        "Drive Cycle: Acceleration → Cruising → Regenerative Braking"
    )

else:

    result = st.session_state.simulation_result
    p = st.session_state.simulation_parameters

    (
        time_data,
        speed_data,
        distance_data,
        energy_data,
        recovered_energy,
        cruise_energy,
        acceleration_time
    ) = result

    # Use the values from the last completed simulation.
    battery_capacity = p["battery_capacity"]
    initial_soc = p["initial_soc"]
    max_torque = p["max_torque"]
    base_rpm = p["base_rpm"]
    motor_efficiency = p["motor_efficiency"]
    inverter_efficiency = p["inverter_efficiency"]
    gear_ratio = p["gear_ratio"]
    wheel_radius = p["wheel_radius"]
    gearbox_efficiency = p["gearbox_efficiency"]
    vehicle_mass = p["vehicle_mass"]
    target_speed = p["target_speed"]
    road_angle = p["road_angle"]
    cruise_duration = p["cruise_duration"]
    braking_duration = p["braking_duration"]
    recovery_efficiency = p["recovery_efficiency"]

    st.success("EV Simulation Completed Successfully!")


    # =====================================================
    # 8. BATTERY CALCULATIONS
    # =====================================================

    total_motor_energy = energy_data[-1]

    inverter_eff = inverter_efficiency / 100

    battery_energy_used = total_motor_energy / inverter_eff

    estimated_net_energy = max(
        0,
        battery_energy_used - recovered_energy
    )

    initial_battery_energy = (
        battery_capacity * initial_soc / 100
    )

    remaining_energy = max(
        0,
        initial_battery_energy - estimated_net_energy
    )

    final_soc = (
        remaining_energy / battery_capacity
    ) * 100

    final_soc = min(100, final_soc)


    # =====================================================
    # 9. ENERGY CONSUMPTION
    # =====================================================

    distance_km = distance_data[-1] / 1000

    energy_consumption = (
        estimated_net_energy / distance_km
        if distance_km > 0 else 0
    )

    energy_consumption_wh = energy_consumption * 1000


    # =====================================================
    # 10. MOTOR PERFORMANCE
    # =====================================================

    peak_speed_kmh = max(speed_data)
    peak_speed_ms = peak_speed_kmh / 3.6

    peak_motor_rpm = (
        peak_speed_ms / wheel_radius
    ) * (60 / (2 * math.pi)) * gear_ratio

    motor_result = calculate_motor_characteristics(
        peak_motor_rpm,
        max_torque,
        base_rpm
    )

    if isinstance(motor_result, tuple):
        peak_motor_torque, peak_motor_power = motor_result
    else:
        peak_motor_torque = 0
        peak_motor_power = 0


    # =====================================================
    # 11. POWERTRAIN EFFICIENCY
    # =====================================================

    motor_eff = motor_efficiency / 100
    gearbox_eff = gearbox_efficiency / 100

    motor_electrical_input = (
        peak_motor_power / motor_eff
    )

    motor_losses = (
        motor_electrical_input - peak_motor_power
    )

    inverter_input_power = (
        motor_electrical_input / inverter_eff
    )

    inverter_losses = (
        inverter_input_power - motor_electrical_input
    )

    wheel_output_power = (
        peak_motor_power * gearbox_eff
    )

    gearbox_losses = (
        peak_motor_power - wheel_output_power
    )

    overall_efficiency = (
        motor_eff * inverter_eff * gearbox_eff * 100
    )


    # =====================================================
    # 12. DRIVE CYCLE RESULTS
    # =====================================================

    st.header("1. Drive Cycle Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Acceleration Time",
        f"{acceleration_time:.2f} s"
    )

    col2.metric(
        "Total Simulation Time",
        f"{time_data[-1]:.2f} s"
    )

    col3.metric(
        "Total Distance",
        f"{distance_data[-1]:.2f} m"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Final Speed",
        f"{speed_data[-1]:.2f} km/h"
    )

    col2.metric(
        "Cruising Energy",
        f"{cruise_energy:.5f} kWh"
    )

    col3.metric(
        "Recovered Energy",
        f"{recovered_energy:.5f} kWh"
    )

    st.divider()


    # =====================================================
    # 13. BATTERY PERFORMANCE
    # =====================================================

    st.header("2. Battery Performance")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Battery Capacity",
        f"{battery_capacity:.2f} kWh"
    )

    col2.metric(
        "Estimated Energy Used",
        f"{estimated_net_energy:.5f} kWh"
    )

    col3.metric(
        "Remaining Energy",
        f"{remaining_energy:.3f} kWh"
    )

    st.metric(
        "Final Battery SOC",
        f"{final_soc:.2f}%"
    )

    st.progress(final_soc / 100)

    st.divider()


    # =====================================================
    # 14. ENERGY CONSUMPTION
    # =====================================================

    st.header("3. Energy Consumption Analysis")

    col1, col2 = st.columns(2)

    col1.metric(
        "Energy Consumption",
        f"{energy_consumption:.4f} kWh/km"
    )

    col2.metric(
        "Energy Consumption",
        f"{energy_consumption_wh:.2f} Wh/km"
    )

    st.divider()


    # =====================================================
    # 15. MOTOR PERFORMANCE
    # =====================================================

    st.header("4. Peak Motor Performance")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Peak Motor RPM",
        f"{peak_motor_rpm:.2f}"
    )

    col2.metric(
        "Motor Torque",
        f"{peak_motor_torque:.2f} Nm"
    )

    col3.metric(
        "Motor Power",
        f"{peak_motor_power:.2f} kW"
    )

    st.divider()


    # =====================================================
    # 16. POWERTRAIN EFFICIENCY
    # =====================================================

    st.header("5. Powertrain Efficiency Analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric("Motor Efficiency", f"{motor_efficiency}%")
    col2.metric("Inverter Efficiency", f"{inverter_efficiency}%")
    col3.metric("Gearbox Efficiency", f"{gearbox_efficiency}%")

    col1, col2 = st.columns(2)

    col1.metric(
        "Overall Powertrain Efficiency",
        f"{overall_efficiency:.2f}%"
    )

    col2.metric(
        "Wheel Output Power",
        f"{wheel_output_power:.2f} kW"
    )

    st.subheader("Power Loss Analysis")

    loss_data = pd.DataFrame({
        "Component": [
            "Motor Losses",
            "Inverter Losses",
            "Gearbox Losses"
        ],
        "Power Loss (kW)": [
            motor_losses,
            inverter_losses,
            gearbox_losses
        ]
    })

    st.bar_chart(
        loss_data.set_index("Component")
    )

    st.dataframe(
        loss_data,
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # =====================================================
    # 17. DRIVE CYCLE GRAPHS
    # =====================================================

    st.header("6. Drive Cycle Graphs")

    graph_data = pd.DataFrame({
        "Time (seconds)": time_data,
        "Speed (km/h)": speed_data,
        "Distance (m)": distance_data,
        "Motor Energy (kWh)": energy_data
    })

    graph_data = graph_data.set_index("Time (seconds)")

    st.subheader("Speed vs Time")
    st.line_chart(graph_data[["Speed (km/h)"]])

    st.subheader("Distance vs Time")
    st.line_chart(graph_data[["Distance (m)"]])

    st.subheader("Motor Energy vs Time")
    st.line_chart(graph_data[["Motor Energy (kWh)"]])

    st.divider()


    # =====================================================
    # 18. SIMULATION SUMMARY
    # =====================================================

    st.header("7. Simulation Summary")

    summary = pd.DataFrame({
        "Parameter": [
            "Vehicle Mass",
            "Target Speed",
            "Acceleration Time",
            "Cruising Duration",
            "Braking Duration",
            "Total Distance",
            "Total Motor Energy",
            "Recovered Energy",
            "Estimated Net Energy",
            "Energy Consumption",
            "Peak Motor RPM",
            "Peak Motor Torque",
            "Peak Motor Power",
            "Overall Powertrain Efficiency",
            "Wheel Output Power",
            "Final Battery SOC"
        ],

        "Value": [
            f"{vehicle_mass} kg",
            f"{target_speed} km/h",
            f"{acceleration_time:.2f} seconds",
            f"{cruise_duration} seconds",
            f"{braking_duration} seconds",
            f"{distance_data[-1]:.2f} m",
            f"{total_motor_energy:.5f} kWh",
            f"{recovered_energy:.5f} kWh",
            f"{estimated_net_energy:.5f} kWh",
            f"{energy_consumption:.4f} kWh/km",
            f"{peak_motor_rpm:.2f} RPM",
            f"{peak_motor_torque:.2f} Nm",
            f"{peak_motor_power:.2f} kW",
            f"{overall_efficiency:.2f}%",
            f"{wheel_output_power:.2f} kW",
            f"{final_soc:.2f}%"
        ]
    })

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # =====================================================
    # 19. PERFORMANCE COMPARISON
    # =====================================================

    st.header("8. EV Performance Comparison")

    st.write(
        "Compare the effects of vehicle mass, "
        "target speed and road gradient."
    )

    st.subheader("A. Vehicle Mass Comparison")

    mass_values = sorted(set([
        max(500, vehicle_mass - 500),
        vehicle_mass,
        min(5000, vehicle_mass + 500)
    ]))

    mass_rows = []

    for mass in mass_values:

        comparison = run_comparison(
            mass,
            target_speed,
            road_angle
        )

        if comparison is not None:
            mass_rows.append({
                "Vehicle Mass (kg)": mass,
                **comparison
            })

    mass_df = pd.DataFrame(mass_rows)

    if not mass_df.empty:

        st.dataframe(
            mass_df,
            use_container_width=True,
            hide_index=True
        )

        st.bar_chart(
            mass_df.set_index("Vehicle Mass (kg)")[
                ["Acceleration Time (s)"]
            ]
        )

    else:
        st.warning("Vehicle mass comparison unavailable.")


    st.subheader("B. Target Speed Comparison")

    speed_values = sorted(set([
        max(5, target_speed - 20),
        target_speed,
        min(200, target_speed + 20)
    ]))

    speed_rows = []

    for speed in speed_values:

        comparison = run_comparison(
            vehicle_mass,
            speed,
            road_angle
        )

        if comparison is not None:
            speed_rows.append({
                "Target Speed (km/h)": speed,
                **comparison
            })

    speed_df = pd.DataFrame(speed_rows)

    if not speed_df.empty:

        st.dataframe(
            speed_df,
            use_container_width=True,
            hide_index=True
        )

        st.bar_chart(
            speed_df.set_index("Target Speed (km/h)")[
                ["Energy Consumption (kWh/km)"]
            ]
        )

    else:
        st.warning("Target speed comparison unavailable.")


    st.subheader("C. Road Gradient Comparison")

    angle_values = [-5, 0, 5]
    angle_rows = []

    for angle in angle_values:

        comparison = run_comparison(
            vehicle_mass,
            target_speed,
            angle
        )

        if comparison is not None:
            angle_rows.append({
                "Road Angle (degrees)": angle,
                **comparison
            })

    angle_df = pd.DataFrame(angle_rows)

    if not angle_df.empty:

        st.dataframe(
            angle_df,
            use_container_width=True,
            hide_index=True
        )

        st.bar_chart(
            angle_df.set_index("Road Angle (degrees)")[
                ["Energy Consumption (kWh/km)"]
            ]
        )

    else:
        st.warning("Road gradient comparison unavailable.")

    st.divider()


    # =====================================================
    # 20. DOWNLOAD REPORTS
    # =====================================================

    st.header("9. Download Simulation Report")

    report_data = pd.DataFrame({
        "Parameter": [
            "Battery Capacity (kWh)",
            "Initial SOC (%)",
            "Final SOC (%)",
            "Estimated Energy Used (kWh)",
            "Remaining Battery Energy (kWh)",
            "Vehicle Mass (kg)",
            "Target Speed (km/h)",
            "Acceleration Time (s)",
            "Cruising Duration (s)",
            "Braking Duration (s)",
            "Total Distance (m)",
            "Total Simulation Time (s)",
            "Cruising Energy (kWh)",
            "Recovered Energy (kWh)",
            "Estimated Net Energy (kWh)",
            "Energy Consumption (kWh/km)",
            "Peak Motor RPM",
            "Peak Motor Torque (Nm)",
            "Peak Motor Power (kW)",
            "Motor Efficiency (%)",
            "Inverter Efficiency (%)",
            "Gearbox Efficiency (%)",
            "Overall Powertrain Efficiency (%)",
            "Wheel Output Power (kW)"
        ],

        "Value": [
            battery_capacity,
            initial_soc,
            final_soc,
            estimated_net_energy,
            remaining_energy,
            vehicle_mass,
            target_speed,
            acceleration_time,
            cruise_duration,
            braking_duration,
            distance_data[-1],
            time_data[-1],
            cruise_energy,
            recovered_energy,
            estimated_net_energy,
            energy_consumption,
            peak_motor_rpm,
            peak_motor_torque,
            peak_motor_power,
            motor_efficiency,
            inverter_efficiency,
            gearbox_efficiency,
            overall_efficiency,
            wheel_output_power
        ]
    })

    drive_cycle_report = pd.DataFrame({
        "Time (seconds)": time_data,
        "Speed (km/h)": speed_data,
        "Distance (m)": distance_data,
        "Motor Energy (kWh)": energy_data
    })

    comparison_report = pd.concat(
        [
            mass_df.assign(Comparison="Vehicle Mass"),
            speed_df.assign(Comparison="Target Speed"),
            angle_df.assign(Comparison="Road Gradient")
        ],
        ignore_index=True,
        sort=False
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.download_button(
            "Download Summary CSV",
            report_data.to_csv(index=False).encode("utf-8"),
            "EV_Simulation_Summary.csv",
            "text/csv"
        )

    with col2:
        st.download_button(
            "Download Drive Cycle CSV",
            drive_cycle_report.to_csv(index=False).encode("utf-8"),
            "EV_Drive_Cycle_Data.csv",
            "text/csv"
        )

    with col3:
        st.download_button(
            "Download Comparison CSV",
            comparison_report.to_csv(index=False).encode("utf-8"),
            "EV_Performance_Comparison.csv",
            "text/csv"
        )

    st.divider()


    # =====================================================
    # 21. INTERACTIVE EV COMPONENT EXPLORER
    # =====================================================

    st.header("10. Interactive EV Component Explorer")

    st.write(
        "Click a component in the electric sedan illustration "
        "at the top of the dashboard to explore its function. "
        "The following section shows the corresponding simulated values."
    )

    ev_live_data = {
        "Battery Pack": {
            "description": (
                "Stores electrical energy and supplies DC power "
                "to the electric powertrain."
            ),
            "values": {
                "Battery Capacity": f"{battery_capacity:.2f} kWh",
                "Initial SOC": f"{initial_soc:.2f}%",
                "Final SOC": f"{final_soc:.2f}%",
                "Energy Used": f"{estimated_net_energy:.4f} kWh",
                "Remaining Energy": f"{remaining_energy:.4f} kWh"
            }
        },

        "Inverter": {
            "description": (
                "Converts battery-side DC electrical power into "
                "AC electrical power for the motor."
            ),
            "values": {
                "Inverter Efficiency": f"{inverter_efficiency}%",
                "DC Input Power": f"{inverter_input_power:.2f} kW",
                "Motor Electrical Input": f"{motor_electrical_input:.2f} kW",
                "Estimated Inverter Losses": f"{inverter_losses:.2f} kW"
            }
        },

        "Electric Motor": {
            "description": (
                "Converts electrical energy into mechanical "
                "rotational energy to drive the vehicle."
            ),
            "values": {
                "Peak Motor RPM": f"{peak_motor_rpm:.2f} RPM",
                "Peak Torque": f"{peak_motor_torque:.2f} Nm",
                "Peak Mechanical Power": f"{peak_motor_power:.2f} kW",
                "Motor Efficiency": f"{motor_efficiency}%"
            }
        },

        "Controller": {
            "description": (
                "Manages motor operation according to vehicle speed "
                "and driver demand. Its role is represented conceptually."
            ),
            "values": {
                "Target Speed": f"{target_speed} km/h",
                "Vehicle Mass": f"{vehicle_mass} kg",
                "Road Gradient": f"{road_angle} degrees",
                "Acceleration Time": f"{acceleration_time:.2f} seconds"
            }
        },

        "Gearbox": {
            "description": (
                "Transfers motor torque to the wheels through "
                "the selected gear ratio."
            ),
            "values": {
                "Gear Ratio": f"{gear_ratio:.2f}",
                "Gearbox Efficiency": f"{gearbox_efficiency}%",
                "Wheel RPM": f"{peak_motor_rpm / gear_ratio:.2f} RPM",
                "Wheel Torque": (
                    f"{peak_motor_torque * gear_ratio * gearbox_eff:.2f} Nm"
                ),
                "Estimated Gearbox Losses": f"{gearbox_losses:.2f} kW"
            }
        },

        "Wheels": {
            "description": (
                "Convert drivetrain torque into tractive force "
                "that moves the vehicle."
            ),
            "values": {
                "Wheel Radius": f"{wheel_radius:.2f} m",
                "Vehicle Speed": f"{peak_speed_kmh:.2f} km/h",
                "Distance Travelled": f"{distance_data[-1]:.2f} m",
                "Simulation Time": f"{time_data[-1]:.2f} seconds"
            }
        }
    }

    component_names = list(ev_live_data.keys())

    selected_component = st.selectbox(
        "Select a vehicle component",
        component_names,
        key="ev_component_selector"
    )

    component_info = ev_live_data[selected_component]

    st.subheader(selected_component)

    st.write(component_info["description"])

    component_df = pd.DataFrame(
        list(component_info["values"].items()),
        columns=["Parameter", "Simulated Value"]
    )

    st.dataframe(
        component_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # =====================================================
    # 22. MODEL LIMITATIONS
    # =====================================================

    st.caption(
        "This is a simplified mathematical EV model. "
        "Regenerative braking, energy consumption and power losses "
        "are estimates, not validated real-world vehicle measurements. "
        "The vehicle illustration is a conceptual representation."
    )
