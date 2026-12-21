
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="EV Powertrain Explorer",
    page_icon="🚙",
    layout="wide"
)

# ---------------- PAGE STYLING ----------------

st.markdown("""
<style>
.stApp {
    background-color: #08111f;
    color: white;
}
h1, h2, h3 {
    color: #eaf5ff;
}
p, li {
    color: #c6d9ec;
}
div.stButton > button {
    background: #142943;
    color: white;
    border: 1px solid #2586d9;
    border-radius: 10px;
    min-height: 50px;
}
div.stButton > button:hover {
    background: #0759a8;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.title("🚙 EV Powertrain Explorer")
st.caption("Interactive electric vehicle engineering and simulation platform")

st.divider()

# ---------------- COMPONENT DATA ----------------

components_data = {
    "Battery Pack": {
        "icon": "🔋",
        "purpose": "Stores electrical energy for vehicle operation.",
        "parts": [
            "Lithium-ion cells",
            "Battery modules",
            "Battery Management System (BMS)",
            "Cooling system",
            "Battery enclosure"
        ],
        "working": "The battery supplies DC electrical energy to the inverter. The BMS monitors battery conditions and helps manage safe operation.",
        "project": "Battery capacity, energy consumed, remaining energy and State of Charge (SOC).",
        "example": "48 kWh battery capacity"
    },

    "Inverter": {
        "icon": "⚡",
        "purpose": "Converts battery DC power into controlled AC power for the motor.",
        "parts": [
            "Power semiconductor switches",
            "Gate driver circuit",
            "DC-link capacitor",
            "Control circuit",
            "Heat sink"
        ],
        "working": "The inverter uses semiconductor switching to convert DC power into controlled AC power for the electric motor.",
        "project": "Inverter efficiency, input power, output power and power losses.",
        "example": "97% inverter efficiency"
    },

    "Electric Motor": {
        "icon": "⚙️",
        "purpose": "Converts electrical energy into mechanical energy.",
        "parts": [
            "Stator",
            "Rotor",
            "Motor shaft",
            "Bearings",
            "Cooling arrangement"
        ],
        "working": "Electromagnetic interaction between the stator and rotor produces torque and rotates the motor shaft.",
        "project": "Motor torque, RPM, mechanical power and electrical power.",
        "example": "250 Nm maximum torque"
    },

    "Controller": {
        "icon": "🧠",
        "purpose": "Coordinates the operation of the electric vehicle powertrain.",
        "parts": [
            "Vehicle Control Unit",
            "Motor control logic",
            "Sensor inputs",
            "Communication interface"
        ],
        "working": "The controller processes driver requests and vehicle information to coordinate motor and powertrain operation.",
        "project": "Target speed, simulation inputs and operating conditions.",
        "example": "Vehicle target speed: 60 km/h"
    },

    "Gearbox": {
        "icon": "🔩",
        "purpose": "Transfers motor torque to the wheels through gear reduction.",
        "parts": [
            "Reduction gears",
            "Input shaft",
            "Output shaft",
            "Bearings",
            "Gear housing"
        ],
        "working": "The gearbox reduces motor speed and increases the torque delivered to the wheels.",
        "project": "Gear ratio, wheel RPM and wheel torque.",
        "example": "9:1 gear ratio"
    },

    "Wheels": {
        "icon": "🛞",
        "purpose": "Transfer driving force from the drivetrain to the road.",
        "parts": [
            "Tyre",
            "Wheel rim",
            "Wheel hub",
            "Axle connection"
        ],
        "working": "The wheels rotate using torque delivered by the drivetrain and produce vehicle movement.",
        "project": "Wheel RPM, wheel radius and vehicle speed.",
        "example": "0.30 m wheel radius"
    }
}

# ---------------- COMPONENT SELECTION ----------------

if "selected_component" not in st.session_state:
    st.session_state.selected_component = "Battery Pack"

st.subheader("Explore the EV Powertrain")

component_columns = st.columns(3)

for index, name in enumerate(components_data):
    with component_columns[index % 3]:
        if st.button(
            f"{components_data[name]['icon']} {name}",
            key=f"select_{name}",
            use_container_width=True
        ):
            st.session_state.selected_component = name

# ---------------- SELECTED COMPONENT ----------------

selected = st.session_state.selected_component
data = components_data[selected]

st.divider()

st.subheader(f"{data['icon']} {selected}")

st.write(data["purpose"])

# ---------------- SUV CUTAWAY ----------------

st.subheader("🚙 Interactive Electric SUV Cutaway")
st.caption("Select a coloured marker on the vehicle to explore its components.")

vehicle_html = r"""
<!DOCTYPE html>
<html>
<head>
<style>
body {
    margin: 0;
    background: #081525;
    color: white;
    font-family: Arial, sans-serif;
}
.container {
    background: linear-gradient(145deg,#10243a,#071321);
    padding: 12px;
    border-radius: 15px;
}
svg {
    width: 100%;
    height: auto;
}
.hotspot {
    cursor: pointer;
    stroke: white;
    stroke-width: 3;
    transition: 0.2s;
}
.hotspot:hover {
    stroke: #ffffff;
    stroke-width: 7;
}
.label {
    font-size: 17px;
    font-weight: bold;
    fill: white;
    text-anchor: middle;
}
#info {
    background: #142943;
    border: 1px solid #2586d9;
    padding: 18px;
    border-radius: 12px;
    margin-top: 10px;
    min-height: 105px;
}
#title {
    color: #69c5ff;
    margin: 0 0 10px;
}
</style>
</head>

