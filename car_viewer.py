
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import base64
import json

st.set_page_config(
    page_title="3D Electric Sedan Viewer",
    page_icon="🚗",
    layout="wide"
)

MODEL_PATH = Path(__file__).resolve().parent / "assets" / "electric_sedan.glb"

if not MODEL_PATH.exists():
    st.error("3D model not found. Check that assets/electric_sedan.glb exists.")
    st.stop()

with open(MODEL_PATH, "rb") as file:
    model_data = base64.b64encode(file.read()).decode("utf-8")

st.title("EV Powertrain — Interactive 3D Vehicle Viewer")
st.caption(
    "Explore the electric sedan, rotate the vehicle, zoom in, "
    "and select its powertrain components."
)

components_data = {
    "Battery Pack": {
        "heading": "High-Voltage Battery Pack",
        "description": "The battery pack stores electrical energy and supplies DC power to the vehicle's powertrain.",
        "details": [
            "Stores energy for vehicle operation.",
            "Supplies DC electrical power.",
            "Battery Management System monitors battery conditions.",
            "State of Charge (SOC) indicates the remaining stored energy.",
            "Regenerative braking can send recovered energy back to the battery."
        ]
    },
    "Inverter": {
        "heading": "Power Inverter",
        "description": "The inverter converts DC power from the battery into AC power required by the traction motor.",
        "details": [
            "Converts DC into controlled AC.",
            "Controls the electrical power supplied to the motor.",
            "Supports motor speed and torque control.",
            "Can convert AC power back to DC during regenerative braking."
        ]
    },
    "Electric Motor": {
        "heading": "Electric Traction Motor",
        "description": "The traction motor converts electrical energy into mechanical energy to drive the vehicle.",
        "details": [
            "Produces rotational mechanical torque.",
            "Drives the vehicle through the drivetrain.",
            "Provides rapid torque response.",
            "Can operate as a generator during regenerative braking."
        ]
    },
    "Motor Controller": {
        "heading": "Motor Controller",
        "description": "The motor controller manages motor operation based on the driver's demand and vehicle operating conditions.",
        "details": [
            "Receives accelerator and braking commands.",
            "Controls motor torque and speed.",
            "Coordinates power delivery from the inverter.",
            "Helps manage motor operation under different driving conditions."
        ]
    },
    "Gearbox": {
        "heading": "Reduction Gearbox",
        "description": "The reduction gearbox transfers motor torque to the wheels while reducing the motor's rotational speed.",
        "details": [
            "Transfers mechanical power to the wheels.",
            "Reduces high motor speed.",
            "Increases torque available at the wheels.",
            "Many electric vehicles use a single-speed reduction gearbox."
        ]
    }
}

data_json = json.dumps(components_data)

