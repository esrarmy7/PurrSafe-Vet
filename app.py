import streamlit as st

st.set_page_config(
    page_title="PurrSafe-Vet.exe",
    page_icon="🐾",
    layout="centered",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&family=Quicksand:wght@500;600;700&display=swap');

    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Quicksand', sans-serif !important;
        background-color: #FFF5F8 !important;
        background-image:
            linear-gradient(to right, rgba(244, 143, 177, 0.15) 1px, transparent 1px),
            linear-gradient(to bottom, rgba(244, 143, 177, 0.15) 1px, transparent 1px) !important;
        background-size: 24px 24px !important;
        color: #4A3648 !important;
    }

    .main .block-container {
        max-width: 820px;
        padding-top: 1.5rem;
        padding-bottom: 2.5rem;
    }

    .pixel-window {
        background-color: #FFFFFF;
        border: 3px solid #D97B9F;
        border-radius: 6px;
        box-shadow: 5px 5px 0px #F3B8CE;
        margin-bottom: 16px;
        overflow: hidden;
    }

    .pixel-titlebar {
        background-color: #FFD6E5;
        border-bottom: 3px solid #D97B9F;
        padding: 8px 14px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    .pixel-title-text {
        font-family: 'Press Start 2P', monospace;
        font-size: 0.7rem;
        color: #5E2B44;
        letter-spacing: 0.4px;
    }

    .win-controls {
        display: flex;
        gap: 5px;
    }

    .win-btn {
        display: inline-block;
        width: 18px;
        height: 18px;
        line-height: 15px;
        text-align: center;
        font-family: 'Press Start 2P', monospace;
        font-size: 0.55rem;
        background-color: #FFFDF7;
        border: 2px solid #D97B9F;
        color: #5E2B44;
    }

    .pixel-body {
        padding: 16px 20px;
    }

    .pixel-tag {
        display: inline-block;
        font-family: 'Press Start 2P', monospace;
        font-size: 0.58rem;
        background-color: #FFF4C2;
        color: #7A5C00;
        border: 2px solid #E6C65C;
        padding: 4px 8px;
        margin-bottom: 8px;
    }

    .pixel-subtitle {
        font-family: 'VT323', monospace;
        font-size: 1.35rem;
        color: #7A4B6A;
        margin: 0;
    }

    .alert-popup-window {
        background-color: #FFF9FC;
        border: 3px solid #E57399;
        border-radius: 14px;
        box-shadow: 0 8px 0px #F6C6D8;
        margin: 14px 0;
        overflow: hidden;
    }

    .alert-popup-bar {
        background-color: #FF85B3;
        padding: 9px 14px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        color: #FFFFFF;
        font-family: 'Press Start 2P', monospace;
        font-size: 0.65rem;
    }

    .alert-popup-body {
        background-color: #FFFFFF;
        margin: 10px;
        border: 2px solid #F4B8CE;
        border-radius: 12px;
        padding: 16px 18px;
        text-align: center;
    }

    .alert-heading {
        font-family: 'Press Start 2P', monospace;
        font-size: 0.8rem;
        color: #5E2B44;
        margin-bottom: 8px;
    }

    .alert-details {
        text-align: left;
        background-color: #FFF5F8;
        border: 1.5px dashed #E57399;
        border-radius: 10px;
        padding: 10px 14px;
        margin-top: 10px;
        color: #6B213E;
        font-weight: 600;
    }

    .status-safe {
        background-color: #EBFFF5;
        border: 2.5px solid #5CC99B;
        box-shadow: 3px 3px 0px #B5EED6;
        padding: 12px 14px;
        margin-top: 10px;
        color: #145239;
        font-weight: 700;
    }

    input, textarea, [data-baseweb="input"] > div, [data-baseweb="select"] > div {
        border-radius: 6px !important;
        border: 2px solid #D97B9F !important;
        background-color: #FFFDFE !important;
    }

    .stButton > button {
        font-family: 'Quicksand', sans-serif !important;
        font-size: 0.98rem !important;
        font-weight: 700 !important;
        background-color: #C8B8E8 !important;
        color: #3D2C54 !important;
        border: 2.5px solid #B39DDB !important;
        border-radius: 999px !important;
        box-shadow: 0 4px 0px #A48FD4 !important;
        padding: 10px 18px !important;
        transition: all 0.2s ease !important;
    }

    .stButton > button:hover {
        background-color: #FF9EC4 !important;
        color: #FFFFFF !important;
        border-color: #F06292 !important;
        box-shadow: 0 4px 14px rgba(240, 98, 146, 0.45) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

LAB_RANGES = {
    "cat": {
        "HGB": {"name": "Hemoglobin (HGB)", "unit": "g/dL", "min": 9.0, "max": 15.0, "low": "anemia", "high": "dehydration"},
        "WBC": {"name": "White Blood Cells (WBC)", "unit": "x10^9/L", "min": 5.5, "max": 19.5, "low": "low_wbc", "high": "infection"},
        "Creatinine": {"name": "Creatinine", "unit": "mg/dL", "min": 0.8, "max": 1.8, "low": None, "high": "renal"},
        "Urea": {"name": "Urea (BUN)", "unit": "mg/dL", "min": 16.0, "max": 36.0, "low": None, "high": "renal_or_dehydration"},
        "ALT": {"name": "Liver Enzyme (ALT)", "unit": "U/L", "min": 12.0, "max": 130.0, "low": None, "high": "liver"},
    },
    "dog": {
        "HGB": {"name": "Hemoglobin (HGB)", "unit": "g/dL", "min": 12.0, "max": 18.0, "low": "anemia", "high": "dehydration"},
        "WBC": {"name": "White Blood Cells (WBC)", "unit": "x10^9/L", "min": 6.0, "max": 17.0, "low": "low_wbc", "high": "infection"},
        "Creatinine": {"name": "Creatinine", "unit": "mg/dL", "min": 0.5, "max": 1.6, "low": None, "high": "renal"},
        "Urea": {"name": "Urea (BUN)", "unit": "mg/dL", "min": 7.0, "max": 27.0, "low": None, "high": "renal_or_dehydration"},
        "ALT": {"name": "Liver Enzyme (ALT)", "unit": "U/L", "min": 10.0, "max": 100.0, "low": None, "high": "liver"},
    },
}

DRUGS = {
    "Albuterol Sulfate": {
        "category": "Bronchodilator",
        "dose": {"cat": 0.05, "dog": 0.05},
        "conc": 2.0,
        "conds": ["Heart Disease", "Cardiomegaly", "Hypertension"],
        "flags": [],
        "note": "Beta-2 agonist; may cause tachycardia or arrhythmias. Use with caution in cardiac patients.",
    },
    "Aminophylline": {
        "category": "Bronchodilator",
        "dose": {"cat": 5.0, "dog": 10.0},
        "conc": 25.0,
        "conds": ["Heart Disease", "Cardiomegaly", "Seizures"],
        "flags": ["renal", "liver"],
        "note": "Narrow therapeutic index; caution in severe cardiac, hepatic, or renal impairment.",
    },
    "Amoxicillin": {
        "category": "Antibiotic (Penicillin)",
        "dose": {"cat": 10.0, "dog": 10.0},
        "conc": 50.0,
        "conds": ["Penicillin Allergy"],
        "flags": [],
        "note": "Contraindicated in patients with known penicillin hypersensitivity.",
    },
    "Amikacin Sulfate": {
        "category": "Aminoglycoside Antibiotic",
        "dose": {"cat": 15.0, "dog": 15.0},
        "conc": 50.0,
        "conds": ["Renal Disease", "Dehydration"],
        "flags": ["renal", "renal_or_dehydration", "dehydration"],
        "note": "High nephrotoxicity risk; avoid or adjust closely in renal impairment or dehydration.",
    },
    "Amlodipine Besylate": {
        "category": "Antihypertensive",
        "dose": {"cat": 0.125, "dog": 0.1},
        "conc": 1.0,
        "conds": ["Hypotension"],
        "flags": ["liver"],
        "note": "Use with caution in hepatic impairment or hypotensive patients.",
    },
    "Meloxicam": {
        "category": "NSAID",
        "dose": {"cat": 0.05, "dog": 0.2},
        "conc": 5.0,
        "conds": ["Renal Disease", "Dehydration"],
        "flags": ["renal", "renal_or_dehydration", "dehydration", "liver"],
        "note": "NSAIDs carry significant renal and GI risk in dehydrated or renally impaired patients.",
    },
    "Furosemide": {
        "category": "Loop Diuretic",
        "dose": {"cat": 2.0, "dog": 2.0},
        "conc": 50.0,
        "conds": ["Dehydration"],
        "flags": ["dehydration"],
        "note": "Can worsen dehydration and electrolyte imbalances; restore hydration first.",
    },
    "Metronidazole": {
        "category": "Antibiotic / Antiprotozoal",
        "dose": {"cat": 12.5, "dog": 15.0},
        "conc": 50.0,
        "conds": ["Liver Disease"],
        "flags": ["liver"],
        "note": "Hepatically metabolized; consider dose reduction in liver dysfunction.",
    },
    "Doxycycline": {
        "category": "Tetracycline Antibiotic",
        "dose": {"cat": 5.0, "dog": 5.0},
        "conc": 20.0,
        "conds": [],
        "flags": [],
        "note": "Administer with food or water flush to reduce risk of esophagitis.",
    },
    "Omeprazole": {
        "category": "Proton Pump Inhibitor",
        "dose": {"cat": 1.0, "dog": 1.0},
        "conc": 10.0,
        "conds": [],
        "flags": [],
        "note": "Used for gastric acid suppression and mucosal protection.",
    },
    "Maropitant Citrate": {
        "category": "Antiemetic",
        "dose": {"cat": 1.0, "dog": 2.0},
        "conc": 10.0,
        "conds": ["GI Obstruction"],
        "flags": ["liver"],
        "note": "Hepatically metabolized; rule out mechanical GI obstruction before use.",
    },
    "Tramadol HCl": {
        "category": "Analgesic",
        "dose": {"cat": 2.0, "dog": 3.0},
        "conc": 25.0,
        "conds": ["Seizures"],
        "flags": ["renal", "liver"],
        "note": "Use cautiously in seizure-prone patients or severe hepatic/renal dysfunction.",
    },
}
PIXEL_PAW_SVG = """
<svg width="64" height="64" viewBox="0 0 12 12" shape-rendering="crispEdges" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="3" width="2" height="2" fill="#D97B9F"/>
  <rect x="3" y="3" width="1" height="1" fill="#FFD6E5"/>
  <rect x="5" y="2" width="2" height="2" fill="#D97B9F"/>
  <rect x="6" y="2" width="1" height="1" fill="#FFD6E5"/>
  <rect x="8" y="3" width="2" height="2" fill="#D97B9F"/>
  <rect x="9" y="3" width="1" height="1" fill="#FFD6E5"/>
  <rect x="4" y="6" width="4" height="1" fill="#D97B9F"/>
  <rect x="3" y="7" width="6" height="2" fill="#FFD6E5"/>
  <rect x="4" y="9" width="4" height="1" fill="#D97B9F"/>
  <rect x="5" y="7" width="2" height="1" fill="#FF9EBB"/>
</svg>
"""
PIXEL_HEART_SVG = """
<svg width="44" height="40" viewBox="0 0 11 10" shape-rendering="crispEdges" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="1" width="2" height="1" fill="#5E2B44"/>
  <rect x="7" y="1" width="2" height="1" fill="#5E2B44"/>
  <rect x="1" y="2" width="4" height="2" fill="#FF85B3"/>
  <rect x="6" y="2" width="4" height="2" fill="#FF85B3"/>
  <rect x="1" y="4" width="9" height="2" fill="#FF85B3"/>
  <rect x="2" y="6" width="7" height="1" fill="#FF85B3"/>
  <rect x="3" y="7" width="5" height="1" fill="#FF85B3"/>
  <rect x="4" y="8" width="3" height="1" fill="#FF85B3"/>
  <rect x="5" y="9" width="1" height="1" fill="#5E2B44"/>
  <rect x="8" y="2" width="1" height="1" fill="#FFF4C2"/>
</svg>
"""

DEFAULT_STATE = {
    "species": "cat",
    "weight": 0.0,
    "drug_key": "Albuterol Sulfate",
    "conditions": [],
    "hgb": 0.0,
    "wbc": 0.0,
    "creat": 0.0,
    "urea": 0.0,
    "alt": 0.0,
    "alert_ack": False,
}

for k, v in DEFAULT_STATE.items():
    if k not in st.session_state:
        st.session_state[k] = v


def reset_form():
    for k, v in DEFAULT_STATE.items():
        st.session_state[k] = v


st.markdown(
    f"""
    <div class="pixel-window">
        <div class="pixel-titlebar">
            <span class="pixel-title-text">PurrSafe-Vet.exe</span>
            <div class="win-controls">
                <span class="win-btn">-</span>
                <span class="win-btn">□</span>
                <span class="win-btn">×</span>
            </div>
        </div>
        <div class="pixel-body" style="display: flex; align-items: center; gap: 16px;">
            <div>{PIXEL_PAW_SVG}</div>
            <div>
                <span class="pixel-tag">CLINICAL EXPERT SYSTEM</span>
                <p class="pixel-subtitle">Rule-based dosage calculator, lab interpreter & safety checker</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="pixel-window">
        <div class="pixel-titlebar">
            <span class="pixel-title-text">01_Patient_&_Drug.sys</span>
            <div class="win-controls">
                <span class="win-btn">-</span>
                <span class="win-btn">□</span>
                <span class="win-btn">×</span>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

c1, c2 = st.columns(2)
with c1:
    species = st.selectbox(
        "Species",
        ["cat", "dog"],
        key="species",
        format_func=lambda x: "Cat" if x == "cat" else "Dog",
    )
with c2:
    weight = st.number_input(
        "Weight (kg)",
        min_value=0.0,
        max_value=200.0,
        step=0.1,
        key="weight",
    )

drug_key = st.selectbox(
    "Selected Medication",
    list(DRUGS.keys()),
    key="drug_key",
    format_func=lambda k: f"{k} ({DRUGS[k]['category']})",
)

conditions = st.multiselect(
    "Medical Conditions / History",
    [
        "Asthma",
        "Heart Disease",
        "Cardiomegaly",
        "Hypertension",
        "Renal Disease",
        "Dehydration",
        "Penicillin Allergy",
        "Seizures",
        "Liver Disease",
        "GI Obstruction",
        "Hypotension",
    ],
    key="conditions",
)

st.markdown(
    """
    <div class="pixel-window" style="margin-top: 16px;">
        <div class="pixel-titlebar">
            <span class="pixel-title-text">02_Lab_Panel.dat</span>
            <div class="win-controls">
                <span class="win-btn">-</span>
                <span class="win-btn">□</span>
                <span class="win-btn">×</span>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

l1, l2, l3 = st.columns(3)
with l1:
    hgb = st.number_input("HGB (g/dL)", min_value=0.0, max_value=30.0, step=0.1, key="hgb")
    wbc = st.number_input("WBC (x10^9/L)", min_value=0.0, max_value=80.0, step=0.1, key="wbc")
with l2:
    creat = st.number_input("Creatinine (mg/dL)", min_value=0.0, max_value=20.0, step=0.1, key="creat")
    urea = st.number_input("Urea (mg/dL)", min_value=0.0, max_value=250.0, step=1.0, key="urea")
with l3:
    alt = st.number_input("ALT (U/L)", min_value=0.0, max_value=1000.0, step=1.0, key="alt")

st.markdown(
    """
    <div class="pixel-window" style="margin-top: 16px;">
        <div class="pixel-titlebar">
            <span class="pixel-title-text">03_Expert_Decision.out</span>
            <div class="win-controls">
                <span class="win-btn">-</span>
                <span class="win-btn">□</span>
                <span class="win-btn">×</span>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

max_w = 25.0 if species == "cat" else 110.0

if weight <= 0:
    st.info("Enter a valid weight greater than 0 kg to calculate dosage and evaluate clinical rules.")
elif weight > max_w:
    st.markdown(
        f"""
        <div class="alert-popup-window">
            <div class="alert-popup-bar">
                <span>SAFETY_CHECK.EXE</span>
                <span>- □ ×</span>
            </div>
            <div class="alert-popup-body">
                <div>{PIXEL_HEART_SVG}</div>
                <div class="alert-heading">UH OH! Weight Check Alert</div>
                <p style="margin: 0; color: #5E2B44; font-weight: 600;">
                    Entered weight (<b>{weight} kg</b>) exceeds typical range for a <b>{species}</b> (max {max_w} kg).
                </p>
                <div class="alert-details">
                    • Please verify decimal placement before calculating any medication dose.<br>
                    • Dose calculation is paused until a realistic weight is entered.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if not st.session_state.alert_ack:
        if st.button("Got it, I'll check the weight~"):
            st.session_state.alert_ack = True
            st.rerun()
else:
    drug = DRUGS[drug_key]
    dose_rate = drug["dose"][species]
    conc = drug["conc"]
    mg_total = weight * dose_rate
    ml_total = mg_total / conc

    m1, m2 = st.columns(2)
    m1.metric("Calculated Dose (mg)", f"{mg_total:.3f} mg")
    m2.metric("Volume to Administer (ml)", f"{ml_total:.3f} ml")

    st.markdown(
        f"""
        <div class="pixel-window" style="margin-top: 12px; margin-bottom: 12px;">
            <div class="pixel-titlebar">
                <span class="pixel-title-text">Calculation_Formula.txt</span>
                <div class="win-controls">
                    <span class="win-btn">-</span>
                    <span class="win-btn">□</span>
                    <span class="win-btn">×</span>
                </div>
            </div>
            <div class="pixel-body" style="padding: 12px 16px;">
                <p style="margin: 0 0 6px 0;">
                    <b>1. Dose (mg):</b> <code>{weight} kg × {dose_rate} mg/kg = {mg_total:.3f} mg</code>
                </p>
                <p style="margin: 0;">
                    <b>2. Volume (ml):</b> <code>{mg_total:.3f} mg ÷ {conc} mg/ml = {ml_total:.3f} ml</code>
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    flags = []
    ranges = LAB_RANGES[species]
    lab_inputs = {"HGB": hgb, "WBC": wbc, "Creatinine": creat, "Urea": urea, "ALT": alt}

    st.markdown("**Lab Findings:**")
    for code, val in lab_inputs.items():
        r = ranges[code]
        if val < r["min"]:
            st.write(f"• **{r['name']}**: LOW ({val} {r['unit']}) — Ref: {r['min']}–{r['max']}")
            if r["low"]:
                flags.append(r["low"])
        elif val > r["max"]:
            st.write(f"• **{r['name']}**: HIGH ({val} {r['unit']}) — Ref: {r['min']}–{r['max']}")
            if r["high"]:
                flags.append(r["high"])
        else:
            st.write(f"• **{r['name']}**: Normal ({val} {r['unit']})")

    matched_conds = [c for c in conditions if c in drug["conds"]]
    matched_flags = [f for f in flags if f in drug["flags"]]

    if matched_conds or matched_flags:
        reasons = []
        if matched_conds:
            reasons.append("Conditions: " + ", ".join(matched_conds))
        if matched_flags:
            reasons.append("Lab Flags: " + ", ".join(matched_flags))

        st.markdown(
            f"""
            <div class="alert-popup-window">
                <div class="alert-popup-bar">
                    <span>CONFLICT_ALERT.EXE</span>
                    <span>- □ ×</span>
                </div>
                <div class="alert-popup-body">
                    <div>{PIXEL_HEART_SVG}</div>
                    <div class="alert-heading">UH OH! Potential Conflict Detected</div>
                    <p style="margin: 0; color: #5E2B44; font-weight: 600;">
                        Review <b>{drug_key}</b> carefully before clinical administration.
                    </p>
                    <div class="alert-details">
                        • <b>Triggered by:</b> {' | '.join(reasons)}<br>
                        • <b>Clinical note:</b> {drug['note']}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if not st.session_state.alert_ack:
            if st.button("Got it, I reviewed the alert~"):
                st.session_state.alert_ack = True
                st.rerun()
    else:
        st.markdown(
            f"""
            <div class="status-safe">
                [SAFE TO PROCEED] No rule conflicts detected for {drug_key} with current patient inputs.
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")
    if st.button("Confirm & Start New Case"):
        reset_form()
        st.rerun()
