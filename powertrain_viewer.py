import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import base64
import pandas as pd

from battery_model import calculate_battery_soc
from motor_model import calculate_motor_power
from inverter_model import calculate_inverter_power
from drivetrain_model import calculate_drivetrain
from drive_cycle import simulate_drive_cycle


st.set_page_config(
    page_title="EV Powertrain 3D Simulator",
    page_icon="⚡",
    layout="wide"
)

MODEL_PATH = Path(__file__).resolve().parent / "assets" / "electric_sedan.glb"


# --------------------------------------------------
# PAGE DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.block-container {
    max-width: 1600px;
    padding-top: 1rem;
    padding-bottom: 0.5rem;
}

.stApp {
    background: #070d17;
    color: #f4f7fb;
}

h1, h2, h3 {
    color: #e8f4ff;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg,#142338,#0b1422);
    border: 1px solid #29445f;
    border-radius: 14px;
    padding: 18px;
    min-height: 115px;
}

div[data-testid="stMetricLabel"] {
    color: #a9c3d9;
}

div[data-testid="stMetricValue"] {
    color: #70d5ff;
}

div[data-testid="stExpander"] {
    background: #101b2b;
    border: 1px solid #29445f;
    border-radius: 12px;
}

section[data-testid="stSidebar"] {
    background: #0b1422;
}

hr {
    border-color: #29445f;
}

div[data-testid="stButton"] button {
    border-radius: 9px;
}
</style>
""", unsafe_allow_html=True)


st.title("⚡ EV Powertrain — Interactive 3D Simulator")

st.caption(
    "Explore the electric vehicle, inspect its powertrain "
    "and simulate its performance."
)


# --------------------------------------------------
# SIMULATION INPUTS
# --------------------------------------------------

st.sidebar.title("EV Simulation Parameters")

with st.sidebar.form("ev_simulation_form"):

    st.subheader("Battery")

    capacity = st.number_input(
        "Battery capacity (kWh)",
        min_value=1.0,
        value=60.0,
        step=1.0
    )

    initial_soc = st.slider(
        "Initial battery SOC (%)",
        1, 100, 80
    )

    simulation_time = st.number_input(
        "Simulation time (hours)",
        min_value=0.01,
        value=0.5,
        step=0.1
    )

    st.subheader("Motor")

    torque = st.number_input(
        "Motor torque (Nm)",
        min_value=1.0,
        value=150.0,
        step=10.0
    )

    rpm = st.number_input(
        "Motor RPM",
        min_value=1.0,
        value=3000.0,
        step=100.0
    )

    motor_efficiency = st.slider(
        "Motor efficiency (%)",
        1, 100, 90
    )

    st.subheader("Inverter")

    inverter_efficiency = st.slider(
        "Inverter efficiency (%)",
        1, 100, 97
    )

    st.subheader("Drivetrain")

    gear_ratio = st.number_input(
        "Gear ratio",
        min_value=0.1,
        value=9.0,
        step=0.5
    )

    wheel_radius = st.number_input(
        "Wheel radius (m)",
        min_value=0.01,
        value=0.3,
        step=0.01
    )

    gearbox_efficiency = st.slider(
        "Gearbox efficiency (%)",
        1, 100, 95
    )

    regen_efficiency = st.slider(
        "Regenerative braking recovery efficiency (%)",
        1, 100, 65
    )

    apply_parameters = st.form_submit_button(
        "Apply Parameters",
        type="primary",
        use_container_width=True
    )


# --------------------------------------------------
# PYTHON SIMULATION MODELS
# --------------------------------------------------

def run_ev_calculations():

    angular_velocity, mechanical, motor_electrical, motor_losses = (
        calculate_motor_power(
            torque,
            rpm,
            motor_efficiency
        )
    )

    inverter_dc = motor_electrical / (inverter_efficiency / 100)

    ac_power, inverter_losses = calculate_inverter_power(
        inverter_dc,
        inverter_efficiency
    )

    energy, remaining, final_soc = calculate_battery_soc(
        capacity,
        initial_soc,
        inverter_dc,
        simulation_time
    )

    wheel_rpm, wheel_torque, speed = calculate_drivetrain(
        rpm,
        torque,
        gear_ratio,
        wheel_radius,
        gearbox_efficiency
    )

    estimated_regen_energy = (
        mechanical * simulation_time * regen_efficiency / 100
    )

    return {
        "angular_velocity": angular_velocity,
        "mechanical": mechanical,
        "motor_electrical": motor_electrical,
        "motor_losses": motor_losses,
        "inverter_dc": inverter_dc,
        "ac_power": ac_power,
        "inverter_losses": inverter_losses,
        "energy": energy,
        "remaining": remaining,
        "final_soc": final_soc,
        "wheel_rpm": wheel_rpm,
        "wheel_torque": wheel_torque,
        "speed": speed,
        "regen_energy": estimated_regen_energy
    }


if "ev_results" not in st.session_state:
    try:
        st.session_state.ev_results = run_ev_calculations()
    except Exception as error:
        st.error(f"Initial simulation error: {error}")
        st.stop()


# --------------------------------------------------
# 3D VEHICLE VIEWER
# --------------------------------------------------

st.markdown("## Interactive 3D Electric Vehicle")

st.caption(
    "Rotate and zoom the vehicle. Select a visible powertrain "
    "component in Cutaway View to inspect it."
)

if not MODEL_PATH.exists():
    st.error(f"3D car model not found: {MODEL_PATH}")
    st.stop()

with open(MODEL_PATH, "rb") as f:
    model_data = base64.b64encode(f.read()).decode("utf-8")


html_code = r"""
<!DOCTYPE html>
<html>
<head>

<meta charset="UTF-8">

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #070b13;
    color: #f4f7fb;
    font-family: Arial, sans-serif;
    overflow: hidden;
}

#viewer {
    width: 100%;
    height: 665px;
    position: relative;

    background: radial-gradient(
        ellipse at 50% 48%,
        #26364b 0%,
        #121d2d 48%,
        #080d17 100%
    );

    border: 1px solid #24364c;
    border-radius: 13px;
    overflow: hidden;
}

canvas {
    display: block;
    width: 100%;
    height: 100%;
}

#toolbar {
    position: absolute;
    z-index: 5;
    top: 12px;
    left: 12px;
    right: 12px;

    display: flex;
    flex-wrap: wrap;
    gap: 7px;

    pointer-events: none;
}

button {
    background: #1b293b;
    border: 1px solid #43566d;
    color: #f4f7fb;

    border-radius: 8px;
    padding: 10px 12px;

    font-size: 12px;
    cursor: pointer;

    transition: 0.2s;
    pointer-events: auto;
}

button:hover {
    background: #304b65;
    border-color: #8bd6f0;
}

button.active {
    background: #176080;
    border-color: #8bd6f0;
}

