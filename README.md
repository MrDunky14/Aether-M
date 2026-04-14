# ⚙️ AETHER-M | Bio-SAN: Neuromorphic Latency Monitor

> **"Don't track calories. Track cognitive latency."**

[![Powered by Gemini](https://img.shields.io/badge/AI%20Engine-Google%20Gemini%202.0-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
[![Architecture](https://img.shields.io/badge/Neural%20Arch-FP--SAN%20v6-ff4b4b?style=for-the-badge)](./FP-SAN-Neuromorphic-Edge-OS-main/)
[![Target](https://img.shields.io/badge/Target-AMD%20Ryzen%20AI%20NPU-ED1C24?style=for-the-badge&logo=amd&logoColor=white)]()
[![RAM](https://img.shields.io/badge/Synaptic%20RAM-<50KB-00ff41?style=for-the-badge)]()
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)]()

---

## 🎯 The Challenge

**AMD Slingshot Campus Days — Food & Health App:**
> *"Design a smart solution that helps individuals make better food choices and build healthier eating habits by leveraging available data, user behavior, or contextual inputs."*

## 💡 Our Answer: A Biological Compiler

**Every health app tracks what you eat. None of them tell you how laggy your brain will get.**

**AETHER-M** reimagines the Food & Health challenge as a **hardware-level simulation**. Instead of a standard diet diary, it acts as a **"Biological Compiler"** — it translates your food intake into cognitive performance metrics using a real spiking neural network model.

### The Core Thesis
When you eat a Vada Pav before a Coding Lab, your body doesn't just "gain calories." A cascade of biochemical events occurs:

1. **Glucose Spike** → Rapid neural excitation (the "sugar rush")
2. **Insulin Response** → Exponential membrane leak (the "crash")
3. **Tryptophan Release** → Elevated spike threshold (drowsiness)
4. **Post-prandial Effect** → Increased synaptic misfire probability (brain fog)

AETHER-M models this entire cascade using a **Fixed-Point Spiking Asynchronous Network (FP-SAN v6)** — the same neuromorphic architecture designed for sub-50KB edge AI on AMD Ryzen NPUs.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    AETHER-M SYSTEM ARCHITECTURE                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────┐     ┌──────────────────┐     ┌─────────────┐ │
│  │   USER INPUT  │────▶│ GEMINI METABOLIC │────▶│  FP-SAN v6  │ │
│  │ Food + Task   │     │    COMPILER      │     │ LIF NEURON  │ │
│  │              │     │                  │     │ SIMULATION  │ │  
│  └──────────────┘     └──────────────────┘     └──────┬──────┘ │
│                              │                        │        │
│                    ┌─────────▼─────────┐    ┌────────▼───────┐ │
│                    │  BIOCHEMICAL JSON  │    │ VOLTAGE TRACE  │ │
│                    │  • Glucose Spike   │    │ • Spike Times  │ │
│                    │  • Insulin Load    │    │ • ISI Analysis │ │
│                    │  • Tryptophan      │    │ • Misfire Prob │ │
│                    │  • GI Index        │    │ • Latency (ms) │ │
│                    └─────────┬─────────┘    └────────┬───────┘ │
│                              │                       │         │
│                    ┌─────────▼───────────────────────▼───────┐ │
│                    │         NPU PATCH GENERATOR              │ │
│                    │  • C++ AMD Ryzen AI compensation code    │ │
│                    │  • Thread re-allocation (1-16 tiles)     │ │
│                    │  • Countermeasure protocols               │ │
│                    └─────────────────┬───────────────────────┘ │
│                                     │                          │
│                    ┌────────────────▼────────────────────────┐ │
│                    │       TERMINAL DASHBOARD (Streamlit)     │ │
│                    │  • Real-time voltage trace               │ │
│                    │  • Latency/Misfire metrics                │ │
│                    │  • ASCII neuron visualization            │ │
│                    │  • Metabolic parameter stack             │ │
│                    └─────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

### Three-Stage Pipeline

| Stage | Component | Technology | Purpose |
|-------|-----------|-----------|---------|
| **1. Parse** | Metabolic Compiler | Google Gemini 2.0 Flash | Translates food → biochemical JSON parameters |
| **2. Simulate** | LIF Neuron Engine | FP-SAN v6 (Python sim) | Runs 500ms spiking neural network simulation |
| **3. Patch** | NPU Patch Generator | Gemini + AMD NPU API | Generates C++ compensatory hardware code |

---

## 🧠 The FP-SAN v6 Neuromorphic Engine

AETHER-M is built on top of a real neuromorphic architecture: **FP-SAN v6** (Fixed-Point Spiking Asynchronous Network). The complete C++ implementation is included in [`/FP-SAN-Neuromorphic-Edge-OS-main/`](./FP-SAN-Neuromorphic-Edge-OS-main/).

### Key Architectural Innovations

| Module | File | Innovation |
|--------|------|-----------|
| **Hybrid 1.58-bit Matrix** | `fpsan_v6_atomic.cpp` | Ternary {-1,0,1} weights with float scalar — 99% RAM reduction |
| **Exponential Homeostasis** | `fpsan_v6_atomic.cpp` | Biological pupil dilation for degraded signal recognition |
| **Dynamic Z-Axis Neurogenesis** | `fpsan_v6_hierarchy.cpp` | Spawns abstraction layers on-demand when composite features detected |
| **Dopaminergic STDP** | `fpsan_v6_agency.cpp` | Basal ganglia reinforcement without backpropagation |
| **Ares Gauntlet** | `fpsan_tony_stark.cpp` | Survives 85% signal death + 500 frames of hostile noise |

### How We Use FP-SAN for Food Analysis

The LIF (Leaky Integrate-and-Fire) neuron model simulates how food affects the brain:

```python
# The core Bio-SAN computation:
# Food biochemistry → Neural firing parameters → Cognitive latency

membrane_potential = 0.0
leak_rate = base_leak * insulin_modifier     # Insulin increases leak (crash)
threshold = base_threshold + tryptophan_mod  # Tryptophan raises threshold (drowsy)
input_current = glucose_spike * decay^t      # Glucose provides initial current

# LIF equation: dV/dt = -leak*V + I(t)
# Time between spikes = cognitive latency
# Spike irregularity = misfire probability
```

---

## 🖥️ The Terminal Interface

AETHER-M uses a dark, high-contrast, hacker-style terminal interface to emphasize the **System Architecture** angle over a generic "Health App" aesthetic.

### What You See After Compilation:
- **🧠 SNN Voltage Trace** — ASCII visualization of the LIF neuron membrane potential over 500ms
- **⚡ C++ NPU Patch** — Generated AMD Ryzen AI compensation code
- **🧬 Metabolic Pathway** — Biochemical analysis of what happens in your body
- **📊 Raw JSON Dump** — Complete machine-readable output

### Severity Classification:
| Level | Latency | Color | Meaning |
|-------|---------|-------|---------|
| `NOMINAL` | < 120ms | 🟢 Green | Brain is sharp, go for it |
| `ELEVATED` | 120-250ms | 🟡 Amber | Slight fog, manageable |
| `HIGH` | 250-400ms | 🟠 Orange | Significant impairment |
| `CRITICAL` | > 400ms | 🔴 Red | Don't code. Go walk. |

---

## 🚀 Deployment

### Live Demo
**Deployed on Google Cloud Run:** [Service URL will be added after deployment]

### Deploy Yourself (Google Cloud Shell — Zero Local Installs)

```bash
# 1. Open Google Cloud Shell at console.cloud.google.com
# 2. Clone the repo
git clone https://github.com/YOUR_USERNAME/aether-m.git
cd aether-m

# 3. Deploy to Cloud Run (single command)
gcloud run deploy aether-m-engine \
    --source . \
    --platform managed \
    --region asia-south1 \
    --allow-unauthenticated

# 4. Done! Your URL will be printed.
```

### Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📁 Project Structure

```
aether-m/
├── app.py                              # Main Streamlit application (Bio-SAN Terminal)
├── requirements.txt                    # Python dependencies
├── Dockerfile                          # Cloud Run container configuration
├── README.md                           # This file
├── LICENSE                             # MIT License
│
└── FP-SAN-Neuromorphic-Edge-OS-main/   # The C++ Neuromorphic Engine
    ├── FP-SAN Architecture.md          # Whitepaper: Mathematical foundations
    ├── Makefile                         # Build system
    ├── src/
    │   ├── fpsan_v6_atomic.cpp         # Core: Hybrid 1.58-bit Matrix + Homeostasis
    │   ├── fpsan_v6_hierarchy.cpp      # Dynamic Z-Axis Neurogenesis
    │   ├── fpsan_v6_agency.cpp         # Dopaminergic Motor Cortex
    │   ├── fpsan_tony_stark.cpp        # The Ares Gauntlet (Survival Benchmark)
    │   └── cognitive_ecosystem.py      # Spiking Neural Network Visualizer (tkinter)
    ├── data/
    │   ├── benchmark.csv               # Performance benchmarks
    │   ├── mnist_stream.csv            # MNIST digit stream for testing
    │   └── rag_vectors.csv             # Retrieval-augmented generation vectors
    └── tools/
        ├── build_rag.py                # RAG vector builder
        ├── gen_mnist.py                # MNIST data generator
        └── generate_benchmark.py       # Benchmark generator
```

### Code Documentation

Every function in `app.py` is thoroughly documented with:
- **Module-level docstrings** explaining the architecture
- **Function-level docstrings** with parameter descriptions
- **Inline comments** explaining non-obvious logic
- **Section headers** organizing the 7 modules:

```
1. Page Config & Custom CSS     — Terminal theme system
2. SNN Simulation Engine        — LIF neuron with metabolic modulation
3. Gemini AI Module             — Metabolic Compiler prompt engineering
4. Terminal UI                  — Dark dashboard rendering
5. Sidebar                      — NPU configuration panel
6. Main Application Flow        — User interaction orchestration
7. Entry Point                  — Bootstrap
```

---

## 🔬 Technical Deep Dive

### The Metabolic Compiler (Gemini Integration)

We use **Google Gemini 2.0 Flash** with a carefully engineered prompt that:
1. Classifies food biochemistry (glycemic index, insulin response, tryptophan content)
2. Estimates cognitive demand of upcoming tasks
3. Generates AMD-style C++ compensation code
4. Returns structured JSON for deterministic parsing

**API Configuration:**
- Model: `gemini-2.0-flash` (fast inference for real-time compilation)
- Temperature: `0.3` (low for consistent, factual biochemical analysis)
- Top P: `0.8`
- Max Tokens: `2048`

### The LIF Neuron Simulation

Our Python implementation simulates a biologically-accurate Leaky Integrate-and-Fire neuron:

```
Food Input → Metabolic Parameters → LIF Modulation → Spike Train Analysis
                                                          │
                                                    ┌─────▼─────┐
                                                    │ Latency =  │
                                                    │ avg(ISI) × │
                                                    │ task_mult  │
                                                    └─────┬─────┘
                                                          │
                                                    ┌─────▼─────┐
                                                    │ Misfire =  │
                                                    │  CV(ISI)   │
                                                    │ coeff.var  │
                                                    └───────────┘
```

Where:
- **ISI** = Inter-Spike Interval (time between neuron firings)
- **CV** = Coefficient of Variation (regularity of firing pattern)
- Higher glucose → more initial current → faster spikes initially
- Higher insulin → faster membrane leak → longer ISIs later (crash)
- Higher tryptophan → elevated threshold → harder to fire (drowsiness)

---

## 🏆 Why This Wins

| Criteria | Standard Health App | AETHER-M |
|----------|-------------------|----------|
| **Concept** | Diet diary | Biological Compiler |
| **AI Usage** | List calories | Biochemical neural simulation |
| **Output** | "350 kcal" | "247ms cognitive latency, 38% misfire probability" |
| **AMD Integration** | None | C++ NPU patches targeting Ryzen AI XDNA |
| **Technical Depth** | Frontend only | Full SNN simulation + C++ neuromorphic engine |
| **Visual Design** | Generic health UI | Cyberpunk terminal dashboard |
| **Originality** | Common | First-of-kind |

---

## 🛡️ Privacy & Security

- **No backend database** — Streamlit session-only state
- **API key stored in session** — Never persisted
- **No user tracking** — Zero analytics, zero cookies
- **Open source** — Full code transparency

---

## 📄 License

MIT License — See [LICENSE](./LICENSE)

---

<div align="center">
<pre style="color: #00ff41;">
 ██████╗  ██████╗ ██╗    ██╗███████╗██████╗ ███████╗██████╗
 ██╔══██╗██╔═══██╗██║    ██║██╔════╝██╔══██╗██╔════╝██╔══██╗
 ██████╔╝██║   ██║██║ █╗ ██║█████╗  ██████╔╝█████╗  ██║  ██║
 ██╔═══╝ ██║   ██║██║███╗██║██╔══╝  ██╔══██╗██╔══╝  ██║  ██║
 ██║     ╚██████╔╝╚███╔███╔╝███████╗██║  ██║███████╗██████╔╝
 ╚═╝      ╚═════╝  ╚══╝╚══╝ ╚══════╝╚═╝  ╚═╝╚══════╝╚═════╝
</pre>
<strong>Powered by Google Gemini AI × FP-SAN v6 Neuromorphic Architecture</strong>
<br>Built for AMD Slingshot - Campus Days | Mumbai
</div>
