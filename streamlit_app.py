import streamlit as st
import random

# -----------------------------------
# App Config
# -----------------------------------
st.set_page_config(page_title="Fatigue Case Simulator", layout="centered")

st.title("😴 Fatigue – Case Simulator")
st.caption("Presentation-based DDx | MBBS / OSCE level")

# -----------------------------------
# Case Generator
# -----------------------------------
def generate_case():
    cases = [

        {
            "diagnosis": "Major Depressive Disorder",
            "age": 38,
            "sex": "Female",
            "presenting_complaint": "Persistent fatigue and lack of energy",
            "duration": "6 weeks",
            "associated": "Low mood, anhedonia, poor sleep, guilt",
            "risk_factors": ["Past depressive episode"],
            "mse": "Depressed affect, psychomotor retardation",
            "investigations": "CBC, TSH, B12 – normal",
            "suicide_risk": {
                "ideation": "Passive death wishes",
                "plan": "Absent",
                "risk_level": "Moderate"
            },
            "explanation": "Fatigue is a core biological symptom of major depressive disorder.",
            "management": "Suicide risk assessment, SSRI, CBT, sleep hygiene"
        },

        {
            "diagnosis": "Hypothyroidism",
            "age": 46,
            "sex": "Female",
            "presenting_complaint": "Progressive tiredness and lethargy",
            "duration": "Several months",
            "associated": "Weight gain, cold intolerance, constipation",
            "risk_factors": ["Autoimmune disease"],
            "mse": "Slow speech, dull affect",
            "investigations": "↑ TSH, ↓ Free T4",
            "suicide_risk": {
                "ideation": "Absent",
                "plan": "Absent",
                "risk_level": "Low"
            },
            "explanation": "Reduced thyroid hormone causes metabolic slowing and fatigue.",
            "management": "Start levothyroxine and monitor thyroid function"
        },

        {
            "diagnosis": "Anemia",
            "age": 29,
            "sex": "Female",
            "presenting_complaint": "Easy fatigability on minimal exertion",
            "duration": "3 months",
            "associated": "Palpitations, breathlessness, dizziness",
            "risk_factors": ["Menorrhagia"],
            "mse": "Pale, anxious",
            "investigations": "Low Hb, microcytic hypochromic anemia",
            "suicide_risk": {
                "ideation": "Absent",
                "plan": "Absent",
                "risk_level": "Low"
            },
            "explanation": "Reduced oxygen-carrying capacity leads to fatigue.",
            "management": "Treat cause, iron supplementation"
        },

        {
            "diagnosis": "Chronic Fatigue Syndrome",
            "age": 34,
            "sex": "Male",
            "presenting_complaint": "Severe fatigue not relieved by rest",
            "duration": "8 months",
            "associated": "Poor concentration, myalgia, unrefreshing sleep",
            "risk_factors": ["Recent viral illness"],
            "mse": "Normal mood, frustrated",
            "investigations": "Normal routine investigations",
            "suicide_risk": {
                "ideation": "Absent",
                "plan": "Absent",
                "risk_level": "Low"
            },
            "explanation": "Functional disorder characterized by persistent unexplained fatigue.",
            "management": "Graded exercise therapy, CBT, reassurance"
        },

        {
            "diagnosis": "Sleep Apnea",
            "age": 52,
            "sex": "Male",
            "presenting_complaint": "Daytime fatigue and sleepiness",
            "duration": "1 year",
            "associated": "Loud snoring, morning headaches",
            "risk_factors": ["Obesity"],
            "mse": "Normal",
            "investigations": "Sleep study abnormal",
            "suicide_risk": {
                "ideation": "Absent",
                "plan": "Absent",
                "risk_level": "Low"
            },
            "explanation": "Sleep fragmentation leads to chronic fatigue.",
            "management": "CPAP therapy, weight reduction"
        },

        {
            "diagnosis": "Depression due to Chronic Medical Illness",
            "age": 58,
            "sex": "Male",
            "presenting_complaint": "Constant fatigue and low motivation",
            "duration": "5 months",
            "associated": "Poor sleep, hopelessness",
            "risk_factors": ["Chronic kidney disease"],
            "mse": "Restricted affect",
            "investigations": "Raised creatinine",
            "suicide_risk": {
                "ideation": "Absent",
                "plan": "Absent",
                "risk_level": "Low"
            },
            "explanation": "Fatigue secondary to both illness burden and depressive syndrome.",
            "management": "Treat medical illness, psychotherapy, antidepressants if needed"
        },

        {
            "diagnosis": "Substance-Induced Depressive Disorder",
            "age": 41,
            "sex": "Male",
            "presenting_complaint": "Extreme tiredness after stopping alcohol",
            "duration": "2 weeks",
            "associated": "Poor sleep, irritability",
            "risk_factors": ["Alcohol dependence"],
            "mse": "Anxious, restless",
            "investigations": "Elevated liver enzymes",
            "suicide_risk": {
                "ideation": "Passive thoughts",
                "plan": "Absent",
                "risk_level": "Moderate"
            },
            "explanation": "Fatigue related to substance withdrawal and mood changes.",
            "management": "Manage withdrawal, maintain abstinence, reassess mood"
        },

        {
            "diagnosis": "Generalized Anxiety Disorder",
            "age": 26,
            "sex": "Female",
            "presenting_complaint": "Persistent fatigue despite adequate sleep",
            "duration": "4 months",
            "associated": "Excessive worry, muscle tension",
            "risk_factors": ["Stressful job"],
            "mse": "Anxious affect",
            "investigations": "Normal",
            "suicide_risk": {
                "ideation": "Absent",
                "plan": "Absent",
                "risk_level": "Low"
            },
            "explanation": "Chronic anxiety leads to physical and mental exhaustion.",
            "management": "CBT, SSRIs, relaxation techniques"
        }
    ]

    return random.choice(cases)