html = r"""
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
    background: #111820;
    color: #f3f6fa;
    font-family: Arial, sans-serif;
    overflow: hidden;
}

.main {
    display: grid;
    grid-template-columns: minmax(0, 3fr) minmax(270px, 1fr);
    gap: 12px;
    width: 100%;
    height: 720px;
    padding: 8px;
}

.viewer {
    position: relative;
    min-width: 0;
    height: 100%;
    overflow: hidden;
    border-radius: 12px;
    background: #202b38;
    border: 1px solid #344354;
}

#canvas {
    width: 100%;
    height: 100%;
    display: block;
    cursor: grab;
}

#canvas:active {
    cursor: grabbing;
}

.status {
    position: absolute;
    top: 14px;
    left: 14px;
    padding: 10px 14px;
    background: rgba(5, 10, 17, 0.88);
    border: 1px solid #344354;
    border-radius: 8px;
    font-size: 13px;
    z-index: 3;
}

.reset {
    position: absolute;
    top: 14px;
    right: 14px;
    z-index: 3;
    padding: 10px 15px;
    background: #273443;
    color: white;
    border: 1px solid #526477;
    border-radius: 8px;
    cursor: pointer;
    font-size: 14px;
}

.reset:hover {
    background: #3b5267;
}

.panel {
    height: 100%;
    overflow-y: auto;
    padding: 20px;
    border-radius: 12px;
    background: #1b2531;
    border: 1px solid #344354;
}

.panel h2 {
    margin: 0 0 8px 0;
    font-size: 23px;
}

.intro {
    color: #b9c4d0;
    font-size: 14px;
    line-height: 1.55;
    margin-bottom: 18px;
}

.component-button {
    display: block;
    width: 100%;
    padding: 14px;
    margin: 10px 0;
    text-align: left;
    color: #f3f6fa;
    background: #2a3644;
    border: 1px solid #405064;
    border-radius: 9px;
    cursor: pointer;
    font-size: 15px;
    transition: 0.15s;
}

.component-button:hover {
    background: #35495d;
    border-color: #80c9e5;
}

.component-button.active {
    background: #315b70;
    border-color: #8bd5f0;
}

.info {
    margin-top: 20px;
    padding: 17px;
    min-height: 240px;
    background: #111c27;
    border: 1px solid #344354;
    border-radius: 10px;
}

.info h3 {
    margin-top: 0;
    color: #83d1ed;
    font-size: 19px;
}

.info p {
    color: #d0d8e1;
    line-height: 1.55;
    font-size: 14px;
}

.info li {
    color: #c4cfda;
    font-size: 13px;
    line-height: 1.5;
    margin-bottom: 8px;
}

.hint {
    color: #91a1b2;
    font-size: 12px;
    margin-top: 15px;
}

@media (max-width: 850px) {
    .main {
        grid-template-columns: 1fr;
        height: auto;
    }

    .viewer {
        height: 520px;
    }

    .panel {
        height: auto;
    }
}
</style>
</head>

<body>

<div class="main">

    <div class="viewer">
        <div class="status" id="status">Loading 3D vehicle...</div>
        <button class="reset" id="resetButton">Reset View</button>
        <canvas id="canvas"></canvas>
    </div>

    <div class="panel">
        <h2>EV Components</h2>

        <div class="intro">
            Select a component to explore its function.
            You can also click the glowing markers on the car.
        </div>

        <div id="componentButtons"></div>

        <div class="info" id="info">
            <h3>Explore the EV</h3>
            <p>
                Select one of the five components to see its
                technical information.
            </p>
        </div>

        <div class="hint">
            Drag to rotate · Scroll to zoom · Right-click and drag to pan
        </div>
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
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

const MODEL_DATA = "__MODEL_DATA__";
const componentData = __COMPONENT_DATA__;

const canvas = document.getElementById("canvas");
const statusBox = document.getElementById("status");
const infoBox = document.getElementById("info");

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x202b38);

const camera = new THREE.PerspectiveCamera(
    38,
    canvas.clientWidth / canvas.clientHeight,
    0.01,
    1000
);

camera.position.set(7, 4.5, 7);

const renderer = new THREE.WebGLRenderer({
    canvas: canvas,
    antialias: true,
    alpha: false
});

renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.setSize(canvas.clientWidth, canvas.clientHeight);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.15;

const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.dampingFactor = 0.06;
controls.enableZoom = true;
controls.zoomSpeed = 1.2;
controls.minDistance = 2;
controls.maxDistance = 20;
controls.target.set(0, 0.8, 0);

scene.add(new THREE.HemisphereLight(0xe5f1ff, 0x465264, 2.0));

const keyLight = new THREE.DirectionalLight(0xffffff, 3.0);
keyLight.position.set(5, 9, 7);
scene.add(keyLight);

const fillLight = new THREE.DirectionalLight(0x9ccfff, 1.5);
fillLight.position.set(-6, 4, -5);
scene.add(fillLight);

const ground = new THREE.Mesh(
    new THREE.PlaneGeometry(200, 200),
    new THREE.MeshStandardMaterial({
        color: 0x526174,
        roughness: 0.88,
        metalness: 0.05
    })
);

ground.rotation.x = -Math.PI / 2;
ground.position.y = -0.02;
scene.add(ground);

const grid = new THREE.GridHelper(30, 30, 0x718399, 0x48596c);
grid.position.y = 0;
scene.add(grid);

const carGroup = new THREE.Group();
scene.add(carGroup);

const markerGroup = new THREE.Group();
scene.add(markerGroup);

let carLoaded = false;
let initialCameraPosition = new THREE.Vector3();
let initialTarget = new THREE.Vector3();

const raycaster = new THREE.Raycaster();
const mouse = new THREE.Vector2();
const markerObjects = [];

const markerDefinitions = [
    {
        name: "Battery Pack",
        color: 0x39c6ff,
        position: [0, 0, 0]
    },
    {
        name: "Inverter",
        color: 0xffbd45,
        position: [0, 0, 0]
    },
    {
        name: "Electric Motor",
        color: 0x38e6a4,
        position: [0, 0, 0]
    },
    {
        name: "Motor Controller",
        color: 0xb58aff,
        position: [0, 0, 0]
    },
    {
        name: "Gearbox",
        color: 0xff765e,
        position: [0, 0, 0]
    }
];

function createMarker(name, color, position) {

    const group = new THREE.Group();

    const sphere = new THREE.Mesh(
        new THREE.SphereGeometry(0.105, 24, 24),
        new THREE.MeshStandardMaterial({
            color: color,
            emissive: color,
            emissiveIntensity: 1.8,
            metalness: 0.2,
            roughness: 0.25
        })
    );

    const ring = new THREE.Mesh(
        new THREE.TorusGeometry(0.17, 0.018, 10, 36),
        new THREE.MeshBasicMaterial({
            color: color
        })
    );

    ring.rotation.x = Math.PI / 2;

    const outerRing = new THREE.Mesh(
        new THREE.TorusGeometry(0.23, 0.008, 8, 36),
        new THREE.MeshBasicMaterial({
            color: color,
            transparent: true,
            opacity: 0.65
        })
    );

    outerRing.rotation.x = Math.PI / 2;

    group.add(sphere);
    group.add(ring);
    group.add(outerRing);
    group.position.set(position[0], position[1], position[2]);

    group.userData.componentName = name;

    markerGroup.add(group);
    markerObjects.push(group);

    return group;
}

function createButtons() {

    const buttonContainer = document.getElementById("componentButtons");

    Object.keys(componentData).forEach(name => {

        const button = document.createElement("button");
        button.className = "component-button";
        button.textContent = name;

        button.addEventListener("click", () => {
            showComponent(name);
        });

        buttonContainer.appendChild(button);
    });
}

function showComponent(name) {

    const item = componentData[name];

    if (!item) return;

    infoBox.innerHTML = `
        <h3>${item.heading}</h3>
        <p>${item.description}</p>
        <ul>
            ${item.details.map(detail => `<li>${detail}</li>`).join("")}
        </ul>
    `;

    document.querySelectorAll(".component-button").forEach(button => {
        button.classList.toggle(
            "active",
            button.textContent === name
        );
    });

    statusBox.textContent = "Selected: " + name;
}

function setMarkerPositions(box) {

    const size = new THREE.Vector3();
    box.getSize(size);

    const center = new THREE.Vector3();
    box.getCenter(center);

    const lengthAxis = size.x >= size.z ? "x" : "z";

    const length = Math.max(size.x, size.z);
    const width = Math.min(size.x, size.z);
    const height = size.y;

    const longitudinal = value => {
        if (lengthAxis === "x") {
            return center.x + value * length;
        }
        return center.z + value * length;
    };

    const lateral = value => {
        if (lengthAxis === "x") {
            return center.z + value * width;
        }
        return center.x + value * width;
    };

    const positions = {
        "Battery Pack": [
            longitudinal(0.00),
            center.y - height * 0.22,
            lateral(0)
        ],
        "Inverter": [
            longitudinal(0.28),
            center.y - height * 0.05,
            lateral(-0.25)
        ],
        "Electric Motor": [
            longitudinal(0.36),
            center.y - height * 0.20,
            lateral(0.18)
        ],
        "Motor Controller": [
            longitudinal(0.22),
            center.y + height * 0.02,
            lateral(0.28)
        ],
        "Gearbox": [
            longitudinal(0.40),
            center.y - height * 0.25,
            lateral(-0.05)
        ]
    };

    markerDefinitions.forEach(definition => {
        const position = positions[definition.name];
        createMarker(definition.name, definition.color, position);
    });
}

function resetView() {

    camera.position.copy(initialCameraPosition);
    controls.target.copy(initialTarget);
    controls.update();

    statusBox.textContent = "3D vehicle loaded | 5 component markers ready";
}

document.getElementById("resetButton").addEventListener("click", resetView);

const loader = new GLTFLoader();

const blob = Uint8Array.from(
    atob(MODEL_DATA),
    character => character.charCodeAt(0)
);

loader.parse(
    blob.buffer,
    "",
    gltf => {

        const model = gltf.scene;

        model.traverse(object => {
            if (object.isMesh) {
                object.castShadow = true;
                object.receiveShadow = true;

                if (object.material) {
                    object.material = object.material.clone();
                }
            }
        });

        carGroup.add(model);

        const box = new THREE.Box3().setFromObject(carGroup);
        const size = new THREE.Vector3();
        box.getSize(size);

        const center = new THREE.Vector3();
        box.getCenter(center);

        const maxDimension = Math.max(size.x, size.y, size.z);
        const scale = 5 / maxDimension;

        carGroup.scale.setScalar(scale);

        carGroup.position.set(
            -center.x * scale,
            -box.min.y * scale,
            -center.z * scale
        );

        const finalBox = new THREE.Box3().setFromObject(carGroup);
        const finalSize = new THREE.Vector3();
        finalBox.getSize(finalSize);

        const finalCenter = new THREE.Vector3();
        finalBox.getCenter(finalCenter);

        setMarkerPositions(finalBox);

        controls.target.set(
            finalCenter.x,
            finalCenter.y,
            finalCenter.z
        );

        camera.position.set(
            finalCenter.x + 6.8,
            finalCenter.y + 3.8,
            finalCenter.z + 6.8
        );

        initialCameraPosition.copy(camera.position);
        initialTarget.copy(controls.target);

        controls.minDistance = 2.5;
        controls.maxDistance = 18;
        controls.update();

        carLoaded = true;

        statusBox.textContent =
            "3D vehicle loaded | 5 component markers ready";
    },

    error => {
        console.error(error);
        statusBox.textContent = "Unable to load 3D model.";
    }
);

function onCanvasClick(event) {

    const rect = canvas.getBoundingClientRect();

    mouse.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
    mouse.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;

    raycaster.setFromCamera(mouse, camera);

    const clickableMeshes = [];

    markerObjects.forEach(marker => {
        marker.traverse(child => {
            if (child.isMesh) {
                clickableMeshes.push(child);
            }
        });
    });

    const hits = raycaster.intersectObjects(clickableMeshes, false);

    if (hits.length > 0) {
        let object = hits[0].object;

        while (object && !object.userData.componentName) {
            object = object.parent;
        }

        if (object && object.userData.componentName) {
            showComponent(object.userData.componentName);
        }
    }
}

canvas.addEventListener("click", onCanvasClick);

function animate() {

    requestAnimationFrame(animate);

    const time = performance.now() * 0.002;

    markerObjects.forEach((marker, index) => {
        marker.children[0].scale.setScalar(
            1 + Math.sin(time * 2 + index) * 0.12
        );
    });

    controls.update();
    renderer.render(scene, camera);
}

function resizeViewer() {

    const width = canvas.clientWidth;
    const height = canvas.clientHeight;

    if (width === 0 || height === 0) return;

    camera.aspect = width / height;
    camera.updateProjectionMatrix();

    renderer.setSize(width, height, false);
}

window.addEventListener("resize", resizeViewer);

createButtons();
animate();

</script>
</body>
</html>
"""

html = html.replace("__MODEL_DATA__", model_data)
html = html.replace("__COMPONENT_DATA__", data_json)

components.html(html, height=740, scrolling=False)
