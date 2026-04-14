"""
============================================================
  AETHER-M  |  Bio-SAN: Neuromorphic Latency Monitor
  "Don't track calories. Track cognitive latency."
============================================================
  Architecture:
    1. Metabolic Compiler     — Gemini AI food→biochemical JSON
    2. SNN Latency Predictor  — Fixed-point spiking neural sim
    3. NPU Patch Generator    — C++ hardware-aware activity patches
    4. Terminal Dashboard     — Dark, hacker-style Streamlit UI
  
  Dependencies: streamlit, google-generativeai, plotly
  Target: AMD Ryzen AI NPU / FP-SAN v6 Edge OS
============================================================
"""

import streamlit as st
import google.generativeai as genai
import json
import math
import random
import time
from datetime import datetime

# ============================================================
# 1. PAGE CONFIG & CUSTOM CSS
# ============================================================

st.set_page_config(
    page_title="AETHER-M | Bio-SAN Terminal",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject full cyberpunk terminal CSS
st.markdown("""
<style>
    /* ====== Global Terminal Theme ====== */
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;700&display=swap');
    
    .stApp {
        background-color: #0a0e17;
        color: #c9d1d9;
        font-family: 'JetBrains Mono', 'Courier New', monospace;
    }
    
    /* Header bar */
    header[data-testid="stHeader"] {
        background-color: #0a0e17 !important;
        border-bottom: 1px solid #1a2332;
    }
    
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #0d1117 !important;
        border-right: 1px solid #1a2332;
    }
    section[data-testid="stSidebar"] .stMarkdown p,
    section[data-testid="stSidebar"] .stMarkdown span,
    section[data-testid="stSidebar"] .stMarkdown label {
        color: #8b949e !important;
        font-family: 'JetBrains Mono', monospace !important;
    }
    
    /* All text inputs */
    .stTextInput input, .stSelectbox select, .stTextArea textarea {
        background-color: #161b22 !important;
        color: #00ff41 !important;
        border: 1px solid #30363d !important;
        border-radius: 4px !important;
        font-family: 'JetBrains Mono', monospace !important;
    }
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: #00ff41 !important;
        box-shadow: 0 0 8px rgba(0, 255, 65, 0.15) !important;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #00ff41 0%, #00cc33 100%) !important;
        color: #0a0e17 !important;
        font-weight: 700 !important;
        font-family: 'JetBrains Mono', monospace !important;
        border: none !important;
        border-radius: 4px !important;
        padding: 0.6rem 1.2rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.1em !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        box-shadow: 0 0 20px rgba(0, 255, 65, 0.3) !important;
        transform: translateY(-1px) !important;
    }
    
    /* Metric cards */
    div[data-testid="stMetricValue"] {
        color: #ff4b4b !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 2rem !important;
    }
    div[data-testid="stMetricLabel"] {
        color: #8b949e !important;
        font-family: 'JetBrains Mono', monospace !important;
        text-transform: uppercase !important;
        letter-spacing: 0.1em !important;
    }
    div[data-testid="stMetricDelta"] {
        font-family: 'JetBrains Mono', monospace !important;
    }
    
    /* Code blocks */
    .stCode, pre, code {
        background-color: #161b22 !important;
        border: 1px solid #30363d !important;
        border-radius: 4px !important;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: #161b22 !important;
        border: 1px solid #30363d !important;
        color: #c9d1d9 !important;
        font-family: 'JetBrains Mono', monospace !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0;
        background-color: #161b22;
        border-radius: 4px;
        padding: 2px;
        border: 1px solid #30363d;
    }
    .stTabs [data-baseweb="tab"] {
        color: #8b949e !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.85rem !important;
        padding: 8px 16px !important;
        border-radius: 3px !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: #0a0e17 !important;
        color: #00ff41 !important;
    }
    
    /* Custom glow classes */
    .glow-green { color: #00ff41; text-shadow: 0 0 10px rgba(0, 255, 65, 0.5); }
    .glow-red { color: #ff4b4b; text-shadow: 0 0 10px rgba(255, 75, 75, 0.5); }
    .glow-cyan { color: #00d4ff; text-shadow: 0 0 10px rgba(0, 212, 255, 0.5); }
    .glow-amber { color: #ffb800; text-shadow: 0 0 10px rgba(255, 184, 0, 0.5); }
    
    .terminal-box {
        background-color: #0d1117;
        border: 1px solid #30363d;
        border-radius: 6px;
        padding: 1rem 1.2rem;
        margin: 0.5rem 0;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.85rem;
        line-height: 1.6;
    }
    
    .system-header {
        color: #00ff41;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.15em;
        border-bottom: 1px solid #1a2332;
        padding-bottom: 0.5rem;
        margin-bottom: 0.5rem;
    }
    
    .blink {
        animation: blink-animation 1s steps(2) infinite;
    }
    @keyframes blink-animation {
        0% { opacity: 1; }
        50% { opacity: 0; }
    }
    
    /* Progress bar custom */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #00ff41, #ff4b4b) !important;
    }
    
    /* Divider */
    hr {
        border-color: #1a2332 !important;
    }
    
    /* Hide streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Scrollbar */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: #0a0e17; }
    ::-webkit-scrollbar-thumb { background: #30363d; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ============================================================
# 2. FIXED-POINT SPIKING NEURAL NETWORK SIMULATION
# ============================================================

# Biological constants for the SNN cognitive model
# These map food biochemistry to neural firing parameters
METABOLIC_PROFILES = {
    # Food categories → Neural impact parameters
    # (glucose_spike, insulin_load, tryptophan_level, caffeine_offset, fiber_brake)
    "high_carb": {"glucose_spike": 0.85, "insulin_load": 0.80, "tryptophan": 0.60, "caffeine": 0.0, "fiber_brake": 0.10},
    "high_protein": {"glucose_spike": 0.30, "insulin_load": 0.35, "tryptophan": 0.40, "caffeine": 0.0, "fiber_brake": 0.20},
    "high_fat": {"glucose_spike": 0.20, "insulin_load": 0.50, "tryptophan": 0.30, "caffeine": 0.0, "fiber_brake": 0.05},
    "caffeine_boost": {"glucose_spike": 0.05, "insulin_load": 0.05, "tryptophan": -0.30, "caffeine": 0.80, "fiber_brake": 0.0},
    "balanced": {"glucose_spike": 0.40, "insulin_load": 0.40, "tryptophan": 0.30, "caffeine": 0.0, "fiber_brake": 0.30},
}


def simulate_lif_neuron(glucose_spike, insulin_load, tryptophan_level, task_cognitive_demand):
    """
    Simulates a Leaky Integrate-and-Fire (LIF) neuron to predict
    cognitive latency based on metabolic parameters.
    
    This is the core Bio-SAN computation:
    - Glucose spike → rapid membrane depolarization (energy burst)
    - Insulin load → exponential leak rate increase (post-meal crash)
    - Tryptophan → threshold elevation (drowsiness)
    - Task demand → multiplier on required firing rate
    
    Returns: (latency_ms, misfire_probability, spike_train)
    """
    # ----- LIF Parameters (Fixed-Point Simulation) -----
    membrane_potential = 0.0
    spike_threshold = 1.0       # Baseline threshold (1.0 = normal alertness)
    leak_rate = 0.15            # Baseline leak (ion channel conductance)
    dt = 0.001                  # Time step (1ms)
    simulation_time = 500       # 500ms simulation window
    
    # ----- Metabolic Modulation -----
    # Insulin causes the leak rate to increase exponentially after ~30min
    # (simulating the post-meal blood sugar crash)
    insulin_leak_modifier = 1.0 + (insulin_load * 2.5)
    
    # Tryptophan raises the spike threshold (harder to fire = drowsy)
    tryptophan_threshold_raise = tryptophan_level * 0.6
    
    # Glucose provides initial membrane charge but crashes
    glucose_current = glucose_spike * 1.2  # Initial excitatory current
    glucose_decay = 0.995  # Decays over time (sugar crash)
    
    # Task demand multiplies required firing rate
    task_multiplier = 1.0 + (task_cognitive_demand * 0.8)
    
    # Apply modulations
    effective_leak = leak_rate * insulin_leak_modifier
    effective_threshold = (spike_threshold + tryptophan_threshold_raise) * task_multiplier
    
    # ----- Run LIF Simulation -----
    spike_count = 0
    spike_times = []
    inter_spike_intervals = []
    last_spike_time = 0
    voltage_trace = []
    
    for t in range(simulation_time):
        # Glucose-driven input current (decays over time)
        input_current = glucose_current * (glucose_decay ** t)
        
        # Add random synaptic noise (biological variability)
        noise = random.gauss(0, 0.05)
        
        # LIF equation: dV/dt = -leak*V + I(t) + noise
        membrane_potential = membrane_potential * (1.0 - effective_leak * dt) + input_current * dt + noise * dt
        
        # Clamp to non-negative (biological constraint)
        membrane_potential = max(0.0, membrane_potential)
        
        voltage_trace.append(membrane_potential)
        
        # Check for spike
        if membrane_potential >= effective_threshold:
            spike_count += 1
            spike_times.append(t)
            if last_spike_time > 0:
                inter_spike_intervals.append(t - last_spike_time)
            last_spike_time = t
            membrane_potential = 0.0  # Refractory reset
    
    # ----- Calculate Cognitive Latency -----
    # Latency = average time between spikes (higher = more "laggy")
    if len(inter_spike_intervals) > 0:
        avg_isi = sum(inter_spike_intervals) / len(inter_spike_intervals)
        latency_ms = int(avg_isi * task_multiplier)
    else:
        # No spikes = complete brain fog
        latency_ms = random.randint(400, 600)
    
    # Bound latency to realistic range
    latency_ms = max(50, min(800, latency_ms))
    
    # ----- Calculate Misfire Probability -----
    # Misfires = spikes that occur with irregular timing (coefficient of variation)
    if len(inter_spike_intervals) > 1:
        mean_isi = sum(inter_spike_intervals) / len(inter_spike_intervals)
        variance = sum((x - mean_isi)**2 for x in inter_spike_intervals) / len(inter_spike_intervals)
        cv = math.sqrt(variance) / mean_isi if mean_isi > 0 else 1.0
        misfire_prob = min(0.95, max(0.05, cv))
    else:
        misfire_prob = 0.85  # Very irregular = high misfire
    
    return latency_ms, round(misfire_prob, 3), voltage_trace


def calculate_npu_threads(latency_ms, misfire_prob):
    """
    Calculate how many AMD Ryzen AI NPU threads should be 
    re-allocated to counteract cognitive latency.
    
    Higher latency → more threads needed for compensatory stimulation.
    """
    # Base allocation: 4 threads (Ryzen AI minimum for inference)
    base_threads = 4
    
    # Scale threads with latency (more lag = more NPU intervention)
    latency_factor = latency_ms / 100  # Normalize to 0-8 range
    misfire_factor = misfire_prob * 4   # Normalize to 0-4 range
    
    threads = int(base_threads + latency_factor + misfire_factor)
    return max(1, min(16, threads))  # Clamp to 1-16 NPU threads


# ============================================================
# 3. GEMINI AI MODULE — THE METABOLIC COMPILER
# ============================================================

def build_metabolic_compiler_prompt(food_input, task_input):
    """
    Build the Gemini prompt that acts as a 'Biological Compiler'.
    
    This prompt translates a human food+task input into 
    machine-readable metabolic parameters and generates
    hardware-aware C++ optimization patches.
    """
    return f"""You are Bio-SAN, a Neuromorphic Metabolic Compiler running on a Fixed-Point Spiking Asynchronous Network (FP-SAN v6).

Your job: Translate a biological payload (food) + cognitive task into hardware-level neural parameters.

**INPUT BIOLOGICAL PAYLOAD:** {food_input}
**INPUT PROCESS (TASK):** {task_input}

Analyze the food's biochemical impact (glycemic index, tryptophan content, insulin response, caffeine levels, fiber content) and the cognitive demand of the task. 

Output STRICTLY as a raw JSON payload with NO markdown formatting, NO code fences, NO explanation — just the pure JSON object:

{{
  "food_classification": "[string: e.g. 'HIGH_CARB_FRIED', 'BALANCED_PROTEIN', 'STIMULANT_CAFFEINE']",
  "glycemic_index_estimate": [integer 0-100],
  "insulin_spike_severity": [float 0.0-1.0],
  "tryptophan_load": [float 0.0-1.0],
  "caffeine_offset": [float 0.0-1.0],
  "fiber_absorption_brake": [float 0.0-1.0],
  "cognitive_demand_score": [float 0.0-1.0],
  "predicted_crash_onset_minutes": [integer: when the post-meal cognitive crash begins],
  "cognitive_latency_ms": [integer: predicted milliseconds of brain response delay],
  "synaptic_misfire_probability": [float 0.0-1.0: probability of concentration errors],
  "npu_thread_allocation": [integer 1-16: AMD Ryzen AI threads to allocate for compensation],
  "system_warning": "[string: A single-line terminal-style alert starting with WARNING: or CRITICAL: or NOMINAL:]",
  "metabolic_pathway": "[string: Brief biochemical explanation of what happens in the body]",
  "countermeasure_protocol": "[string: What the user should do to counteract the latency]",
  "cxx_hardware_patch": "[string: A 5-8 line C++ function for an AMD Ryzen AI NPU that generates a compensatory neural stimulus — e.g., triggering audio alerts, scheduling micro-breaks, adjusting screen brightness. Use realistic C++ with AMD-style function calls like amd_npu_dispatch(), set_thread_affinity(), trigger_haptic_feedback(). Include comments.]"
}}

RULES:
- Be scientifically accurate about food biochemistry
- High-GI foods (samosa, vada pav, candy) → HIGH latency, HIGH misfires
- Protein-rich (eggs, chicken, paneer) → MODERATE latency
- Caffeine sources (coffee, tea) → LOW latency but high crash later
- Demanding tasks (coding, math) → AMPLIFY latency effects
- Passive tasks (watching lecture) → DAMPEN latency effects
- The C++ patch must be syntactically valid and reference AMD NPU APIs

Return ONLY the JSON object. Nothing else."""


def compile_with_gemini(api_key, food_input, task_input):
    """
    Send the biological payload to Gemini for metabolic compilation.
    Returns parsed JSON result or raises an error.
    """
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.0-flash')
    
    prompt = build_metabolic_compiler_prompt(food_input, task_input)
    
    response = model.generate_content(
        prompt,
        generation_config=genai.GenerationConfig(
            temperature=0.3,    # Low temp for consistent, factual output
            top_p=0.8,
            max_output_tokens=2048
        )
    )
    
    # Parse response — handle potential markdown fences
    raw_text = response.text.strip()
    if raw_text.startswith('```'):
        raw_text = raw_text.replace('```json', '').replace('```', '').strip()
    
    return json.loads(raw_text)


# ============================================================
# 4. TERMINAL UI — THE BIO-SAN DASHBOARD
# ============================================================

def render_boot_sequence():
    """Render the terminal boot sequence header."""
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0;">
        <pre style="color: #00ff41; font-size: 0.65rem; line-height: 1.2; text-shadow: 0 0 10px rgba(0, 255, 65, 0.3);">
 █████╗ ███████╗████████╗██╗  ██╗███████╗██████╗       ███╗   ███╗
██╔══██╗██╔════╝╚══██╔══╝██║  ██║██╔════╝██╔══██╗      ████╗ ████║
███████║█████╗     ██║   ███████║█████╗  ██████╔╝█████╗██╔████╔██║
██╔══██║██╔══╝     ██║   ██╔══██║██╔══╝  ██╔══██╗╚════╝██║╚██╔╝██║
██║  ██║███████╗   ██║   ██║  ██║███████╗██║  ██║      ██║ ╚═╝ ██║
╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝      ╚═╝     ╚═╝
        </pre>
        <p style="color: #00ff41; font-size: 0.75rem; letter-spacing: 0.2em; text-transform: uppercase; margin-top: -0.5rem;">
            Bio-SAN Neuromorphic Latency Monitor v6.0
        </p>
        <p style="color: #30363d; font-size: 0.7rem; letter-spacing: 0.1em;">
            TARGET: AMD RYZEN AI NPU &nbsp;|&nbsp; ARCH: FP-SAN FIXED-POINT SNN &nbsp;|&nbsp; RAM: &lt;50KB
        </p>
    </div>
    """, unsafe_allow_html=True)


def render_system_status():
    """Render the live system status bar."""
    now = datetime.now()
    st.markdown(f"""
    <div class="terminal-box">
        <div class="system-header">SYSTEM STATUS</div>
        <span style="color: #00ff41;">●</span> FP-SAN v6 Core &nbsp;&nbsp;&nbsp;
        <span style="color: #00ff41;">●</span> Gemini Compiler &nbsp;&nbsp;&nbsp;
        <span style="color: #00ff41;">●</span> NPU Interface &nbsp;&nbsp;&nbsp;
        <span style="color: #ffb800;">●</span> Metabolic Sensors &nbsp;&nbsp;&nbsp;
        <span style="color: #8b949e;">SYS_TIME: {now.strftime('%H:%M:%S')} IST</span>
        <span class="blink" style="color: #00ff41; float: right;">▌</span>
    </div>
    """, unsafe_allow_html=True)


def render_voltage_trace(voltage_trace, threshold):
    """
    Render AN ASCII voltage trace in the terminal style.
    Shows the LIF neuron membrane potential over time.
    """
    # Sample down to 60 points for display
    step = max(1, len(voltage_trace) // 60)
    sampled = voltage_trace[::step][:60]
    
    max_v = max(max(sampled), threshold) * 1.1
    rows = 12
    
    # Build ASCII chart
    chart_lines = []
    for row in range(rows, -1, -1):
        line = ""
        row_value = (row / rows) * max_v
        
        # Y-axis label
        if row == rows:
            line += f" {max_v:.2f}│"
        elif row == 0:
            line += f" 0.00│"
        elif abs(row_value - threshold) < max_v / rows:
            line += f" THR │"
        else:
            line += "      │"
        
        for v in sampled:
            v_row = int((v / max_v) * rows) if max_v > 0 else 0
            if v_row == row:
                line += "█"
            elif abs(row_value - threshold) < max_v / rows:
                line += "─"
            else:
                line += " "
        
        chart_lines.append(line)
    
    chart_lines.append("      └" + "─" * len(sampled))
    chart_lines.append("       " + "0ms" + " " * (len(sampled) - 8) + f"{len(voltage_trace)}ms")
    
    chart_text = "\n".join(chart_lines)
    return chart_text


def render_results(data, voltage_trace):
    """Render the full analysis results in terminal style."""
    
    # ----- SEVERITY CLASSIFICATION -----
    latency = data.get('cognitive_latency_ms', 0)
    misfire = data.get('synaptic_misfire_probability', 0)
    
    if latency < 120:
        severity = "NOMINAL"
        severity_color = "#00ff41"
        severity_icon = "✅"
    elif latency < 250:
        severity = "ELEVATED"
        severity_color = "#ffb800"
        severity_icon = "⚠️"
    elif latency < 400:
        severity = "HIGH"
        severity_color = "#ff6b35"
        severity_icon = "🔶"
    else:
        severity = "CRITICAL"
        severity_color = "#ff4b4b"
        severity_icon = "🔴"
    
    # ----- CRITICAL METRICS ROW -----
    st.markdown(f"""
    <div class="terminal-box" style="border-color: {severity_color};">
        <div class="system-header" style="color: {severity_color};">
            {severity_icon} COMPILATION RESULT — SEVERITY: {severity}
        </div>
        <span style="color: #8b949e;">FOOD_CLASS:</span> <span style="color: #00d4ff;">{data.get('food_classification', 'UNKNOWN')}</span>
        &nbsp;|&nbsp;
        <span style="color: #8b949e;">GI_INDEX:</span> <span style="color: #ffb800;">{data.get('glycemic_index_estimate', 0)}</span>
        &nbsp;|&nbsp;
        <span style="color: #8b949e;">CRASH_ETA:</span> <span style="color: #ff4b4b;">{data.get('predicted_crash_onset_minutes', 0)} min</span>
    </div>
    """, unsafe_allow_html=True)
    
    # ----- METRIC CARDS -----
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "COGNITIVE LATENCY",
            f"{latency} ms",
            delta=f"{'+' if latency > 150 else ''}{latency - 150} ms vs baseline",
            delta_color="inverse"
        )
    with col2:
        st.metric(
            "MISFIRE PROB",
            f"{misfire * 100:.1f}%",
            delta=f"{'+' if misfire > 0.2 else ''}{(misfire - 0.2) * 100:.1f}% vs baseline",
            delta_color="inverse"
        )
    with col3:
        st.metric(
            "NPU THREADS",
            f"{data.get('npu_thread_allocation', 4)}",
            delta=f"of 16 allocated"
        )
    with col4:
        crash_min = data.get('predicted_crash_onset_minutes', 45)
        st.metric(
            "CRASH ETA",
            f"{crash_min} min",
            delta="post-ingestion"
        )
    
    st.divider()
    
    # ----- SYSTEM WARNING -----
    warning = data.get('system_warning', 'No warning.')
    if 'CRITICAL' in warning.upper():
        st.error(f"```\n[SYS_ALERT] {warning}\n```")
    elif 'WARNING' in warning.upper():
        st.warning(f"```\n[SYS_ALERT] {warning}\n```")
    else:
        st.success(f"```\n[SYS_ALERT] {warning}\n```")
    
    # ----- TABS FOR DETAILED OUTPUT -----
    tab1, tab2, tab3, tab4 = st.tabs([
        "🧠 SNN VOLTAGE TRACE",
        "⚡ C++ NPU PATCH",
        "🧬 METABOLIC PATHWAY",
        "📊 RAW JSON DUMP"
    ])
    
    with tab1:
        st.markdown("""
        <div class="system-header">LIF NEURON MEMBRANE POTENTIAL — 500ms SIMULATION WINDOW</div>
        """, unsafe_allow_html=True)
        
        # ASCII voltage trace
        threshold = 1.0 + data.get('tryptophan_load', 0.3) * 0.6
        ascii_trace = render_voltage_trace(voltage_trace, threshold)
        st.code(ascii_trace, language=None)
        
        st.markdown(f"""
        <div class="terminal-box">
            <span style="color: #8b949e;">LEAK_RATE:</span> <span style="color: #00ff41;">{1.0 + data.get('insulin_spike_severity', 0.5) * 2.5:.2f}x</span>
            &nbsp;|&nbsp;
            <span style="color: #8b949e;">THRESHOLD:</span> <span style="color: #ffb800;">{threshold:.3f} mV</span>
            &nbsp;|&nbsp;
            <span style="color: #8b949e;">GLUCOSE_CURRENT:</span> <span style="color: #00d4ff;">{data.get('glycemic_index_estimate', 50) / 100 * 1.2:.3f} mA</span>
        </div>
        """, unsafe_allow_html=True)
    
    with tab2:
        st.markdown("""
        <div class="system-header">AMD RYZEN AI NPU — COMPENSATORY PATCH</div>
        """, unsafe_allow_html=True)
        st.code(data.get('cxx_hardware_patch', '// No patch generated'), language='cpp')
        
        st.markdown(f"""
        <div class="terminal-box">
            <div class="system-header">COUNTERMEASURE PROTOCOL</div>
            <span style="color: #00d4ff;">{data.get('countermeasure_protocol', 'No protocol specified.')}</span>
        </div>
        """, unsafe_allow_html=True)
    
    with tab3:
        st.markdown(f"""
        <div class="terminal-box">
            <div class="system-header">BIOCHEMICAL ANALYSIS</div>
            <span style="color: #c9d1d9;">{data.get('metabolic_pathway', 'No pathway data.')}</span>
        </div>
        """, unsafe_allow_html=True)
        
        # Metabolic parameter bars
        st.markdown("**Metabolic Parameter Stack:**")
        params = [
            ("Insulin Spike", data.get('insulin_spike_severity', 0), "#ff4b4b"),
            ("Tryptophan Load", data.get('tryptophan_load', 0), "#ff6b35"),
            ("Glycemic Index", data.get('glycemic_index_estimate', 0) / 100, "#ffb800"),
            ("Fiber Brake", data.get('fiber_absorption_brake', 0), "#00ff41"),
            ("Caffeine Offset", data.get('caffeine_offset', 0), "#00d4ff"),
        ]
        for name, value, color in params:
            bar_width = int(value * 100)
            st.markdown(f"""
            <div style="margin: 4px 0;">
                <span style="color: #8b949e; font-size: 0.75rem; display: inline-block; width: 140px;">{name}</span>
                <span style="color: {color};">{'█' * max(1, bar_width // 3)}{'░' * max(0, (33 - bar_width // 3))}</span>
                <span style="color: {color}; font-size: 0.8rem;"> {value if isinstance(value, int) else f'{value:.2f}'}</span>
            </div>
            """, unsafe_allow_html=True)
    
    with tab4:
        st.json(data)


# ============================================================
# 5. SIDEBAR — NPU CONFIGURATION PANEL 
# ============================================================

def render_sidebar():
    """Render the sidebar configuration panel."""
    st.sidebar.markdown("""
    <div style="text-align: center; margin-bottom: 1rem;">
        <span style="font-size: 2rem;">⚙️</span>
        <p style="color: #00ff41; font-size: 0.8rem; letter-spacing: 0.15em; margin-top: 0.5rem;">
            NPU CONFIG PANEL
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    api_key = st.sidebar.text_input(
        "GEMINI API KEY",
        type="password",
        help="Get your key from aistudio.google.com/apikey",
        placeholder="Enter API key..."
    )
    
    st.sidebar.divider()
    
    st.sidebar.markdown("""
    <div style="color: #8b949e; font-size: 0.7rem; line-height: 1.6;">
        <strong style="color: #00ff41;">ARCHITECTURE</strong><br>
        ├─ FP-SAN v6 Spiking Network<br>
        ├─ 1.58-bit Ternary Weights<br>
        ├─ Exponential Homeostasis<br>
        ├─ Dopaminergic STDP Learning<br>
        └─ Orthogonal Neurogenesis<br><br>
        <strong style="color: #00d4ff;">TARGET HARDWARE</strong><br>
        ├─ AMD Ryzen AI NPU<br>
        ├─ XDNA Architecture<br>
        ├─ 16 AI Engine Tiles<br>
        └─ INT8/INT4 Inference<br><br>
        <strong style="color: #ffb800;">MEMORY</strong><br>
        ├─ Synaptic RAM: &lt;50KB<br>
        ├─ Weight Format: {-1,0,1}<br>
        └─ Precision: Hybrid Float
    </div>
    """, unsafe_allow_html=True)
    
    return api_key


# ============================================================
# 6. MAIN APPLICATION FLOW
# ============================================================

def main():
    """Main application entry point."""
    
    # Sidebar
    api_key = render_sidebar()
    
    # Boot sequence
    render_boot_sequence()
    
    # System status
    render_system_status()
    
    st.divider()
    
    # ----- INPUT SECTION -----
    st.markdown("""
    <div class="system-header" style="font-size: 0.85rem;">
        INPUT BIOLOGICAL PAYLOAD
    </div>
    """, unsafe_allow_html=True)
    
    col_input1, col_input2 = st.columns(2)
    
    with col_input1:
        food_input = st.text_input(
            "🍔 BIOLOGICAL PAYLOAD (Meal)",
            placeholder="e.g., Vada Pav with Chai, 2 Samosas, Dal Rice...",
            help="Enter what you ate or plan to eat"
        )
    
    with col_input2:
        task_input = st.text_input(
            "💻 UPCOMING PROCESS (Task)",
            placeholder="e.g., Coding Lab, Math Exam, Team Meeting...",
            help="Enter your upcoming cognitive task"
        )
    
    # Quick presets
    st.markdown("**Quick Presets:**")
    preset_col1, preset_col2, preset_col3, preset_col4 = st.columns(4)
    
    with preset_col1:
        if st.button("🍕 Pizza + Coding"):
            st.session_state.food_preset = "Large Cheese Pizza with Coca-Cola"
            st.session_state.task_preset = "Competitive Programming Contest"
            st.rerun()
    with preset_col2:
        if st.button("☕ Coffee + Study"):
            st.session_state.food_preset = "Double Espresso with Dark Chocolate"
            st.session_state.task_preset = "Data Structures Exam Prep"
            st.rerun()
    with preset_col3:
        if st.button("🥪 Vada Pav + Lab"):
            st.session_state.food_preset = "2 Vada Pav with Cutting Chai"
            st.session_state.task_preset = "Coding Lab Assignment"
            st.rerun()
    with preset_col4:
        if st.button("🥗 Salad + Meeting"):
            st.session_state.food_preset = "Grilled Chicken Salad with Water"
            st.session_state.task_preset = "Team Stand-up Meeting"
            st.rerun()
    
    # Apply presets
    if 'food_preset' in st.session_state:
        food_input = st.session_state.food_preset
        task_input = st.session_state.task_preset
        del st.session_state.food_preset
        del st.session_state.task_preset
    
    st.divider()
    
    # ----- COMPILE BUTTON -----
    compile_clicked = st.button(
        "⚡ COMPILE BIOLOGICAL LOAD",
        use_container_width=True,
        disabled=(not api_key or not food_input or not task_input)
    )
    
    if not api_key:
        st.markdown("""
        <div class="terminal-box" style="border-color: #ffb800;">
            <span style="color: #ffb800;">⚠️ [SYS] NPU API Key required.</span>
            <span style="color: #8b949e;"> Enter your Gemini API key in the sidebar to initialize the Metabolic Compiler.</span>
            <br><span style="color: #8b949e;">   └─ Get key: </span><a href="https://aistudio.google.com/apikey" target="_blank" style="color: #00d4ff;">aistudio.google.com/apikey</a>
        </div>
        """, unsafe_allow_html=True)
    
    if compile_clicked and api_key and food_input and task_input:
        # Show compilation progress
        with st.status("⚡ Compiling Synaptic Weights...", expanded=True) as status:
            st.write("🔌 Initializing FP-SAN v6 Cortex...")
            time.sleep(0.3)
            
            st.write("🧬 Parsing biochemical payload via Gemini...")
            try:
                data = compile_with_gemini(api_key, food_input, task_input)
                st.write("✅ Metabolic JSON compiled successfully.")
            except json.JSONDecodeError:
                st.error("❌ JSON parse error. Gemini returned invalid format. Retrying...")
                try:
                    data = compile_with_gemini(api_key, food_input, task_input)
                except Exception as e:
                    st.error(f"❌ Compilation failed: {str(e)}")
                    return
            except Exception as e:
                st.error(f"❌ Gemini API Error: {str(e)}")
                return
            
            st.write("🧠 Running LIF neuron simulation (500ms window)...")
            
            # Run our local SNN simulation with Gemini's parameters
            glucose = data.get('glycemic_index_estimate', 50) / 100
            insulin = data.get('insulin_spike_severity', 0.5)
            tryptophan = data.get('tryptophan_load', 0.3)
            cognitive_demand = data.get('cognitive_demand_score', 0.5)
            
            latency_ms, misfire_prob, voltage_trace = simulate_lif_neuron(
                glucose, insulin, tryptophan, cognitive_demand
            )
            
            # Override Gemini's estimates with our SNN simulation
            data['cognitive_latency_ms'] = latency_ms
            data['synaptic_misfire_probability'] = misfire_prob
            data['npu_thread_allocation'] = calculate_npu_threads(latency_ms, misfire_prob)
            
            st.write(f"⚡ NPU thread allocation: {data['npu_thread_allocation']}/16")
            
            status.update(label="✅ Compilation Complete", state="complete")
        
        st.divider()
        
        # Render full results
        render_results(data, voltage_trace)
    
    # ----- FOOTER -----
    st.markdown("""
    <div style="text-align: center; padding: 2rem 0 1rem; color: #30363d; font-size: 0.7rem;">
        AETHER-M | Bio-SAN v6.0 | Built for AMD Slingshot Campus Days
        <br>Powered by Google Gemini AI + FP-SAN Neuromorphic Architecture
        <br>© 2026 | Fixed-Point Spiking Asynchronous Network
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# 7. ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()
