
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="EV Component Explorer",
    page_icon="🚗",
    layout="wide"
)

st.title("EV Powertrain – Internal Component Explorer")

st.write(
    "Explore the important components of an electric vehicle "
    "and understand their construction, location and functions."
)


def show_diagram(svg, height=380):
    components.html(
        f"""
        <div style="
            background:#111827;
            border-radius:15px;
            padding:15px;
            text-align:center;
        ">
            {svg}
        </div>
        """,
        height=height,
        scrolling=False
    )


component = st.selectbox(
    "Select an EV component",
    [
        "Battery",
        "Inverter",
        "Motor",
        "Controller",
        "Gearbox"
    ]
)

st.divider()


# --------------------------------------------------
# BATTERY
# --------------------------------------------------

if component == "Battery":

    st.header("🔋 Battery Pack")

    st.write(
        "The battery pack stores electrical energy and "
        "supplies DC power to the EV powertrain."
    )

    svg = """
    <svg viewBox="0 0 650 300" width="100%"
         xmlns="http://www.w3.org/2000/svg">

      <rect x="70" y="45" width="510" height="175"
            rx="18" fill="#374151" stroke="#9ca3af"
            stroke-width="3"/>

      <text x="325" y="30" fill="white"
            font-size="19" text-anchor="middle">
        BATTERY PACK
      </text>

      <g fill="#16a34a" stroke="#86efac" stroke-width="2">
        <rect x="100" y="75" width="130" height="65" rx="8"/>
        <rect x="260" y="75" width="130" height="65" rx="8"/>
        <rect x="420" y="75" width="130" height="65" rx="8"/>
      </g>

      <g fill="white" font-size="15" text-anchor="middle">
        <text x="165" y="113">Module 1</text>
        <text x="325" y="113">Module 2</text>
        <text x="485" y="113">Module 3</text>
      </g>

      <rect x="190" y="165" width="270" height="35"
            rx="7" fill="#2563eb"/>

      <text x="325" y="188" fill="white"
            font-size="15" text-anchor="middle">
        Battery Management System
      </text>

      <text x="325" y="260" fill="#86efac"
            font-size="15" text-anchor="middle">
        Stores and supplies DC electrical energy
      </text>
    </svg>
    """

    show_diagram(svg)

    st.subheader("Main functions")
    st.markdown("""
    - Stores electrical energy.
    - Supplies DC power to the inverter.
    - Battery Management System monitors battery conditions.
    - State of Charge (SOC) indicates remaining battery energy.
    """)

    st.info("Typical location: Under the vehicle floor.")


# --------------------------------------------------
# INVERTER
# --------------------------------------------------

elif component == "Inverter":

    st.header("⚡ Inverter")

    st.write(
        "The inverter converts DC power from the battery "
        "into AC power for the electric motor."
    )

    svg = """
    <svg viewBox="0 0 650 300" width="100%"
         xmlns="http://www.w3.org/2000/svg">

      <rect x="25" y="95" width="140" height="90"
            rx="12" fill="#2563eb"/>

      <text x="95" y="133" fill="white"
            font-size="19" text-anchor="middle">DC</text>
      <text x="95" y="157" fill="white"
            font-size="16" text-anchor="middle">Battery</text>

      <path d="M165 140 H235" stroke="#facc15"
            stroke-width="5" fill="none"/>
      <path d="M220 130 L235 140 L220 150"
            stroke="#facc15" stroke-width="4" fill="none"/>

      <rect x="235" y="75" width="190" height="130"
            rx="12" fill="#374151" stroke="#f97316"
            stroke-width="3"/>

      <text x="330" y="112" fill="white"
            font-size="19" text-anchor="middle">INVERTER</text>

      <text x="330" y="145" fill="#fdba74"
            font-size="15" text-anchor="middle">
        Switching circuit
      </text>

      <text x="330" y="170" fill="#fdba74"
            font-size="15" text-anchor="middle">
        DC → AC
      </text>

      <path d="M425 140 H495" stroke="#22c55e"
            stroke-width="5" fill="none"/>
      <path d="M480 130 L495 140 L480 150"
            stroke="#22c55e" stroke-width="4" fill="none"/>

      <rect x="495" y="95" width="130" height="90"
            rx="12" fill="#15803d"/>

      <text x="560" y="133" fill="white"
            font-size="19" text-anchor="middle">AC</text>
      <text x="560" y="157" fill="white"
            font-size="16" text-anchor="middle">Motor</text>

      <text x="325" y="260" fill="#86efac"
            font-size="16" text-anchor="middle">
        Converts DC electrical power into AC power
      </text>
    </svg>
    """

    show_diagram(svg)

    st.subheader("Main functions")
    st.markdown("""
    - Converts DC power into AC power.
    - Controls the electrical power supplied to the motor.
    - Helps control motor speed and torque.
    - Has switching devices such as power transistors.
    """)

    st.info("Typical location: Near the motor or power electronics assembly.")


