# app.py - CARE-X (Final: clear separation between T0 and T6 columns)
import streamlit as st

st.set_page_config(
    page_title="CARE-X | Escalation Support Framework",
    page_icon="⚕️",
    layout="wide"
)

st.markdown("""
<style>
    /* ===== GLOBAL FONT IMPROVEMENTS ===== */
    body, .stApp, div, p, span, label {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .main-header {
        background: linear-gradient(135deg, #1b4d6e 0%, #2c6e9e 100%);
        padding: 0.8rem 1.5rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        color: white;
    }
    .main-header h2 {
        font-weight: 600;
        letter-spacing: 0.5px;
    }
    
    .patient-card {
        background-color: #f5f7fa;
        padding: 0.8rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        border-left: 4px solid #2c6e9e;
        color: #1a2a3a;
        box-shadow: 0 1px 2px rgba(0,0,0,0.05);
    }
    .patient-card h4 {
        color: #1b4d6e;
        font-weight: 700;
        margin-bottom: 0.3rem;
        font-size: 1.1rem;
    }
    .patient-card p {
        color: #2c3e50;
        line-height: 1.4;
    }
    
    .section-header {
        background-color: #e8edf2;
        padding: 0.2rem 0.6rem;
        border-radius: 0.3rem;
        margin: 0.5rem 0 0.3rem 0;
        font-weight: 700;
        color: #1b4d6e;
        border-left: 3px solid #2c6e9e;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 0.3px;
    }
    
    .metric-box {
        background-color: #f5f7fa;
        padding: 0.3rem;
        border-radius: 0.5rem;
        text-align: center;
        font-weight: 500;
        color: #1a2a3a;
        border: 1px solid #e0e6ed;
    }
    .metric-box strong {
        color: #1b4d6e;
        font-weight: 700;
    }
    
    .alert-critical {
        background-color: #fef3f2;
        border-left: 4px solid #c0392b;
        padding: 0.6rem;
        border-radius: 0.5rem;
        margin: 0.3rem 0;
        color: #2c3e50;
        font-size: 0.85rem;
        font-weight: 500;
    }
    .alert-critical strong {
        color: #c0392b;
        font-weight: 700;
    }
    
    .alert-high {
        background-color: #fff8e8;
        border-left: 4px solid #e67e22;
        padding: 0.6rem;
        border-radius: 0.5rem;
        margin: 0.3rem 0;
        color: #2c3e50;
        font-size: 0.85rem;
        font-weight: 500;
    }
    .alert-high strong {
        color: #e67e22;
        font-weight: 700;
    }
    
    .time-header {
        background-color: #2c6e9e;
        padding: 0.3rem;
        border-radius: 0.3rem;
        text-align: center;
        color: white;
        font-weight: 700;
        margin-bottom: 0.5rem;
        font-size: 0.85rem;
        letter-spacing: 0.5px;
    }
    
    hr {
        margin: 0.3rem 0;
    }
    
    .compact-section-header {
        margin-top: 0.5rem;
        margin-bottom: 0.3rem;
        font-weight: 700;
        font-size: 0.8rem;
        color: #1b4d6e;
        border-left: 2px solid #2c6e9e;
        padding-left: 0.4rem;
        text-transform: uppercase;
        letter-spacing: 0.3px;
    }

    /* Hide default Streamlit labels */
    div.stNumberInput label {
        display: none !important;
    }
    
    /* Remove extra spacing from containers */
    div.element-container {
        margin-bottom: 0rem !important;
    }
    .stNumberInput {
        margin-bottom: 0rem !important;
    }

    /* ===== CLEAR SEPARATION BETWEEN T=0 AND T=6 COLUMNS ===== */
    div[data-testid="stHorizontalBlock"] {
        gap: 1.5rem !important;    /* Increased gap for clear column separation */
    }
    div[data-testid="column"] {
        padding-left: 0.05rem !important;
        padding-right: 0.05rem !important;
    }
    section[data-testid="column"] > div:first-child {
        padding: 0 !important;
    }
    
    /* ===== IMPROVED SELECT BOX VISIBILITY ===== */
    .stSelectbox label {
        font-weight: 600 !important;
        color: #1b4d6e !important;
        font-size: 0.85rem !important;
    }
    
    /* ===== IMPROVED BUTTON VISIBILITY ===== */
    .stButton button {
        font-weight: 600 !important;
        background-color: #2c6e9e !important;
        color: white !important;
        border: none !important;
    }
    .stButton button:hover {
        background-color: #1b4d6e !important;
    }
    
    /* ===== CAPTION TEXT IMPROVEMENT ===== */
    .stCaption {
        color: #5a6e7c !important;
        font-weight: 500 !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# CALCULATION FUNCTIONS
# ============================================================================

def calculate_map(sbp, dbp):
    if sbp > 0 and dbp > 0:
        return dbp + (sbp - dbp) / 3
    return 0

def calculate_shock_index(hr, sbp):
    if sbp > 0 and hr > 0:
        return hr / sbp
    return 0

def calculate_pf_ratio(po2, fio2=0.21):
    if po2 > 0:
        return po2 / fio2
    return 0

# ============================================================================
# PATIENT DATA
# ============================================================================

PATIENTS = {
    "Patient 1": {
        "title": "The Masked Compensator",
        "subtitle": "Occult Relative Hypotension & Microcirculatory Failure",
        "age": 72,
        "gender": "Female",
        "comorbidities": "Severe chronic hypertension, Type 2 diabetes mellitus",
        "medications": "ARB (Telmisartan), SGLT2 inhibitor (Empagliflozin)",
        "baseline": "Documented baseline SBP: 145–155 mmHg",
        "presentation": "Suspected urosepsis",
        "baseline_sbp": 150,
        "t0": {
            "temp": 38.2, "hr": 95, "sbp": 118, "dbp": 70, "rr": 20, "crt": 2.0, "spo2": 96,
            "lactate": 1.9, "hb": 135, "hct": 40, "wbc": 16.5, "plt": 250, "crp": 120, "pct": 3.5,
            "bun": 35, "creatinine": 1.2, "glucose": 110, "potassium": 4.2, "sodium": 138,
            "ph": 7.38, "pco2": 40, "po2": 85, "hco3": 22,
            "troponin": 18, "ntprobnp": 280, "ckmb": 2.5,
            "ddimer": 350, "inr": 1.1
        },
        "t6": {
            "temp": 38.5, "hr": 112, "sbp": 108, "dbp": 68, "rr": 22, "crt": 4.0, "spo2": 94,
            "lactate": 2.3, "hb": 128, "hct": 38, "wbc": 18.2, "plt": 220, "crp": 145, "pct": 3.8,
            "bun": 42, "creatinine": 1.4, "glucose": 105, "potassium": 4.0, "sodium": 136,
            "ph": 7.31, "pco2": 42, "po2": 78, "hco3": 15,
            "troponin": 48, "ntprobnp": 320, "ckmb": 4.2,
            "ddimer": 380, "inr": 1.1
        }
    },
    "Patient 2": {
        "title": "The Respiratory Crash",
        "subtitle": "The Post-Intubation Collapse Trap",
        "age": 60,
        "gender": "Male",
        "comorbidities": "Severe community-acquired pneumonia",
        "medications": "None reported",
        "baseline": "Sick at home for 5 days with high fevers and poor oral intake",
        "presentation": "Profound fatigue, respiratory exhaustion",
        "baseline_sbp": 120,
        "t0": {
            "temp": 39.1, "hr": 118, "sbp": 100, "dbp": 60, "rr": 38, "crt": 3.0, "spo2": 88,
            "lactate": 4.5, "hb": 125, "hct": 37, "wbc": 21.0, "plt": 180, "crp": 240, "pct": 8.2,
            "bun": 45, "creatinine": 1.5, "glucose": 140, "potassium": 4.5, "sodium": 135,
            "ph": 7.25, "pco2": 55, "po2": 55, "hco3": 18,
            "troponin": 25, "ntprobnp": 180, "ckmb": 3.5,
            "ddimer": 450, "inr": 1.2
        },
        "t6": {
            "temp": 39.3, "hr": 0, "sbp": 0, "dbp": 0, "rr": 0, "crt": 5.0, "spo2": 70,
            "lactate": 6.8, "hb": 118, "hct": 35, "wbc": 22.5, "plt": 150, "crp": 260, "pct": 9.1,
            "bun": 52, "creatinine": 1.8, "glucose": 150, "potassium": 5.2, "sodium": 132,
            "ph": 7.10, "pco2": 65, "po2": 45, "hco3": 15,
            "troponin": 85, "ntprobnp": 250, "ckmb": 8.5,
            "ddimer": 480, "inr": 1.4
        }
    },
    "Patient 3": {
        "title": "The Illusion of Stability",
        "subtitle": "Metabolic Crisis and Volume Overload Trap",
        "age": 65,
        "gender": "Male",
        "comorbidities": "Severe ischemic heart disease (IHD), baseline diastolic dysfunction",
        "medications": "Beta-blocker (Metoprolol)",
        "baseline": "Hyperglycemic Hyperosmolar State (HHS)",
        "presentation": "Severe confusion, extreme lethargy, profound dehydration",
        "baseline_sbp": 120,
        "t0": {
            "temp": 37.5, "hr": 98, "sbp": 92, "dbp": 58, "rr": 18, "crt": 2.0, "spo2": 94,
            "lactate": 2.1, "hb": 160, "hct": 48, "wbc": 11.5, "plt": 200, "crp": 25, "pct": 0.15,
            "bun": 65, "creatinine": 2.1, "glucose": 850, "potassium": 4.8, "sodium": 125,
            "ph": 7.35, "pco2": 40, "po2": 88, "hco3": 22,
            "troponin": 30, "ntprobnp": 400, "ckmb": 3.0,
            "ddimer": 450, "inr": 1.1
        },
        "t6": {
            "temp": 37.8, "hr": 115, "sbp": 105, "dbp": 65, "rr": 24, "crt": 4.5, "spo2": 89,
            "lactate": 4.8, "hb": 138, "hct": 41, "wbc": 12.5, "plt": 180, "crp": 35, "pct": 0.18,
            "bun": 72, "creatinine": 2.3, "glucose": 620, "potassium": 4.2, "sodium": 130,
            "ph": 7.24, "pco2": 50, "po2": 50, "hco3": 16,
            "troponin": 350, "ntprobnp": 3500, "ckmb": 25,
            "ddimer": 480, "inr": 1.2
        }
    }
}

def init_patient_session(selected):
    patient = PATIENTS[selected]
    all_params = [
        'temp', 'hr', 'sbp', 'dbp', 'rr', 'crt', 'spo2',
        'lactate', 'hb', 'hct', 'wbc', 'plt', 'crp', 'pct',
        'bun', 'creatinine', 'glucose', 'potassium', 'sodium',
        'ph', 'pco2', 'po2', 'hco3',
        'troponin', 'ntprobnp', 'ckmb',
        'ddimer', 'inr'
    ]
    for time in ['t0', 't6']:
        for param in all_params:
            key = f"{time}_{param}_{selected}"
            if key not in st.session_state:
                st.session_state[key] = patient[time][param]

def main():
    st.markdown("""
    <div class="main-header">
        <h2>⚕️ CARE-X | Escalation Support Framework</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Fixed-width top-level columns
    left_col, spacer, col_t0, col_t6, filler = st.columns(
        [1.3, 0.05, 0.85, 0.85, 0.1],
        gap="small"
    )
    
    # ===== LEFT PANEL =====
    with left_col:
        selected = st.selectbox("Select Patient:", list(PATIENTS.keys()))
        init_patient_session(selected)
        patient = PATIENTS[selected]
        
        t6_sbp = st.session_state[f"t6_sbp_{selected}"]
        t6_dbp = st.session_state[f"t6_dbp_{selected}"]
        t6_hr = st.session_state[f"t6_hr_{selected}"]
        t6_crt = st.session_state[f"t6_crt_{selected}"]
        t6_lactate = st.session_state[f"t6_lactate_{selected}"]
        t6_ph = st.session_state[f"t6_ph_{selected}"]
        t6_trop = st.session_state[f"t6_troponin_{selected}"]
        
        st.markdown(f"""
        <div class="patient-card">
            <h4>📋 {patient['title']}</h4>
            <p style="font-size:0.85rem; color:#1b4d6e; margin:0.2rem 0; font-weight:600;"><strong>{patient['subtitle']}</strong></p>
            <p style="font-size:0.85rem; margin:0.2rem 0;"><strong>📌 {patient['age']} yrs</strong> | {patient['gender']}</p>
            <p style="font-size:0.8rem; margin:0.2rem 0;"><strong>🏥 PMH:</strong> {patient['comorbidities']}</p>
            <p style="font-size:0.8rem; margin:0.2rem 0;"><strong>💊 Meds:</strong> {patient['medications']}</p>
            <p style="font-size:0.8rem; margin:0.2rem 0;"><strong>📊 Baseline:</strong> {patient['baseline']}</p>
            <p style="font-size:0.8rem; margin:0.2rem 0;"><strong>🚨 Presentation:</strong> {patient['presentation']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        t0_map = calculate_map(st.session_state[f"t0_sbp_{selected}"], st.session_state[f"t0_dbp_{selected}"])
        t0_si = calculate_shock_index(st.session_state[f"t0_hr_{selected}"], st.session_state[f"t0_sbp_{selected}"])
        t0_pf = calculate_pf_ratio(st.session_state[f"t0_po2_{selected}"])
        t6_map = calculate_map(t6_sbp, t6_dbp)
        t6_si = calculate_shock_index(t6_hr, t6_sbp)
        t6_pf = calculate_pf_ratio(st.session_state[f"t6_po2_{selected}"])
        
        st.markdown('<div class="section-header">📊 Derived Parameters</div>', unsafe_allow_html=True)
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown(f"""<div class="metric-box"><strong>T=0</strong><br>MAP: {t0_map:.1f}<br>Shock Index: {t0_si:.2f}<br>P/F Ratio: {t0_pf:.0f}</div>""", unsafe_allow_html=True)
        with col_b:
            st.markdown(f"""<div class="metric-box"><strong>T=6</strong><br>MAP: {t6_map:.1f}<br>Shock Index: {t6_si:.2f}<br>P/F Ratio: {t6_pf:.0f}</div>""", unsafe_allow_html=True)
        
        st.markdown('<div class="section-header">🎯 Gray Area Assessment </div>', unsafe_allow_html=True)
        if patient["baseline_sbp"] - t6_sbp > 30 and t6_sbp > 0:
            st.markdown(f"""<div class="alert-high"><strong>⚠️ Relative Hypotension Detected</strong><br>Current SBP {t6_sbp} mmHg with baseline {patient['baseline_sbp']} mmHg.</div>""", unsafe_allow_html=True)
        if t6_crt >= 4:
            st.markdown(f"""<div class="alert-high"><strong>⚠️ Prolonged CRT</strong><br>CRT {t6_crt} sec - microcirculatory failure.</div>""", unsafe_allow_html=True)
        if t6_ph < 7.35 and t6_lactate > 2:
            st.markdown(f"""<div class="alert-high"><strong>⚠️ Metabolic Acidosis</strong><br>pH {t6_ph} | Lactate {t6_lactate} mmol/L</div>""", unsafe_allow_html=True)
        t0_original = PATIENTS[selected]['t0']['troponin']
        if t6_trop > t0_original * 1.5 and t6_trop > 20:
            st.markdown(f"""<div class="alert-critical"><strong>⚠️ Dynamic Troponin Rise</strong><br>{t0_original} → {t6_trop} ng/L</div>""", unsafe_allow_html=True)
        
        confidence = 0
        if t6_lactate > 4: confidence += 25
        elif t6_lactate > 2.2: confidence += 10
        if t6_crt >= 4: confidence += 20
        elif t6_crt >= 3: confidence += 10
        if t6_ph < 7.25: confidence += 20
        elif t6_ph < 7.35: confidence += 10
        confidence = min(confidence, 100)
        
        if confidence >= 70:
            level, bg, msg = "HIGH", "#fef3f2", "Multiple gray-area traps present. Immediate escalation recommended."
        elif confidence >= 40:
            level, bg, msg = "MODERATE", "#fff8e8", "Concerning features present. Escalation consideration is reasonable."
        else:
            level, bg, msg = "LOW", "#e8f4fd", "Data are mostly reassuring. Continue monitoring."
        st.markdown(f"""<div style="background-color: {bg}; padding: 0.5rem; border-radius: 0.5rem; margin: 0.5rem 0; border-left: 4px solid #2c6e9e;"><strong>ESCALATION UNCERTAINTY: {level}</strong><br><small>{msg}</small><br><strong>Confidence: {confidence}%</strong></div>""", unsafe_allow_html=True)
        
        if "Patient 2" in selected:
            st.markdown("""<div class="alert-critical"><strong>🚨 RESUSCITATE BEFORE INTUBATE</strong><br>High risk for PEA arrest during RSI. Optimize hemodynamics FIRST.</div>""", unsafe_allow_html=True)
        if "Patient 3" in selected:
            st.markdown("""<div class="alert-critical"><strong>⚠️ STOP FURTHER FLUID RESUSCITATION</strong><br>Cardiopulmonary decompensation detected. Pause fluids, escalate to ICU.</div>""", unsafe_allow_html=True)
        
        if st.button("🔄 Reset to Default", use_container_width=True):
            all_params = ['temp', 'hr', 'sbp', 'dbp', 'rr', 'crt', 'spo2', 'lactate', 'hb', 'hct', 'wbc', 'plt', 'crp', 'pct', 'bun', 'creatinine', 'glucose', 'potassium', 'sodium', 'ph', 'pco2', 'po2', 'hco3', 'troponin', 'ntprobnp', 'ckmb', 'ddimer', 'inr']
            for time in ['t0', 't6']:
                for param in all_params:
                    st.session_state[f"{time}_{param}_{selected}"] = PATIENTS[selected][time][param]
            st.rerun()
    
    # ===== T=0 COLUMN =====
    with col_t0:
        st.markdown('<div class="time-header">📋 T=0 (Admission)</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="compact-section-header">🌡️ Vital Signs</div>', unsafe_allow_html=True)
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Temp (°C)</span>', unsafe_allow_html=True)
        with c2: st.number_input("temp", min_value=35.0, max_value=42.0, step=0.1, key=f"t0_temp_{selected}", format="%.1f", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">HR (bpm)</span>', unsafe_allow_html=True)
        with c2: st.number_input("hr", min_value=0, max_value=250, step=5, key=f"t0_hr_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">SBP (mmHg)</span>', unsafe_allow_html=True)
        with c2: st.number_input("sbp", min_value=0, max_value=250, step=5, key=f"t0_sbp_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">DBP (mmHg)</span>', unsafe_allow_html=True)
        with c2: st.number_input("dbp", min_value=0, max_value=150, step=5, key=f"t0_dbp_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">RR (/min)</span>', unsafe_allow_html=True)
        with c2: st.number_input("rr", min_value=0, max_value=60, step=2, key=f"t0_rr_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">CRT (sec)</span>', unsafe_allow_html=True)
        with c2: st.number_input("crt", min_value=0.5, max_value=10.0, step=0.5, key=f"t0_crt_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">SpO₂ (%)</span>', unsafe_allow_html=True)
        with c2: st.number_input("spo2", min_value=50, max_value=100, step=1, key=f"t0_spo2_{selected}", label_visibility="collapsed")
        
        st.markdown('<div class="compact-section-header">🧪 Laboratory Values</div>', unsafe_allow_html=True)
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Lactate (mmol/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("lactate", min_value=0.0, max_value=20.0, step=0.1, key=f"t0_lactate_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Hb (g/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("hb", min_value=50, max_value=200, step=5, key=f"t0_hb_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">HCT (%)</span>', unsafe_allow_html=True)
        with c2: st.number_input("hct", min_value=20, max_value=60, step=1, key=f"t0_hct_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">WBC (x10⁹/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("wbc", min_value=0.5, max_value=50.0, step=0.5, key=f"t0_wbc_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Platelets (x10⁹/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("plt", min_value=50, max_value=800, step=10, key=f"t0_plt_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">CRP (mg/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("crp", min_value=0, max_value=500, step=5, key=f"t0_crp_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">PCT (ng/mL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("pct", min_value=0.0, max_value=20.0, step=0.1, key=f"t0_pct_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">BUN (mg/dL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("bun", min_value=5, max_value=200, step=5, key=f"t0_bun_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Creatinine (mg/dL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("cr", min_value=0.5, max_value=10.0, step=0.1, key=f"t0_creatinine_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Glucose (mg/dL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("glucose", min_value=50, max_value=1000, step=10, key=f"t0_glucose_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Potassium (mmol/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("k", min_value=2.0, max_value=8.0, step=0.1, key=f"t0_potassium_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Sodium (mmol/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("na", min_value=110, max_value=160, step=1, key=f"t0_sodium_{selected}", label_visibility="collapsed")
        
        st.markdown('<div class="compact-section-header">🫁 ABG</div>', unsafe_allow_html=True)
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">pH</span>', unsafe_allow_html=True)
        with c2: st.number_input("ph", min_value=6.8, max_value=7.6, step=0.01, key=f"t0_ph_{selected}", format="%.2f", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">pCO₂ (mmHg)</span>', unsafe_allow_html=True)
        with c2: st.number_input("pco2", min_value=15, max_value=100, step=5, key=f"t0_pco2_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">pO₂ (mmHg)</span>', unsafe_allow_html=True)
        with c2: st.number_input("po2", min_value=30, max_value=150, step=5, key=f"t0_po2_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">HCO₃⁻ (mEq/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("hco3", min_value=5, max_value=50, step=1, key=f"t0_hco3_{selected}", label_visibility="collapsed")
        
        st.markdown('<div class="compact-section-header">💔 Cardiac Markers</div>', unsafe_allow_html=True)
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Troponin (ng/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("trop", min_value=0, max_value=5000, step=10, key=f"t0_troponin_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">NT-proBNP (pg/mL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("bnp", min_value=0, max_value=10000, step=50, key=f"t0_ntprobnp_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">CK-MB (ng/mL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("ckmb", min_value=0.0, max_value=100.0, step=0.5, key=f"t0_ckmb_{selected}", label_visibility="collapsed")
        
        st.markdown('<div class="compact-section-header">🩸 Coagulation</div>', unsafe_allow_html=True)
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">D-dimer (ng/mL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("ddimer", min_value=100, max_value=5000, step=50, key=f"t0_ddimer_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">INR</span>', unsafe_allow_html=True)
        with c2: st.number_input("inr", min_value=0.8, max_value=5.0, step=0.1, key=f"t0_inr_{selected}", label_visibility="collapsed")
    
    # ===== T=6 COLUMN =====
    with col_t6:
        st.markdown('<div class="time-header">📋 T=6 Hours (Post-Intervention)</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="compact-section-header">🌡️ Vital Signs</div>', unsafe_allow_html=True)
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Temp (°C)</span>', unsafe_allow_html=True)
        with c2: st.number_input("temp6", min_value=35.0, max_value=42.0, step=0.1, key=f"t6_temp_{selected}", format="%.1f", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">HR (bpm)</span>', unsafe_allow_html=True)
        with c2: st.number_input("hr6", min_value=0, max_value=250, step=5, key=f"t6_hr_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">SBP (mmHg)</span>', unsafe_allow_html=True)
        with c2: st.number_input("sbp6", min_value=0, max_value=250, step=5, key=f"t6_sbp_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">DBP (mmHg)</span>', unsafe_allow_html=True)
        with c2: st.number_input("dbp6", min_value=0, max_value=150, step=5, key=f"t6_dbp_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">RR (/min)</span>', unsafe_allow_html=True)
        with c2: st.number_input("rr6", min_value=0, max_value=60, step=2, key=f"t6_rr_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">CRT (sec)</span>', unsafe_allow_html=True)
        with c2: st.number_input("crt6", min_value=0.5, max_value=10.0, step=0.5, key=f"t6_crt_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">SpO₂ (%)</span>', unsafe_allow_html=True)
        with c2: st.number_input("spo26", min_value=50, max_value=100, step=1, key=f"t6_spo2_{selected}", label_visibility="collapsed")
        
        st.markdown('<div class="compact-section-header">🧪 Laboratory Values</div>', unsafe_allow_html=True)
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Lactate (mmol/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("lactate6", min_value=0.0, max_value=20.0, step=0.1, key=f"t6_lactate_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Hb (g/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("hb6", min_value=50, max_value=200, step=5, key=f"t6_hb_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">HCT (%)</span>', unsafe_allow_html=True)
        with c2: st.number_input("hct6", min_value=20, max_value=60, step=1, key=f"t6_hct_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">WBC (x10⁹/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("wbc6", min_value=0.5, max_value=50.0, step=0.5, key=f"t6_wbc_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Platelets (x10⁹/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("plt6", min_value=50, max_value=800, step=10, key=f"t6_plt_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">CRP (mg/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("crp6", min_value=0, max_value=500, step=5, key=f"t6_crp_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">PCT (ng/mL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("pct6", min_value=0.0, max_value=20.0, step=0.1, key=f"t6_pct_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">BUN (mg/dL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("bun6", min_value=5, max_value=200, step=5, key=f"t6_bun_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Creatinine (mg/dL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("cr6", min_value=0.5, max_value=10.0, step=0.1, key=f"t6_creatinine_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Glucose (mg/dL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("glucose6", min_value=50, max_value=1000, step=10, key=f"t6_glucose_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Potassium (mmol/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("k6", min_value=2.0, max_value=8.0, step=0.1, key=f"t6_potassium_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Sodium (mmol/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("na6", min_value=110, max_value=160, step=1, key=f"t6_sodium_{selected}", label_visibility="collapsed")
        
        st.markdown('<div class="compact-section-header">🫁 ABG</div>', unsafe_allow_html=True)
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">pH</span>', unsafe_allow_html=True)
        with c2: st.number_input("ph6", min_value=6.8, max_value=7.6, step=0.01, key=f"t6_ph_{selected}", format="%.2f", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">pCO₂ (mmHg)</span>', unsafe_allow_html=True)
        with c2: st.number_input("pco26", min_value=15, max_value=100, step=5, key=f"t6_pco2_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">pO₂ (mmHg)</span>', unsafe_allow_html=True)
        with c2: st.number_input("po26", min_value=30, max_value=150, step=5, key=f"t6_po2_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">HCO₃⁻ (mEq/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("hco36", min_value=5, max_value=50, step=1, key=f"t6_hco3_{selected}", label_visibility="collapsed")
        
        st.markdown('<div class="compact-section-header">💔 Cardiac Markers</div>', unsafe_allow_html=True)
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">Troponin (ng/L)</span>', unsafe_allow_html=True)
        with c2: st.number_input("trop6", min_value=0, max_value=5000, step=10, key=f"t6_troponin_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">NT-proBNP (pg/mL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("bnp6", min_value=0, max_value=10000, step=50, key=f"t6_ntprobnp_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">CK-MB (ng/mL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("ckmb6", min_value=0.0, max_value=100.0, step=0.5, key=f"t6_ckmb_{selected}", label_visibility="collapsed")
        
        st.markdown('<div class="compact-section-header">🩸 Coagulation</div>', unsafe_allow_html=True)
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">D-dimer (ng/mL)</span>', unsafe_allow_html=True)
        with c2: st.number_input("ddimer6", min_value=100, max_value=5000, step=50, key=f"t6_ddimer_{selected}", label_visibility="collapsed")
        
        c1, c2 = st.columns([0.4, 0.6])
        with c1: st.markdown('<span style="font-size:0.72rem; font-weight:600;">INR</span>', unsafe_allow_html=True)
        with c2: st.number_input("inr6", min_value=0.8, max_value=5.0, step=0.1, key=f"t6_inr_{selected}", label_visibility="collapsed")
    
    # ===== FILLER COLUMN =====
    with filler:
        st.write("")
    
    # ===== COMPARISON HINT =====
    st.markdown("---")
    st.markdown("💡 **Compare T=0 vs T=6:** Worsening CRT, lactate, pH, troponin, or P/F ratio indicates deterioration")
    st.markdown("---")
    st.caption("⚕️ **CARE-X | Escalation Support Framework** | ICEM 2026 Hamburg")

if __name__ == "__main__":
    main() 