# -----------------------------------
# Session State
# -----------------------------------
if "case" not in st.session_state:
    st.session_state.case = generate_case()
    st.session_state.reveal = {
        "history": False,
        "mse": False,
        "investigations": False,
        "suicide": False,
        "explanation": False,
        "management": False
    }

case = st.session_state.case

# -----------------------------------
# UI
# -----------------------------------
st.header("📜 History")
if st.button("Reveal History", key="fat_hist"):
    st.session_state.reveal["history"] = True

if st.session_state.reveal["history"]:
    st.write(f"**Age / Sex:** {case['age']} / {case['sex']}")
    st.write(f"**Presenting Complaint:** {case['presenting_complaint']}")
    st.write(f"**Duration:** {case['duration']}")
    st.write(f"**Associated Symptoms:** {case['associated']}")
    st.write(f"**Risk Factors:** {', '.join(case['risk_factors'])}")

st.header("🩺 Mental Status Examination")
if st.button("Reveal MSE", key="fat_mse"):
    st.session_state.reveal["mse"] = True
if st.session_state.reveal["mse"]:
    st.write(case["mse"])

st.header("🧪 Investigations")
if st.button("Reveal Investigations", key="fat_inv"):
    st.session_state.reveal["investigations"] = True
if st.session_state.reveal["investigations"]:
    st.write(case["investigations"])

st.header("⚠️ Suicide Risk")
if st.button("Assess Suicide Risk", key="fat_sui"):
    st.session_state.reveal["suicide"] = True
if st.session_state.reveal["suicide"]:
    sr = case["suicide_risk"]
    st.write(f"Ideation: {sr['ideation']}")
    st.write(f"Plan: {sr['plan']}")
    st.write(f"Risk Level: {sr['risk_level']}")

st.header("🧠 Most Likely Diagnosis")
options = [
    "Major Depressive Disorder",
    "Hypothyroidism",
    "Anemia",
    "Chronic Fatigue Syndrome",
    "Sleep Apnea",
    "Depression due to Chronic Medical Illness",
    "Substance-Induced Depressive Disorder",
    "Generalized Anxiety Disorder"
]

user_dx = st.selectbox("Select diagnosis", options)

if st.button("Submit Diagnosis", key="fat_dx"):
    if user_dx == case["diagnosis"]:
        st.success("✅ Correct diagnosis")
    else:
        st.error(f"❌ Correct answer: {case['diagnosis']}")

st.header("📖 Explanation")
if st.button("Reveal Explanation", key="fat_exp"):
    st.session_state.reveal["explanation"] = True
if st.session_state.reveal["explanation"]:
    st.info(case["explanation"])

st.header("💊 Management")
if st.button("Reveal Management", key="fat_mgmt"):
    st.session_state.reveal["management"] = True
if st.session_state.reveal["management"]:
    st.success(case["management"])

st.divider()
if st.button("🔄 New Case", key="fat_new"):
    st.session_state.clear()
    st.rerun()