.zoom-button {
    width: 39px;
    height: 39px;

    padding: 0;
    font-size: 24px;
    font-weight: bold;

    background: #173c55;
    border: 1px solid #75c8ed;
}

#zoomLabel {
    display: flex;
    align-items: center;

    padding: 0 10px;

    border-radius: 8px;
    background: rgba(5,10,18,0.9);

    border: 1px solid #40516a;
    color: #c9d9e9;
    font-size: 12px;
}

#flowBtn {
    background: #075b79;
    border-color: #42cfff;
}

#flowBtn.active {
    background: #087da5;
    border-color: #8ce5ff;
}

#regenBtn {
    background: #61421b;
    border-color: #e6a64d;
}

#regenBtn.active {
    background: #a66b1d;
    border-color: #ffd18b;
}

#status {
    position: absolute;
    bottom: 10px;
    left: 12px;
    z-index: 5;

    background: rgba(5,10,18,0.9);
    border: 1px solid #354961;
    border-radius: 8px;

    padding: 8px 11px;
    font-size: 11px;
    color: #c9d9e9;

    pointer-events: none;
}

#componentPopup {
    display: none;

    position: absolute;
    z-index: 10;

    width: 225px;
    max-width: 42%;

    padding: 11px 13px;

    background: rgba(5,14,25,0.96);

    border: 1px solid #63c8ed;
    border-radius: 10px;

    box-shadow: 0 8px 25px rgba(0,0,0,0.5);

    pointer-events: none;
}

#popupName {
    color: #8de0ff;
    font-size: 14px;
    font-weight: bold;
    margin-bottom: 5px;
}

#popupDescription {
    color: #e0eaf3;
    font-size: 11px;
    line-height: 1.4;
}

@media(max-width: 700px) {

    #viewer {
        height: 620px;
    }

    #toolbar {
        gap: 5px;
    }

    button {
        padding: 8px;
        font-size: 10px;
    }

    #componentPopup {
        width: 190px;
    }
}

</style>
</head>

<body>

<div id="viewer">

    <div id="toolbar">

        <button id="normalBtn" class="active">
            Normal Car View
        </button>

        <button id="cutawayBtn">
            Installed Cutaway
        </button>

        <button id="transparentBtn">
            Transparent Body: OFF
        </button>

        <button id="flowBtn">
            ▶ Start Energy Flow
        </button>

        <button id="regenBtn">
            Regenerative Braking
        </button>

        <button id="zoomInBtn" class="zoom-button">
            +
        </button>

        <button id="zoomOutBtn" class="zoom-button">
            −
        </button>

        <div id="zoomLabel">
            100%
        </div>

        <button id="resetBtn">
            Reset View
        </button>

    </div>

    <div id="componentPopup">
        <div id="popupName"></div>
        <div id="popupDescription"></div>
    </div>

    <div id="status">
        Loading 3D vehicle...
    </div>

</div>


<script type="importmap">
{
    "imports": {
        "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js",
        "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"
    }
}
</script>


<script type="module">

import * as THREE from "three";

import {
    OrbitControls
} from "three/addons/controls/OrbitControls.js";

import {
    GLTFLoader
} from "three/addons/loaders/GLTFLoader.js";


const MODEL_DATA = "MODEL_PLACEHOLDER";

const viewer = document.getElementById("viewer");

const statusText = document.getElementById("status");

const popup = document.getElementById("componentPopup");


/* SCENE */

const scene = new THREE.Scene();

scene.background = new THREE.Color(0x111a29);


const camera = new THREE.PerspectiveCamera(
    38,
    viewer.clientWidth / viewer.clientHeight,
    0.01,
    1000
);

const INITIAL_CAMERA_POSITION = new THREE.Vector3(
    6.5, 3.4, 7
);

camera.position.copy(INITIAL_CAMERA_POSITION);


const renderer = new THREE.WebGLRenderer({
    antialias: true
});

renderer.setPixelRatio(
    Math.min(window.devicePixelRatio, 2)
);

renderer.setSize(
    viewer.clientWidth,
    viewer.clientHeight
);

renderer.outputColorSpace = THREE.SRGBColorSpace;

renderer.toneMapping = THREE.ACESFilmicToneMapping;

renderer.toneMappingExposure = 1.25;

viewer.appendChild(renderer.domElement);


const controls = new OrbitControls(
    camera,
    renderer.domElement
);

controls.enableDamping = true;

controls.dampingFactor = 0.07;

controls.enableZoom = true;

controls.zoomSpeed = 1.2;

controls.rotateSpeed = 0.8;

controls.panSpeed = 0.8;

controls.minDistance = 2;

controls.maxDistance = 30;

controls.target.set(0, 0.85, 0);


/* INTRO ROTATION */

let introRotationActive = false;

let introRotationStart = null;

const INTRO_ROTATION_DURATION = 4000;

const INTRO_ROTATION_AMOUNT = Math.PI * 2;

controls.enabled = false;


/* LIGHTING */

scene.add(
    new THREE.HemisphereLight(
        0xddeeff,
        0x263345,
        1.8
    )
);


const keyLight = new THREE.DirectionalLight(
    0xffffff,
    2.8
);

keyLight.position.set(5, 9, 7);

scene.add(keyLight);


const fillLight = new THREE.DirectionalLight(
    0x83baff,
    1.3
);

fillLight.position.set(-6, 4, -5);

scene.add(fillLight);


const rimLight = new THREE.DirectionalLight(
    0xffffff,
    1.1
);

rimLight.position.set(0, 5, -8);

scene.add(rimLight);


/* GROUND */

const ground = new THREE.Mesh(
    new THREE.PlaneGeometry(200, 200),

    new THREE.MeshStandardMaterial({
        color: 0x172131,
        roughness: 0.9
    })
);

ground.rotation.x = -Math.PI / 2;

ground.position.y = -0.04;

scene.add(ground);


/* VEHICLE GROUPS */

const vehicleGroup = new THREE.Group();

scene.add(vehicleGroup);


const componentGroup = new THREE.Group();

vehicleGroup.add(componentGroup);

componentGroup.visible = false;


const flowGroup = new THREE.Group();

vehicleGroup.add(flowGroup);

flowGroup.visible = false;


let flowSegments = [];

let flowActive = false;

let regenMode = false;

let flowElapsed = 0;

let carObject = null;

let transparent = false;

let componentObjects = {};


const raycaster = new THREE.Raycaster();

const pointer = new THREE.Vector2();


/* COMPONENT INFORMATION */

const componentInfo = {

    battery: {
        name: "High-voltage Battery Pack",
        description:
            "Stores electrical energy and supplies DC power to the EV."
    },

    motor: {
        name: "Electric Traction Motor",
        description:
            "Converts electrical energy into mechanical torque to drive the wheels."
    },

    inverter: {
        name: "Power Inverter",
        description:
            "Converts battery DC power into controlled AC power for the motor."
    },

    controller: {
        name: "Motor Controller",
        description:
            "Coordinates motor operation and manages torque commands."
    },

    gearbox: {
        name: "Reduction Gearbox",
        description:
            "Reduces motor speed and transfers torque to the driven wheels."
    }

};


