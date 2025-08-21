# Full IB DP HL Chemistry Mole Calculations App with step-by-step solutions
import streamlit as st
import pandas as pd
import os
import random
import re

st.set_page_config(page_title="Mole Calculations", layout="wide")

# -----------------------------
# Initialize session state
# -----------------------------
if 'current_index' not in st.session_state:
    st.session_state.current_index = 0
if 'correct_count' not in st.session_state:
    st.session_state.correct_count = 0
if 'total_attempts' not in st.session_state:
    st.session_state.total_attempts = 0
if 'last_answer' not in st.session_state:
    st.session_state.last_answer = ""
if 'show_solution' not in st.session_state:
    st.session_state.show_solution = False

# -----------------------------
# Progress CSV
# -----------------------------
progress_file = "student_progress.csv"
if os.path.exists(progress_file):
    df_progress = pd.read_csv(progress_file)
else:
    df_progress = pd.DataFrame(columns=["Question","Topic","Difficulty","Student Response","Correct Answer"])
    df_progress.to_csv(progress_file, index=False)

# -----------------------------
# Full question bank with step-by-step solutions
# -----------------------------
question_bank = [
    # Moles & Avogadro (Structure 1.4.1)
    {"topic":"Moles & Avogadro","difficulty":"Easy","question":"How many particles are in 2 mol of CO2?","answer":"1.204e24 particles",
     "solution":"Step 1: Recall Avogadro's number: 1 mol = 6.022e23 entities.\nStep 2: Multiply 2 mol * 6.022e23 = 1.204e24 particles."},
    {"topic":"Moles & Avogadro","difficulty":"Easy","question":"Convert 0.5 mol of H2O to number of molecules.","answer":"3.01e23 molecules",
     "solution":"0.5 mol * 6.022e23 = 3.011e23 molecules."},
    {"topic":"Moles & Avogadro","difficulty":"Medium","question":"How many atoms are in 3 mol of O2?","answer":"3.61e24 atoms",
     "solution":"3 mol * 6.022e23 molecules * 2 atoms per O2 molecule = 3.613e24 atoms."},
    {"topic":"Moles & Avogadro","difficulty":"Medium","question":"Number of entities in 1.25 mol of NaCl?","answer":"7.53e23 entities",
     "solution":"1.25 * 6.022e23 = 7.5275e23 entities."},
    {"topic":"Moles & Avogadro","difficulty":"Hard","question":"Convert 4.5 mol of electrons to number of electrons.","answer":"2.71e24 electrons",
     "solution":"4.5 * 6.022e23 = 2.71e24 electrons."},

    # Relative Mass (Structure 1.4.2)
    {"topic":"Relative Mass","difficulty":"Easy","question":"Calculate Mr of H2O.","answer":"18.0 g/mol",
     "solution":"H=1.008*2 + O=16.00 = 18.016 ≈ 18.0 g/mol."},
    {"topic":"Relative Mass","difficulty":"Easy","question":"Calculate Mr of CO2.","answer":"44.0 g/mol",
     "solution":"C=12.01 + O=16*2 = 44.01 ≈ 44.0 g/mol."},
    {"topic":"Relative Mass","difficulty":"Medium","question":"Calculate Mr of Na2SO4.","answer":"142.0 g/mol",
     "solution":"Na=22.99*2 + S=32.06 + O=16*4 = 142.04 ≈142.0 g/mol."},
    {"topic":"Relative Mass","difficulty":"Medium","question":"Calculate Mr of C6H12O6.","answer":"180.0 g/mol",
     "solution":"C=12*6 + H=1*12 + O=16*6 = 180 g/mol."},
    {"topic":"Relative Mass","difficulty":"Hard","question":"Mr of Al2(SO4)3?","answer":"342.0 g/mol",
     "solution":"Al=26.98*2 + S=32.06*3 + O=16*12 = 342.0 g/mol."},

    # Empirical & Molecular Formula (Structure 1.4.4 + combustion data)
    {"topic":"Empirical/Molecular Formula","difficulty":"Medium","question":"A compound contains 40% C, 6.7% H, 53.3% O. Determine empirical formula.","answer":"CH2O",
     "solution":"Step 1: Assume 100g sample. C=40g, H=6.7g, O=53.3g.\nStep 2: Moles: C=40/12=3.33, H=6.7/1=6.7, O=53.3/16=3.33\nStep 3: Divide by smallest (3.33): C=1, H=2, O=1 → CH2O."},
    {"topic":"Empirical/Molecular Formula","difficulty":"Medium","question":"Combustion data: 0.5g hydrocarbon gives 1.1g CO2 and 0.45g H2O. Find empirical formula.","answer":"CH2",
     "solution":"Step 1: Moles C=1.1/44=0.025, moles H=0.45/18*2=0.05\nStep 2: Ratio C:H=0.025:0.05=1:2 → CH2."},
    {"topic":"Empirical/Molecular Formula","difficulty":"Hard","question":"Empirical formula CH2, molar mass 56 g/mol. Determine molecular formula.","answer":"C4H8",
     "solution":"Empirical formula mass=14 g/mol. 56/14=4 → molecular formula = C4H8."},
    {"topic":"Empirical/Molecular Formula","difficulty":"Hard","question":"A sample contains 52.14% C, 13.13% H, rest O. Empirical formula?","answer":"C5H12O",
     "solution":"Step 1: 100g sample: C=52.14g, H=13.13g, O=34.73g\nStep 2: Moles: C=52.14/12=4.345, H=13.13/1=13.13, O=34.73/16=2.17\nStep 3: Divide by smallest 2.17: C=2, H=6, O=1 → C2H6O. Multiply factor to match molecular formula as needed."},

    # Concentration (1.4.5)
    {"topic":"Concentration","difficulty":"Easy","question":"Calculate molarity of 0.5 mol solute in 2 L solution.","answer":"0.25 mol/dm3",
     "solution":"Molarity = moles/volume = 0.5/2 = 0.25 mol/dm3."},
    {"topic":"Concentration","difficulty":"Medium","question":"Calculate moles in 250 cm3 of 0.2 mol/dm3 solution.","answer":"0.05 mol",
     "solution":"0.25 dm3 * 0.2 mol/dm3 = 0.05 mol."},
    {"topic":"Concentration","difficulty":"Medium","question":"Calculate volume of 0.1 mol solute in 0.5 mol/dm3 solution.","answer":"0.2 dm3",
     "solution":"V=n/C = 0.1/0.5 = 0.2 dm3."},

    # Ideal Gas (1.5.4)
    {"topic":"Ideal Gas","difficulty":"Medium","question":"Calculate molar mass from PV=nRT: 1.2g gas, V=0.5L, P=1 atm, T=273K.","answer":"26.8 g/mol",
     "solution":"Step 1: Convert P=1 atm to Pa = 101325 Pa, V=0.0005 m3\nStep 2: Use n=PV/RT = (101325*0.0005)/(8.314*273)=0.0223 mol\nStep 3: Molar mass = m/n = 1.2/0.0223 ≈ 53.8 g/mol"},

    # Titration calculations
    {"topic":"Titration","difficulty":"Easy","question":"0.1 mol/dm3 NaOH titrated with 25cm3 HCl. Molarity HCl?","answer":"0.1 mol/dm3",
     "solution":"Moles NaOH = 0.1*0.025 = 0.0025 mol → HCl reacts 1:1 → 0.0025/0.025 = 0.1 mol/dm3."},
]