<body>
<div class="container">

<svg viewBox="0 0 1000 460"
     xmlns="http://www.w3.org/2000/svg">

<!-- SUV BODY -->
<path d="
M65 290
L90 210
Q110 175 205 165
L275 92
Q300 60 365 60
L690 60
Q755 60 810 115
L880 180
L940 215
L950 290
L915 325
L90 325 Z"
fill="#91aec7"
fill-opacity=".22"
stroke="#65baff"
stroke-width="6"/>

<!-- FRONT WINDSCREEN -->
<path d="
M215 163 L285 88
Q310 70 365 70
L440 70 L440 163 Z"
fill="#3284ba"
fill-opacity=".48"
stroke="#a6dcff"
stroke-width="3"/>

<!-- PASSENGER WINDOW -->
<path d="
M455 70 L680 70
Q735 75 785 145
L455 145 Z"
fill="#3284ba"
fill-opacity=".48"
stroke="#a6dcff"
stroke-width="3"/>

<!-- REAR WINDOW -->
<path d="
M700 77 Q750 85 790 145
L700 145 Z"
fill="#3284ba"
fill-opacity=".48"
stroke="#a6dcff"
stroke-width="3"/>

<!-- ROOF RAILS -->
<path d="M320 48 L700 48"
stroke="#d4edff"
stroke-width="7"
stroke-linecap="round"/>

<!-- FRONT AND REAR LIGHTS -->
<path d="M83 215 L140 205"
stroke="#e4f6ff" stroke-width="8"/>
<path d="M880 205 L925 220"
stroke="#ff5656" stroke-width="9"/>

<!-- WHEELS -->
<g fill="#101820" stroke="#91aec7" stroke-width="9">
<circle cx="245" cy="300" r="69"/>
<circle cx="775" cy="300" r="69"/>
</g>

<g fill="#536d85" stroke="#d7e9f5" stroke-width="4">
<circle cx="245" cy="300" r="30"/>
<circle cx="775" cy="300" r="30"/>
</g>

<!-- BATTERY PACK -->
<rect x="390" y="245" width="270" height="48"
rx="8" fill="#13a85d" stroke="#6affaa" stroke-width="4"/>

<g stroke="#b6ffd5" stroke-width="3">
<path d="M435 249 V289"/>
<path d="M480 249 V289"/>
<path d="M525 249 V289"/>
<path d="M570 249 V289"/>
<path d="M615 249 V289"/>
</g>

<!-- MOTOR -->
<rect x="270" y="220" width="100" height="65"
rx="12" fill="#167bd1" stroke="#69c6ff" stroke-width="4"/>

<circle cx="320" cy="252" r="22"
fill="none" stroke="#b6e6ff" stroke-width="5"/>