const componentOrder = [
    "battery",
    "motor",
    "inverter",
    "controller",
    "gearbox"
];


/* MATERIALS */

function material(
    color,
    metalness = 0.4,
    roughness = 0.35
) {

    return new THREE.MeshStandardMaterial({
        color,
        metalness,
        roughness
    });

}


const darkMetal = material(0x263747, 0.8, 0.3);

const silverMetal = material(0x9baab7, 0.8, 0.25);

const blueMetal = material(0x286d9d, 0.65, 0.3);

const batteryBlue = material(0x69bce8, 0.45, 0.25);

const copper = material(0xc8793e, 0.8, 0.25);

const blackMetal = material(0x111a25, 0.7, 0.3);

const goldMetal = material(0xc6a34c, 0.7, 0.3);


/* GEOMETRY HELPERS */

function addBox(
    parent,
    name,
    size,
    position,
    mat
) {

    const mesh = new THREE.Mesh(
        new THREE.BoxGeometry(...size),
        mat
    );

    mesh.name = name;

    mesh.position.set(...position);

    mesh.castShadow = true;

    mesh.receiveShadow = true;

    parent.add(mesh);

    return mesh;

}


function addCylinder(
    parent,
    name,
    radius,
    height,
    position,
    mat,
    rotation = [0, 0, 0]
) {

    const mesh = new THREE.Mesh(
        new THREE.CylinderGeometry(
            radius,
            radius,
            height,
            40
        ),
        mat
    );

    mesh.name = name;

    mesh.position.set(...position);

    mesh.rotation.set(...rotation);

    mesh.castShadow = true;

    mesh.receiveShadow = true;

    parent.add(mesh);

    return mesh;

}


function addSphere(
    parent,
    name,
    radius,
    position,
    mat
) {

    const mesh = new THREE.Mesh(
        new THREE.SphereGeometry(
            radius,
            20,
            14
        ),
        mat
    );

    mesh.name = name;

    mesh.position.set(...position);

    parent.add(mesh);

    return mesh;

}


/* INVISIBLE CLICK TARGETS */

function addClickTarget(group, size) {

    const hitMaterial = new THREE.MeshBasicMaterial({

        transparent: true,

        opacity: 0,

        colorWrite: false,

        depthWrite: false,

        side: THREE.DoubleSide

    });


    const hitTarget = new THREE.Mesh(

        new THREE.BoxGeometry(
            size[0],
            size[1],
            size[2]
        ),

        hitMaterial

    );


    hitTarget.name = group.name + "_click_target";

    hitTarget.userData.isClickTarget = true;

    hitTarget.renderOrder = 100;

    group.add(hitTarget);

}


/* COMPONENT GROUP CREATION */

function makeComponent(name) {

    const group = new THREE.Group();

    group.name = name;

    componentGroup.add(group);

    componentObjects[name] = group;

    return group;

}


/* BATTERY */

function buildBattery(group, L, W, H) {

    const length = L * 0.43;

    const width = W * 0.62;

    const height = H * 0.17;


    addBox(
        group,
        "Battery enclosure",
        [length, height, width],
        [0, 0, 0],
        darkMetal
    );


    addBox(
        group,
        "Battery tray",
        [length * 0.94, height * 0.13, width * 0.92],
        [0, height * 0.56, 0],
        silverMetal
    );


    for (let i = 0; i < 8; i++) {

        const x = -length * 0.39 + i * (length * 0.88 / 8);

        addBox(
            group,
            "Battery module",
            [length * 0.095, height * 0.60, width * 0.78],
            [x, height * 0.12, 0],
            batteryBlue
        );

    }


    for (let i = 0; i < 6; i++) {

        const x = -length * 0.40 + i * length * 0.16;

        addBox(
            group,
            "Battery cooling channel",
            [length * 0.025, height * 0.72, width * 0.90],
            [x, height * 0.08, 0],
            silverMetal
        );

    }


    addClickTarget(
        group,
        [length * 1.05, height * 1.8, width * 1.10]
    );

}


/* MOTOR */

function buildMotor(group, L, W, H) {

    const radius = Math.min(
        H * 0.16,
        W * 0.16
    );

    const motorLength = L * 0.16;


    addCylinder(
        group,
        "Motor housing",
        radius,
        motorLength,
        [0, 0, 0],
        darkMetal,
        [0, 0, Math.PI / 2]
    );


    addCylinder(
        group,
        "Motor end cover",
        radius * 0.91,
        motorLength * 0.10,
        [-motorLength * 0.53, 0, 0],
        silverMetal,
        [0, 0, Math.PI / 2]
    );


    addCylinder(
        group,
        "Motor end cover",
        radius * 0.91,
        motorLength * 0.10,
        [motorLength * 0.53, 0, 0],
        silverMetal,
        [0, 0, Math.PI / 2]
    );


    addCylinder(
        group,
        "Motor shaft",
        radius * 0.15,
        motorLength * 1.45,
        [motorLength * 0.70, 0, 0],
        silverMetal,
        [0, 0, Math.PI / 2]
    );


    for (let i = 0; i < 8; i++) {

        const x = -motorLength * 0.38 + i * motorLength * 0.105;

        addCylinder(
            group,
            "Motor cooling rib",
            radius * 1.03,
            motorLength * 0.035,
            [x, 0, 0],
            silverMetal,
            [0, 0, Math.PI / 2]
        );

    }


    for (let i = 0; i < 3; i++) {

        const angle = i * Math.PI * 2 / 3;

        addSphere(
            group,
            "Copper winding detail",
            radius * 0.22,
            [
                0,
                Math.cos(angle) * radius * 0.52,
                Math.sin(angle) * radius * 0.52
            ],
            copper
        );

    }


    addBox(
        group,
        "Motor mounting base",
        [
            motorLength * 1.35,
            radius * 0.20,
            radius * 1.65
        ],
        [0, -radius * 1.05, 0],
        darkMetal
    );


    addClickTarget(
        group,
        [
            motorLength * 1.55,
            radius * 2.8,
            radius * 2.8
        ]
    );

}


/* INVERTER */