# -----------------------------
# Sidebar filters
# -----------------------------
all_topics = sorted(set(q["topic"] for q in question_bank))
selected_topic = st.sidebar.selectbox("Select topic", ["All"] + all_topics)
selected_difficulty = st.sidebar.selectbox("Select difficulty", ["All","Easy","Medium","Hard"])

# -----------------------------
# Filter questions
# -----------------------------
st.session_state.filtered_questions = [
    q for q in question_bank
    if (selected_topic=="All" or q["topic"]==selected_topic)
    and (selected_difficulty=="All" or q["difficulty"]==selected_difficulty)
]
random.shuffle(st.session_state.filtered_questions)

# -----------------------------
# Utility: Check answer
# -----------------------------
def check_answer(student_input, correct_answer):
    student_input = student_input.strip()
    correct_answer = correct_answer.strip()
    num_unit_pattern = r"([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)\s*(.*)"
    correct_match = re.match(num_unit_pattern, correct_answer)
    student_match = re.match(num_unit_pattern, student_input)
    if correct_match and student_match:
        try:
            correct_value = float(correct_match.group(1))
            student_value = float(student_match.group(1))
        except:
            return False, None
        correct_unit = correct_match.group(2).strip().lower()
        student_unit = student_match.group(2).strip().lower()
        if abs(student_value - correct_value)/correct_value <= 0.005:
            if correct_unit == student_unit:
                return True, None
            else:
                return None, correct_unit
        else:
            return False, correct_unit
    else:
        if student_input.lower() == correct_answer.lower():
            return True, None
        else:
            return False, None

# -----------------------------
# Display question
# -----------------------------
if len(st.session_state.filtered_questions) == 0:
    st.warning("No questions available for this selection!")
else:
    idx = st.session_state.current_index % len(st.session_state.filtered_questions)
    q = st.session_state.filtered_questions[idx]
    st.markdown(f"### Topic: {q['topic']}")
    st.markdown(f"**Question:** {q['question']}")
    st.session_state.last_answer = st.text_input("Type your answer here:", value=st.session_state.last_answer, key=f"input_{idx}")

    if st.button("Submit Answer"):
        st.session_state.total_attempts += 1
        result, expected_unit = check_answer(st.session_state.last_answer, q["answer"])
        st.session_state.show_solution = True
        if result is True:
            st.session_state.correct_count += 1
            st.success("Correct!")
            student_response = "Correct"
        elif result is None:
            st.warning(f"Almost correct! Correct units: '{expected_unit}'")
            student_response = "Almost correct"
        else:
            st.error(f"Incorrect! Correct answer: {q['answer']}")
            student_response = "Incorrect"
        new_entry = pd.DataFrame([{
            "Question": q["question"],
            "Topic": q["topic"],
            "Difficulty": q["difficulty"],
            "Student Response": student_response,
            "Correct Answer": q["answer"]
        }])
        df_progress = pd.concat([df_progress, new_entry], ignore_index=True)
        df_progress.to_csv(progress_file, index=False)

    if st.session_state.show_solution:
        st.markdown("**Step-by-step solution:**")
        st.info(q.get("solution","Solution not provided."))

    if st.button("Next Question"):
        st.session_state.current_index += 1
        st.session_state.last_answer = ""
        st.session_state.show_solution = False
        st.experimental_rerun()

# -----------------------------
# Progress sidebar
# -----------------------------
st.sidebar.markdown(f"**Correct:** {st.session_state.correct_count}")
st.sidebar.markdown(f"**Total Attempts:** {st.session_state.total_attempts}")
if st.sidebar.button("Reset Progress"):
    if os.path.exists(progress_file):
        os.remove(progress_file)
    st.session_state.correct_count = 0
    st.session_state.total_attempts = 0
    st.session_state.current_index = 0
    st.session_state.last_answer = ""
    st.session_state.show_solution = False
    st.success("Progress has been reset.")