<!-- INVERTER -->
<rect x="390" y="175" width="95" height="50"
rx="7" fill="#db9b19" stroke="#ffe18a" stroke-width="4"/>

<!-- CONTROLLER -->
<rect x="590" y="175" width="95" height="50"
rx="7" fill="#8b55d6" stroke="#d9b7ff" stroke-width="4"/>

<!-- GEARBOX -->
<rect x="690" y="225" width="75" height="60"
rx="9" fill="#167b83" stroke="#83ffff" stroke-width="4"/>

<!-- CONNECTION LINES -->
<g stroke="#ff9b35" stroke-width="5" fill="none">
<path d="M485 200 L535 200 L535 245"/>
<path d="M590 200 L550 200 L550 245"/>
<path d="M390 265 L370 252"/>
</g>

<!-- CLICKABLE MARKERS -->
<g onclick="showPart('Battery Pack')">
<circle class="hotspot" cx="525" cy="268" r="19" fill="#00dc75"/>
<text class="label" x="525" y="365">BATTERY</text>
</g>

<g onclick="showPart('Electric Motor')">
<circle class="hotspot" cx="320" cy="252" r="19" fill="#168cff"/>
<text class="label" x="320" y="190">MOTOR</text>
</g>

<g onclick="showPart('Inverter')">
<circle class="hotspot" cx="435" cy="200" r="18" fill="#ffb52d"/>
<text class="label" x="435" y="150">INVERTER</text>
</g>

<g onclick="showPart('Controller')">
<circle class="hotspot" cx="635" cy="200" r="18" fill="#b77cff"/>
<text class="label" x="635" y="150">CONTROLLER</text>
</g>

<g onclick="showPart('Gearbox')">
<circle class="hotspot" cx="725" cy="252" r="18" fill="#00d9d9"/>
<text class="label" x="725" y="365">GEARBOX</text>
</g>

<g onclick="showPart('Wheels')">
<circle class="hotspot" cx="775" cy="300" r="18" fill="#bd83ff"/>
<text class="label" x="775" y="410">WHEELS</text>
</g>

</svg>

<div id="info">
<h2 id="title">Select a component</h2>
<p id="description">
Click any coloured marker on the electric SUV.
</p>
<p id="internal"></p>
</div>

</div>

<script>
const parts = {
"Battery Pack": {
description: "Stores DC electrical energy and supplies power to the inverter.",
internal: "Lithium-ion cells | Modules | BMS | Cooling system | Enclosure"
},
"Electric Motor": {
description: "Converts electrical energy into mechanical torque and rotation.",
internal: "Stator | Rotor | Shaft | Bearings | Cooling system"
},
"Inverter": {
description: "Converts DC power from the battery into controlled AC power.",
internal: "Semiconductor switches | Gate drivers | DC-link capacitor | Heat sink"
},
"Controller": {
description: "Coordinates the operation of the electric vehicle powertrain.",
internal: "Vehicle Control Unit | Sensors | Motor control logic | Communication"
},
"Gearbox": {
description: "Reduces motor speed and increases torque delivered to the wheels.",
internal: "Reduction gears | Input shaft | Output shaft | Bearings"
},
"Wheels": {
description: "Transfer the driving force from the drivetrain to the road.",
internal: "Tyre | Rim | Wheel hub | Axle connection"
}
};

function showPart(name) {
    const item = parts[name];

    document.getElementById("title").innerText = name;
    document.getElementById("description").innerText =
        "Function: " + item.description;
    document.getElementById("internal").innerText =
        "Internal structure: " + item.internal;
}
</script>

</body>
</html>
"""

components.html(vehicle_html, height=650, scrolling=False)

# ---------------- INTERNAL DETAILS ----------------

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("🔍 Internal Structure")

    for part in data["parts"]:
        st.markdown(f"- {part}")

with right:
    st.subheader("⚙️ Working Principle")
    st.write(data["working"])

    st.subheader("📊 Project Connection")
    st.write(data["project"])

    st.info(f"Example: {data['example']}")

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "EV Powertrain & Vehicle Performance Simulator | "
    "Educational engineering model"
)