function buildInverter(group, L, W, H) {

    const length = L * 0.15;

    const width = W * 0.30;

    const height = H * 0.15;


    addBox(
        group,
        "Inverter housing",
        [length, height, width],
        [0, 0, 0],
        blueMetal
    );


    addBox(
        group,
        "Inverter upper cover",
        [length * 0.95, height * 0.16, width * 0.94],
        [0, height * 0.56, 0],
        silverMetal
    );


    for (let i = 0; i < 9; i++) {

        const x = -length * 0.41 + i * length * 0.103;

        addBox(
            group,
            "Inverter cooling fin",
            [length * 0.035, height * 0.28, width * 0.85],
            [x, height * 0.75, 0],
            darkMetal
        );

    }


    for (let i = 0; i < 3; i++) {

        addBox(
            group,
            "Inverter electrical connector",
            [length * 0.12, height * 0.23, width * 0.13],
            [
                -length * 0.30 + i * length * 0.30,
                -height * 0.30,
                width * 0.58
            ],
            goldMetal
        );

    }


    addClickTarget(
        group,
        [
            length * 1.35,
            height * 2.5,
            width * 1.35
        ]
    );

}


/* MOTOR CONTROLLER */

function buildController(group, L, W, H) {

    const length = L * 0.12;

    const width = W * 0.25;

    const height = H * 0.11;


    addBox(
        group,
        "Motor controller enclosure",
        [length, height, width],
        [0, 0, 0],
        blackMetal
    );


    addBox(
        group,
        "Controller top panel",
        [length * 0.92, height * 0.12, width * 0.92],
        [0, height * 0.55, 0],
        silverMetal
    );


    for (let i = 0; i < 4; i++) {

        addBox(
            group,
            "Controller connector",
            [length * 0.11, height * 0.22, width * 0.12],
            [
                -length * 0.32 + i * length * 0.21,
                -height * 0.30,
                width * 0.58
            ],
            goldMetal
        );

    }


    addClickTarget(
        group,
        [
            length * 1.40,
            height * 2.8,
            width * 1.40
        ]
    );

}


/* GEARBOX */

function buildGearbox(group, L, W, H) {

    const length = L * 0.13;

    const width = W * 0.26;

    const height = H * 0.18;


    addBox(
        group,
        "Gearbox casing",
        [length, height, width],
        [0, 0, 0],
        darkMetal
    );


    addCylinder(
        group,
        "Gearbox input shaft",
        height * 0.16,
        length * 0.45,
        [-length * 0.65, 0, 0],
        silverMetal,
        [0, 0, Math.PI / 2]
    );


    addCylinder(
        group,
        "Gearbox output shaft",
        height * 0.17,
        length * 0.45,
        [length * 0.65, 0, 0],
        silverMetal,
        [0, 0, Math.PI / 2]
    );


    addCylinder(
        group,
        "Internal reduction gear detail",
        height * 0.31,
        width * 0.45,
        [0, 0, 0],
        goldMetal
    );


    addCylinder(
        group,
        "Gearbox side cover",
        height * 0.38,
        width * 0.12,
        [0, 0, width * 0.48],
        silverMetal
    );


    addClickTarget(
        group,
        [
            length * 1.75,
            height * 2.5,
            width * 1.35
        ]
    );

}


/* COMPONENT POSITIONING */

let vehicleLongAxis = "z";

let vehicleLength = 0;

let vehicleWidth = 0;

let vehicleBaseY = 0;


function positionComponent(
    group,
    longitudinal,
    lateral,
    vertical,
    longAxis
) {

    if (longAxis === "x") {

        group.position.set(
            longitudinal,
            vertical,
            lateral
        );

    } else {

        group.position.set(
            lateral,
            vertical,
            longitudinal
        );

    }

}


function createPowertrain() {

    const box = new THREE.Box3().setFromObject(carObject);

    const size = box.getSize(new THREE.Vector3());

    const L = Math.max(size.x, size.z);

    const W = Math.min(size.x, size.z);

    const H = size.y;

    const longAxis = size.x >= size.z ? "x" : "z";


    vehicleLongAxis = longAxis;

    vehicleLength = L;

    vehicleWidth = W;


    const baseY = box.min.y + H * 0.27;

    vehicleBaseY = baseY;


    const battery = makeComponent("battery");

    buildBattery(battery, L, W, H);

    positionComponent(
        battery,
        0,
        0,
        baseY,
        longAxis
    );


    const motor = makeComponent("motor");

    buildMotor(motor, L, W, H);

    positionComponent(
        motor,
        -L * 0.34,
        0,
        baseY + H * 0.10,
        longAxis
    );


    const gearbox = makeComponent("gearbox");

    buildGearbox(gearbox, L, W, H);

    positionComponent(
        gearbox,
        -L * 0.43,
        0,
        baseY + H * 0.09,
        longAxis
    );


    const inverter = makeComponent("inverter");

    buildInverter(inverter, L, W, H);

    positionComponent(
        inverter,
        -L * 0.25,
        -W * 0.24,
        baseY + H * 0.11,
        longAxis
    );


    const controller = makeComponent("controller");

    buildController(controller, L, W, H);

    positionComponent(
        controller,
        -L * 0.25,
        W * 0.24,
        baseY + H * 0.11,
        longAxis
    );

}


/* COMPONENT HIGHLIGHTING */

function highlightComponent(selectedKey) {

    componentOrder.forEach(key => {

        const group = componentObjects[key];

        if (!group) return;


        group.traverse(object => {

            if (!object.isMesh) return;

            if (object.userData.isClickTarget) return;


            const mats = Array.isArray(object.material)
                ? object.material
                : [object.material];


            mats.forEach(mat => {

                if (!mat.emissive) return;

                if (key === selectedKey) {

                    mat.emissive.setHex(0x087da5);

                    mat.emissiveIntensity = 0.75;

                } else {

                    mat.emissive.setHex(0x000000);

                    mat.emissiveIntensity = 0;

                }

            });

        });

    });

}


/* COMPONENT POPUP */

function showComponentPopup(key, worldPosition) {

    const data = componentInfo[key];

    if (!data) return;


    highlightComponent(key);


    document.getElementById("popupName").textContent =
        data.name;

    document.getElementById("popupDescription").textContent =
        data.description;


    const projected = worldPosition.clone().project(camera);


    const x = (
        projected.x * 0.5 + 0.5
    ) * viewer.clientWidth;


    const y = (
        -projected.y * 0.5 + 0.5
    ) * viewer.clientHeight;


    const popupWidth = 225;

    const popupHeight = 90;


    let left = x + 20;

    let top = y - popupHeight / 2;


    if (left + popupWidth > viewer.clientWidth - 10) {

        left = x - popupWidth - 20;

    }


    left = Math.max(
        10,
        Math.min(
            left,
            viewer.clientWidth - popupWidth - 10
        )
    );


    top = Math.max(
        70,
        Math.min(
            top,
            viewer.clientHeight - popupHeight - 15
        )
    );


    popup.style.left = left + "px";

    popup.style.top = top + "px";

    popup.style.display = "block";

}


function hideComponentPopup() {

    popup.style.display = "none";

}


/* IDENTIFY SELECTED COMPONENT */