# --------------------------------------------------
# MOTOR
# --------------------------------------------------

elif component == "Motor":

    st.header("🔄 Electric Motor")

    st.write(
        "The electric motor converts electrical energy into "
        "mechanical energy to rotate the vehicle wheels."
    )

    svg = """
    <svg viewBox="0 0 650 390" width="100%"
         xmlns="http://www.w3.org/2000/svg">

      <text x="325" y="28" fill="white"
            font-size="20" text-anchor="middle">
        ELECTRIC MOTOR - SIMPLIFIED CUTAWAY
      </text>

      <!-- Motor housing -->
      <rect x="115" y="65" width="420" height="245"
            rx="35" fill="#374151"
            stroke="#9ca3af" stroke-width="5"/>

      <!-- Stator -->
      <circle cx="325" cy="185" r="105"
              fill="#1e40af" stroke="#60a5fa"
              stroke-width="17"/>

      <!-- Stator winding representation -->
      <g fill="none" stroke="#f59e0b" stroke-width="10">
        <path d="M255 105 Q230 125 255 145"/>
        <path d="M395 105 Q420 125 395 145"/>
        <path d="M255 225 Q230 245 255 265"/>
        <path d="M395 225 Q420 245 395 265"/>
      </g>

      <!-- Rotor -->
      <circle cx="325" cy="185" r="62"
              fill="#64748b" stroke="#cbd5e1"
              stroke-width="5"/>

      <circle cx="325" cy="185" r="25"
              fill="#0f172a" stroke="#facc15"
              stroke-width="5"/>

      <!-- Shaft -->
      <rect x="325" y="174" width="255" height="22"
            rx="8" fill="#d1d5db"/>

      <!-- Rotation arrow -->
      <path d="M280 95 A105 105 0 0 1 385 115"
            fill="none" stroke="#22c55e"
            stroke-width="5"/>

      <path d="M370 100 L387 115 L366 120"
            fill="none" stroke="#22c55e"
            stroke-width="5"/>

      <!-- Labels -->
      <g fill="white" font-size="16">
        <text x="35" y="90">Stator</text>
        <path d="M85 95 L220 125"
              stroke="#f59e0b" stroke-width="2"/>

        <text x="35" y="285">Rotor</text>
        <path d="M90 280 L280 215"
              stroke="#cbd5e1" stroke-width="2"/>

        <text x="490" y="55">Shaft</text>
        <path d="M520 62 L525 174"
              stroke="#d1d5db" stroke-width="2"/>

        <text x="455" y="350">Rotation output</text>
        <path d="M510 335 L555 196"
              stroke="#22c55e" stroke-width="2"/>
      </g>

      <text x="325" y="380" fill="#86efac"
            font-size="15" text-anchor="middle">
        Conceptual diagram - not to scale
      </text>
    </svg>
    """

    show_diagram(svg, height=420)

    st.subheader("Main parts")

    st.markdown("""
    **1. Stator**
    - Stationary part of the motor.
    - Contains windings that produce a magnetic field.

    **2. Rotor**
    - Rotating part inside the stator.
    - Rotates due to electromagnetic interaction.

    **3. Shaft**
    - Transfers mechanical rotation from the motor.

    **4. Motor housing**
    - Encloses and protects the internal components.
    """)

    st.subheader("Working principle")

    st.markdown("""
    1. The inverter supplies controlled AC power to the motor.
    2. The stator produces a rotating magnetic field.
    3. Electromagnetic interaction produces rotor torque.
    4. The rotor and shaft rotate.
    5. Mechanical power is transferred to the drivetrain.
    """)

    st.info("Typical location: Connected to the drivetrain, usually near the gearbox.")

    st.success(
        "Energy conversion: Electrical energy → Mechanical energy"
    )