function getComponentKeyFromObject(object) {

    let current = object;

    while (
        current &&
        current !== componentGroup
    ) {

        if (componentOrder.includes(current.name)) {

            return current.name;

        }

        current = current.parent;

    }

    return null;

}


/* COMPONENT CLICK DETECTION */

renderer.domElement.addEventListener(
    "pointerdown",
    event => {

        if (!componentGroup.visible) return;


        const rect = renderer.domElement.getBoundingClientRect();


        pointer.x =
            ((event.clientX - rect.left) / rect.width) * 2 - 1;

        pointer.y =
            -((event.clientY - rect.top) / rect.height) * 2 + 1;


        raycaster.setFromCamera(pointer, camera);


        const meshes = [];


        componentGroup.traverse(object => {

            if (object.isMesh) {

                meshes.push(object);

            }

        });


        const hits = raycaster.intersectObjects(
            meshes,
            false
        );


        if (hits.length > 0) {

            const hit = hits[0];

            const key = getComponentKeyFromObject(
                hit.object
            );


            if (key) {

                showComponentPopup(
                    key,
                    hit.point
                );

            }

        }

    }
);


/* TRANSPARENCY */

function setBodyTransparency(enabled) {

    transparent = enabled;

    if (!carObject) return;


    carObject.traverse(object => {

        if (!object.isMesh) return;


        if (!object.userData.originalMaterials) {

            const mats = Array.isArray(object.material)
                ? object.material
                : [object.material];

            object.userData.originalMaterials =
                mats.map(m => m.clone());

        }


        const name = (

            object.name + " " +

            (
                Array.isArray(object.material)

                ? object.material.map(m => m.name).join(" ")

                : object.material.name
            )

        ).toLowerCase();


        const isBody =

            name.includes("body shell") ||

            name.includes("four-door") ||

            name.includes("glasshouse") ||

            name.includes("roof panel") ||

            name.includes("body paint");


        const changed =
            object.userData.originalMaterials.map(original => {

                const m = original.clone();


                if (enabled && isBody) {

                    m.transparent = true;

                    m.opacity = 0.12;

                    m.depthWrite = false;

                    m.side = THREE.DoubleSide;

                }


                return m;

            });


        object.material = Array.isArray(object.material)
            ? changed
            : changed[0];

    });


    document.getElementById("transparentBtn").textContent =
        "Transparent Body: " + (enabled ? "ON" : "OFF");

}


/* ENERGY FLOW */

function getComponentCenter(key) {

    const position = new THREE.Vector3();

    const group = componentObjects[key];

    group.updateWorldMatrix(true, true);

    group.getWorldPosition(position);

    return position;

}


function makeWheelPosition(side) {

    const longitudinal = -vehicleLength * 0.40;

    const lateral = side * vehicleWidth * 0.37;


    if (vehicleLongAxis === "x") {

        return new THREE.Vector3(
            longitudinal,
            vehicleBaseY,
            lateral
        );

    }


    return new THREE.Vector3(
        lateral,
        vehicleBaseY,
        longitudinal
    );

}


function createFlowCurve(start, end) {

    const middle = new THREE.Vector3()
        .addVectors(start, end)
        .multiplyScalar(0.5);

    middle.y += 0.16;


    return new THREE.CatmullRomCurve3([
        start,
        middle,
        end
    ]);

}


function createFlowSegment(start, end) {

    const curve = createFlowCurve(start, end);


    const tube = new THREE.Mesh(

        new THREE.TubeGeometry(
            curve,
            32,
            0.012,
            8,
            false
        ),

        new THREE.MeshBasicMaterial({
            color: 0x38cfff,
            transparent: true,
            opacity: 0.65
        })

    );


    flowGroup.add(tube);


    const particles = [];


    for (let i = 0; i < 4; i++) {

        const particle = new THREE.Mesh(

            new THREE.SphereGeometry(
                0.035,
                16,
                12
            ),

            new THREE.MeshBasicMaterial({
                color: 0x75e5ff
            })

        );


        flowGroup.add(particle);

        particles.push({
            mesh: particle,
            offset: i / 4
        });

    }


    flowSegments.push({
        curve,
        tube,
        particles
    });

}


function createEnergyFlow() {

    flowGroup.clear();

    flowSegments = [];


    const battery = getComponentCenter("battery");

    const inverter = getComponentCenter("inverter");

    const motor = getComponentCenter("motor");

    const gearbox = getComponentCenter("gearbox");


    const rearAxle = gearbox.clone();

    const leftWheel = makeWheelPosition(-1);

    const rightWheel = makeWheelPosition(1);


    createFlowSegment(battery, inverter);

    createFlowSegment(inverter, motor);

    createFlowSegment(motor, gearbox);

    createFlowSegment(gearbox, rearAxle);

    createFlowSegment(rearAxle, leftWheel);

    createFlowSegment(rearAxle, rightWheel);


    flowGroup.visible = flowActive;

}


function updateFlowAnimation(delta) {

    if (
        !flowActive ||
        flowSegments.length === 0
    ) return;


    flowElapsed += delta;

    const speed = 0.42;


    flowSegments.forEach(segment => {

        segment.particles.forEach(particle => {

            let progress = (
                flowElapsed * speed + particle.offset
            ) % 1;


            if (regenMode) {

                progress = 1 - progress;

            }


            particle.mesh.position.copy(
                segment.curve.getPointAt(progress)
            );

        });

    });

}


function updateFlowAppearance() {

    const lineColor = regenMode
        ? 0xffa83d
        : 0x38cfff;

    const particleColor = regenMode
        ? 0xffd078
        : 0x75e5ff;


    flowSegments.forEach(segment => {

        segment.tube.material.color.setHex(lineColor);


        segment.particles.forEach(particle => {

            particle.mesh.material.color.setHex(
                particleColor
            );

        });

    });

}


function updateFlowButtons() {

    const flowButton = document.getElementById("flowBtn");

    const regenButton = document.getElementById("regenBtn");


    flowButton.textContent = flowActive

        ? "Ⅱ Pause Energy Flow"

        : "▶ Start Energy Flow";


    flowButton.classList.toggle(
        "active",
        flowActive
    );


    regenButton.classList.toggle(
        "active",
        regenMode
    );


    flowGroup.visible = flowActive;

}


function startEnergyFlow() {

    if (!carObject) return;


    flowActive = true;

    componentGroup.visible = true;

    setBodyTransparency(true);

    hideComponentPopup();


    document.getElementById("normalBtn")
        .classList.remove("active");

    document.getElementById("cutawayBtn")
        .classList.add("active");


    updateFlowButtons();


    statusText.textContent = regenMode

        ? "Regenerative braking | Energy returning towards battery"

        : "Traction mode | Battery → Inverter → Motor → Gearbox → Wheels";

}


/* ENERGY FLOW BUTTONS */

document.getElementById("flowBtn")
    .addEventListener("click", () => {

        if (!flowActive) {

            startEnergyFlow();

        } else {

            flowActive = false;

            updateFlowButtons();

            statusText.textContent =
                "Energy flow animation paused";

        }

    });


document.getElementById("regenBtn")
    .addEventListener("click", () => {

        if (!carObject) return;


        regenMode = !regenMode;

        flowActive = true;


        startEnergyFlow();

        updateFlowAppearance();

        updateFlowButtons();


        statusText.textContent = regenMode

            ? "Regenerative braking | Wheels → Gearbox → Motor → Inverter → Battery"

            : "Traction mode | Battery → Inverter → Motor → Gearbox → Wheels";

    });


/* ZOOM */

const zoomLabel = document.getElementById("zoomLabel");

const initialDistance =
    camera.position.distanceTo(controls.target);


function updateZoomLabel() {

    const currentDistance =
        camera.position.distanceTo(controls.target);


    zoomLabel.textContent =
        Math.round(
            initialDistance / currentDistance * 100
        ) + "%";

}


function zoomCar(factor) {

    const direction = new THREE.Vector3();

    direction.subVectors(
        camera.position,
        controls.target
    );


    const newDistance = THREE.MathUtils.clamp(

        direction.length() * factor,

        controls.minDistance,

        controls.maxDistance

    );


    direction.setLength(newDistance);


    camera.position.copy(
        controls.target.clone().add(direction)
    );


    controls.update();

    updateZoomLabel();

}


document.getElementById("zoomInBtn")
    .addEventListener("click", () => {

        zoomCar(0.80);

    });


document.getElementById("zoomOutBtn")
    .addEventListener("click", () => {

        zoomCar(1.25);

    });


/* VIEW BUTTONS */

document.getElementById("normalBtn")
    .addEventListener("click", () => {

        componentGroup.visible = false;

        setBodyTransparency(false);

        hideComponentPopup();


        document.getElementById("normalBtn")
            .classList.add("active");

        document.getElementById("cutawayBtn")
            .classList.remove("active");


        statusText.textContent =
            "Normal vehicle view | Body transparency OFF";

    });


document.getElementById("cutawayBtn")
    .addEventListener("click", () => {

        componentGroup.visible = true;

        setBodyTransparency(true);

        hideComponentPopup();


        document.getElementById("normalBtn")
            .classList.remove("active");

        document.getElementById("cutawayBtn")
            .classList.add("active");


        statusText.textContent =
            "Powertrain cutaway | Click a component to inspect it";

    });


document.getElementById("transparentBtn")
    .addEventListener("click", () => {

        setBodyTransparency(!transparent);

        componentGroup.visible = true;

        hideComponentPopup();


        document.getElementById("normalBtn")
            .classList.remove("active");

        document.getElementById("cutawayBtn")
            .classList.add("active");


        statusText.textContent = transparent

            ? "Transparent body enabled | Click a component to inspect it"

            : "Transparent body disabled";

    });


document.getElementById("resetBtn")
    .addEventListener("click", () => {

        camera.position.copy(INITIAL_CAMERA_POSITION);

        controls.target.set(0, 0.85, 0);

        controls.update();

        updateZoomLabel();

        hideComponentPopup();

        statusText.textContent =
            "Camera view reset";

    });


/* LOAD CAR MODEL */

const loader = new GLTFLoader();


const blob = Uint8Array.from(
    atob(MODEL_DATA),
    c => c.charCodeAt(0)
);


const modelBlob = new Blob(
    [blob],
    { type: "model/gltf-binary" }
);


const modelURL = URL.createObjectURL(modelBlob);


loader.load(

    modelURL,


    gltf => {

        carObject = gltf.scene;

        vehicleGroup.add(carObject);


        const initialBox = new THREE.Box3()
            .setFromObject(carObject);


        const initialSize = initialBox.getSize(
            new THREE.Vector3()
        );


        const maxDimension = Math.max(
            initialSize.x,
            initialSize.y,
            initialSize.z
        );


        const scale = 5.2 / maxDimension;

        carObject.scale.setScalar(scale);


        const scaledBox = new THREE.Box3()
            .setFromObject(carObject);


        const scaledCenter = scaledBox.getCenter(
            new THREE.Vector3()
        );


        carObject.position.sub(scaledCenter);


        const finalBox = new THREE.Box3()
            .setFromObject(carObject);


        carObject.position.y -= finalBox.min.y;


        carObject.traverse(object => {

            if (!object.isMesh) return;


            const mats = Array.isArray(object.material)
                ? object.material
                : [object.material];


            object.userData.originalMaterials =
                mats.map(m => m.clone());


            object.castShadow = true;

            object.receiveShadow = true;

        });


        createPowertrain();

        createEnergyFlow();


        camera.position.set(6.5, 3.4, 7);

        controls.target.set(0, 0.85, 0);

        controls.update();


        setBodyTransparency(false);

        componentGroup.visible = false;

        hideComponentPopup();


        updateZoomLabel();


        vehicleGroup.rotation.y = 0;

        introRotationStart = performance.now();

        introRotationActive = true;

        controls.enabled = false;


        statusText.textContent =
            "Introducing the EV | 360° vehicle showcase";


        URL.revokeObjectURL(modelURL);

    },


    undefined,


    error => {

        console.error(error);

        statusText.textContent =
            "Unable to load the 3D vehicle model.";

    }

);


/* RESPONSIVE RENDERING */

function resizeViewer() {

    const width = viewer.clientWidth;

    const height = viewer.clientHeight;


    camera.aspect = width / height;

    camera.updateProjectionMatrix();


    renderer.setSize(width, height);

}


window.addEventListener(
    "resize",
    resizeViewer
);


/* ANIMATION */

const clock = new THREE.Clock();


function animate() {

    requestAnimationFrame(animate);


    const delta = Math.min(
        clock.getDelta(),
        0.05
    );


    if (introRotationActive && carObject) {

        const elapsed =
            performance.now() - introRotationStart;


        const progress = Math.min(
            elapsed / INTRO_ROTATION_DURATION,
            1
        );


        const smoothProgress =
            progress * progress * (3 - 2 * progress);


        vehicleGroup.rotation.y =
            INTRO_ROTATION_AMOUNT * smoothProgress;


        if (progress >= 1) {

            vehicleGroup.rotation.y = 0;

            introRotationActive = false;

            controls.enabled = true;


            statusText.textContent =
                "3D vehicle ready | Explore the EV powertrain";

        }

    }


    controls.update();

    updateZoomLabel();

    updateFlowAnimation(delta);


    renderer.render(
        scene,
        camera
    );

}


animate();

</script>