# --------------------------------------------------
# CONTROLLER
# --------------------------------------------------

elif component == "Controller":

    st.header("🧠 Motor Controller")

    st.write(
        "The controller manages motor operation using driver "
        "inputs and feedback from vehicle sensors."
    )

    svg = """
    <svg viewBox="0 0 650 310" width="100%"
         xmlns="http://www.w3.org/2000/svg">

      <rect x="25" y="105" width="150" height="90"
            rx="12" fill="#2563eb"/>

      <text x="100" y="143" fill="white"
            font-size="18" text-anchor="middle">
        Driver
      </text>
      <text x="100" y="166" fill="white"
            font-size="15" text-anchor="middle">
        Accelerator
      </text>

      <path d="M175 150 H245" stroke="#facc15"
            stroke-width="5"/>

      <rect x="245" y="75" width="190" height="150"
            rx="15" fill="#4c1d95"
            stroke="#c4b5fd" stroke-width="3"/>

      <text x="340" y="125" fill="white"
            font-size="19" text-anchor="middle">
        CONTROLLER
      </text>
      <text x="340" y="158" fill="#ddd6fe"
            font-size="15" text-anchor="middle">
        Processing unit
      </text>
      <text x="340" y="185" fill="#ddd6fe"
            font-size="15" text-anchor="middle">
        Control signals
      </text>

      <path d="M435 150 H505" stroke="#22c55e"
            stroke-width="5"/>

      <rect x="505" y="105" width="120" height="90"
            rx="12" fill="#15803d"/>

      <text x="565" y="143" fill="white"
            font-size="18" text-anchor="middle">
        Motor
      </text>
      <text x="565" y="166" fill="white"
            font-size="15" text-anchor="middle">
        Control
      </text>

      <text x="340" y="275" fill="#86efac"
            font-size="16" text-anchor="middle">
        Sensors provide feedback to the controller
      </text>
    </svg>
    """

    show_diagram(svg)

    st.subheader("Main functions")
    st.markdown("""
    - Receives accelerator and driver inputs.
    - Processes sensor information.
    - Determines the required motor operation.
    - Sends control signals to the inverter.
    - Helps coordinate motor speed and torque.
    """)

    st.info("Typical location: Integrated with or near the power electronics system.")


# --------------------------------------------------
# GEARBOX
# --------------------------------------------------

elif component == "Gearbox":

    st.header("⚙️ Gearbox")

    st.write(
        "The gearbox transfers motor rotation to the wheels "
        "and provides the required speed and torque relationship."
    )

    svg = """
    <svg viewBox="0 0 650 310" width="100%"
         xmlns="http://www.w3.org/2000/svg">

      <rect x="45" y="90" width="560" height="135"
            rx="20" fill="#374151"
            stroke="#9ca3af" stroke-width="3"/>

      <circle cx="190" cy="155" r="48"
              fill="#2563eb" stroke="#93c5fd"
              stroke-width="5"/>

      <circle cx="330" cy="155" r="75"
              fill="#15803d" stroke="#86efac"
              stroke-width="5"/>

      <circle cx="330" cy="155" r="18"
              fill="#111827"/>

      <circle cx="475" cy="155" r="48"
              fill="#7c3aed" stroke="#c4b5fd"
              stroke-width="5"/>

      <path d="M238 155 H255 M405 155 H427"
            stroke="white" stroke-width="6"/>

      <g fill="white" font-size="16" text-anchor="middle">
        <text x="190" y="240">Input</text>
        <text x="330" y="255">Reduction gear</text>
        <text x="475" y="240">Output</text>
      </g>

      <text x="325" y="35" fill="white"
            font-size="20" text-anchor="middle">
        GEAR REDUCTION SYSTEM
      </text>

      <text x="325" y="290" fill="#86efac"
            font-size="15" text-anchor="middle">
        Conceptual representation
      </text>
    </svg>
    """

    show_diagram(svg)

    st.subheader("Main functions")
    st.markdown("""
    - Transfers motor power to the wheels.
    - Reduces motor speed.
    - Increases available wheel torque.
    - Provides the required gear ratio.
    """)

    st.info("Typical location: Between the motor and the driven wheels.")


st.divider()

st.caption(
    "EV Powertrain & Vehicle Performance Simulator | "
    "Educational component explorer"
)