</body>
</html>
"""


html_code = html_code.replace(
    "MODEL_PLACEHOLDER",
    model_data
)


components.html(
    html_code,
    height=680,
    scrolling=False
)


# --------------------------------------------------
# RUN EV SIMULATION
# --------------------------------------------------

st.markdown(
    "<div style='height:5px'></div>",
    unsafe_allow_html=True
)

run_simulation = st.button(
    "⚡ Run EV Simulation",
    type="primary",
    use_container_width=True
)

if run_simulation:

    try:

        st.session_state.ev_results = run_ev_calculations()

        st.success(
            "EV simulation completed successfully."
        )

    except Exception as error:

        st.error(
            f"Simulation error: {error}"
        )


results = st.session_state.ev_results


# --------------------------------------------------
# EV DRIVING DASHBOARD
# --------------------------------------------------

st.markdown("## 🚗 EV Driving Dashboard")

st.caption(
    "Vehicle operating parameters and energy status "
    "based on the latest simulation."
)

dashboard_row1 = st.columns(4)

with dashboard_row1[0]:

    st.metric(
        "Vehicle Speed",
        f"{results['speed']:.2f} km/h"
    )

with dashboard_row1[1]:

    st.metric(
        "Motor RPM",
        f"{rpm:,.0f} RPM"
    )

with dashboard_row1[2]:

    st.metric(
        "Battery SOC",
        f"{results['final_soc']:.2f}%"
    )

with dashboard_row1[3]:

    st.metric(
        "Motor Power",
        f"{results['mechanical']:.2f} kW"
    )


st.markdown("### Energy Status")

dashboard_row2 = st.columns(3)

with dashboard_row2[0]:

    st.metric(
        "Energy Consumed",
        f"{results['energy']:.2f} kWh"
    )

with dashboard_row2[1]:

    st.metric(
        "Remaining Battery Energy",
        f"{results['remaining']:.2f} kWh"
    )

with dashboard_row2[2]:

    st.metric(
        "Estimated Regenerative Energy",
        f"{results['regen_energy']:.2f} kWh"
    )


st.markdown("### Battery Energy Level")

st.progress(
    max(0.0, min(1.0, results['final_soc'] / 100))
)

st.caption(
    f"Remaining battery charge: {results['final_soc']:.2f}%"
)

st.divider()


# --------------------------------------------------
# ADDITIONAL PERFORMANCE ANALYTICS
# --------------------------------------------------

st.markdown("## ⚙️ Additional Performance Analytics")

st.caption(
    "Detailed motor, inverter and drivetrain operating values."
)

row1 = st.columns(3)

with row1[0]:

    st.metric(
        "Motor Torque",
        f"{torque:.2f} Nm"
    )

with row1[1]:

    st.metric(
        "Wheel RPM",
        f"{results['wheel_rpm']:.2f} RPM"
    )

with row1[2]:

    st.metric(
        "Wheel Torque",
        f"{results['wheel_torque']:.2f} Nm"
    )


row2 = st.columns(3)

with row2[0]:

    st.metric(
        "Mechanical Motor Power",
        f"{results['mechanical']:.2f} kW"
    )

with row2[1]:

    st.metric(
        "Battery Power Consumption",
        f"{results['inverter_dc']:.2f} kW"
    )

with row2[2]:

    st.metric(
        "Inverter AC Output",
        f"{results['ac_power']:.2f} kW"
    )


st.divider()


# --------------------------------------------------
# DRIVE CYCLE SIMULATION
# --------------------------------------------------

st.markdown("## 🛣️ Drive Cycle Simulation")

st.caption(
    "Simulate vehicle acceleration, cruising and regenerative "
    "braking, and observe how vehicle speed changes over time."
)


with st.expander(
    "Drive Cycle Parameters",
    expanded=True
):

    dc_col1, dc_col2, dc_col3 = st.columns(3)

    with dc_col1:

        vehicle_mass = st.number_input(
            "Vehicle mass (kg)",
            min_value=500.0,
            value=1600.0,
            step=50.0,
            key="dc_vehicle_mass"
        )

        target_speed = st.number_input(
            "Target speed (km/h)",
            min_value=5.0,
            value=80.0,
            step=5.0,
            key="dc_target_speed"
        )

    with dc_col2:

        dc_base_rpm = st.number_input(
            "Motor base RPM",
            min_value=500.0,
            value=3000.0,
            step=100.0,
            key="dc_base_rpm"
        )

        cruise_duration = st.number_input(
            "Cruising duration (seconds)",
            min_value=1.0,
            value=30.0,
            step=5.0,
            key="dc_cruise_duration"
        )

    with dc_col3:

        braking_duration = st.number_input(
            "Braking duration (seconds)",
            min_value=1.0,
            value=10.0,
            step=1.0,
            key="dc_braking_duration"
        )

        road_angle = st.number_input(
            "Road angle (degrees)",
            min_value=-30.0,
            max_value=30.0,
            value=0.0,
            step=1.0,
            key="dc_road_angle"
        )


    st.caption(
        f"Motor efficiency: {motor_efficiency}% | "
        f"Gearbox efficiency: {gearbox_efficiency}% | "
        f"Regenerative recovery: {regen_efficiency}%"
    )


# --------------------------------------------------
# RUN DRIVE CYCLE
# --------------------------------------------------

run_drive_cycle = st.button(
    "▶ Run Drive Cycle Simulation",
    type="primary",
    use_container_width=True
)


if run_drive_cycle:

    try:

        drive_result = simulate_drive_cycle(

            vehicle_mass=vehicle_mass,

            max_torque=torque,

            base_rpm=dc_base_rpm,

            gear_ratio=gear_ratio,

            wheel_radius=wheel_radius,

            gearbox_efficiency=gearbox_efficiency,

            target_speed_kmh=target_speed,

            motor_efficiency=motor_efficiency,

            cruise_duration=cruise_duration,

            braking_duration=braking_duration,

            recovery_efficiency=regen_efficiency,

            road_angle_deg=road_angle

        )


        if isinstance(drive_result, str):

            st.error(drive_result)

            st.session_state.pop(
                "drive_cycle_results",
                None
            )

        elif isinstance(drive_result, dict):

            required_keys = [
                "time",
                "speed",
                "distance",
                "energy",
                "recovered_energy",
                "cruise_energy",
                "acceleration_time",
                "total_energy",
                "net_energy",
                "total_distance"
            ]

            missing_keys = [
                key for key in required_keys
                if key not in drive_result
            ]

            if missing_keys:

                st.error(
                    f"Missing results from drive_cycle.py: {missing_keys}"
                )

                st.session_state.pop(
                    "drive_cycle_results",
                    None
                )

            else:

                st.session_state.drive_cycle_results = drive_result

                st.success(
                    "Drive cycle simulation completed successfully!"
                )

        else:

            st.error(
                "Unexpected return format. Expected a dictionary."
            )

            st.session_state.pop(
                "drive_cycle_results",
                None
            )


    except Exception as error:

        st.error(
            f"Drive cycle simulation error: {error}"
        )

        st.session_state.pop(
            "drive_cycle_results",
            None
        )


# --------------------------------------------------
# DISPLAY DRIVE CYCLE RESULTS
# --------------------------------------------------

drive_results = st.session_state.get(
    "drive_cycle_results"
)


if isinstance(drive_results, dict):

    time_data = drive_results["time"]

    speed_data = drive_results["speed"]

    distance_data = drive_results["distance"]

    energy_data = drive_results["energy"]

    recovered_energy = drive_results["recovered_energy"]

    cruise_energy = drive_results["cruise_energy"]

    acceleration_time = drive_results["acceleration_time"]

    total_energy = drive_results["total_energy"]

    net_energy = drive_results["net_energy"]

    total_distance = drive_results["total_distance"]


    if (
        len(time_data) == len(speed_data)
        and len(time_data) > 0
    ):

        speed_dataframe = pd.DataFrame({

            "Time (s)": time_data,

            "Speed (km/h)": speed_data

        })


        speed_dataframe = speed_dataframe.set_index(
            "Time (s)"
        )


        st.markdown("### 📈 Vehicle Speed vs Time")

        st.line_chart(
            speed_dataframe,
            use_container_width=True
        )


        st.markdown("### 📊 Drive Cycle Performance")

        result_col1, result_col2, result_col3 = st.columns(3)


        with result_col1:

            st.metric(
                "Acceleration Time",
                f"{acceleration_time:.2f} s"
            )


        with result_col2:

            st.metric(
                "Maximum Speed",
                f"{max(speed_data):.2f} km/h"
            )


        with result_col3:

            st.metric(
                "Total Distance",
                f"{total_distance:.2f} m"
            )


        result_col4, result_col5, result_col6 = st.columns(3)


        with result_col4:

            st.metric(
                "Total Energy Consumed",
                f"{total_energy:.4f} kWh"
            )


        with result_col5:

            st.metric(
                "Recovered Energy",
                f"{recovered_energy:.4f} kWh"
            )


        with result_col6:

            st.metric(
                "Net Energy Consumed",
                f"{net_energy:.4f} kWh"
            )


        st.markdown("### ⚡ Energy Analysis")

        st.write(
            f"**Cruising Energy:** {cruise_energy:.4f} kWh"
        )

        st.write(
            f"**Final Distance:** {distance_data[-1]:.2f} m"
        )

        st.write(
            f"**Final Simulation Time:** {time_data[-1]:.2f} seconds"
        )


        # --------------------------------------------------
        # DRIVE CYCLE DATA EXPORT
        # --------------------------------------------------

        st.markdown("### 📥 Download Simulation Results")

        drive_cycle_df = pd.DataFrame({
            "Time (seconds)": time_data,
            "Speed (km/h)": speed_data,
            "Distance (meters)": distance_data,
            "Energy (kWh)": energy_data
        })

        drive_cycle_csv = drive_cycle_df.to_csv(
            index=False
        ).encode("utf-8")

        summary_df = pd.DataFrame({
            "Parameter": [
                "Acceleration Time (seconds)",
                "Maximum Speed (km/h)",
                "Total Distance (meters)",
                "Total Energy Consumed (kWh)",
                "Cruising Energy (kWh)",
                "Recovered Energy (kWh)",
                "Net Energy Consumed (kWh)"
            ],
            "Value": [
                acceleration_time,
                max(speed_data),
                total_distance,
                total_energy,
                cruise_energy,
                recovered_energy,
                net_energy
            ]
        })

        summary_csv = summary_df.to_csv(
            index=False
        ).encode("utf-8")

        download_col1, download_col2 = st.columns(2)

        with download_col1:
            st.download_button(
                label="⬇️ Download Drive Cycle Data",
                data=drive_cycle_csv,
                file_name="EV_Drive_Cycle_Data.csv",
                mime="text/csv",
                use_container_width=True
            )

        with download_col2:
            st.download_button(
                label="⬇️ Download Performance Summary",
                data=summary_csv,
                file_name="EV_Performance_Summary.csv",
                mime="text/csv",
                use_container_width=True
            )

    else:

        st.error(
            "Drive cycle returned empty data or mismatched time and speed arrays."
        )


elif drive_results is not None:

    st.error(
        "Drive cycle results are not in the expected dictionary format."
    )


else:

    st.info(
        "Set your drive cycle parameters and click "
        "'Run Drive Cycle Simulation' to view the results."
    )


st.divider()


# --------------------------------------------------
# DETAILED RESULTS
# --------------------------------------------------

with st.expander(
    "📊 Detailed Simulation Results",
    expanded=False
):

    col1, col2 = st.columns(2)


    with col1:

        st.subheader("Battery Results")

        st.write(
            f"Battery Capacity: {capacity:.2f} kWh"
        )

        st.write(
            f"Initial SOC: {initial_soc}%"
        )

        st.write(
            f"Energy Used: {results['energy']:.2f} kWh"
        )

        st.write(
            f"Remaining Energy: {results['remaining']:.2f} kWh"
        )

        st.write(
            f"Final SOC: {results['final_soc']:.2f}%"
        )


    with col2:

        st.subheader("Motor Results")

        st.write(
            f"Angular Velocity: {results['angular_velocity']:.2f} rad/s"
        )

        st.write(
            f"Mechanical Power: {results['mechanical']:.2f} kW"
        )

        st.write(
            f"Electrical Power: {results['motor_electrical']:.2f} kW"
        )

        st.write(
            f"Motor Losses: {results['motor_losses']:.2f} kW"
        )


    st.divider()


    col3, col4 = st.columns(2)


    with col3:

        st.subheader("Inverter Results")

        st.write(
            f"DC Input: {results['inverter_dc']:.2f} kW"
        )

        st.write(
            f"AC Output: {results['ac_power']:.2f} kW"
        )

        st.write(
            f"Inverter Losses: {results['inverter_losses']:.2f} kW"
        )


    with col4:

        st.subheader("Drivetrain Results")

        st.write(
            f"Gear Ratio: {gear_ratio:.2f}"
        )

        st.write(
            f"Wheel RPM: {results['wheel_rpm']:.2f}"
        )

        st.write(
            f"Wheel Torque: {results['wheel_torque']:.2f} Nm"
        )

        st.write(
            f"Vehicle Speed: {results['speed']:.2f} km/h"
        )


    st.divider()


    st.subheader("Regenerative Braking Estimate")


    st.metric(
        "Estimated Recoverable Energy",
        f"{results['regen_energy']:.2f} kWh"
    )


    st.caption(
        "Regenerative energy is an illustrative estimate based on "
        "mechanical motor power, simulation duration and recovery "
        "efficiency. It is not added to the battery SOC calculation."
    )


st.caption(
    "EV Powertrain Simulator | 3D Vehicle Exploration and Engineering Analytics"
)

