import streamlit as st
import pandas as pd

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Disease Prediction System",
    page_icon="🩺",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

.main{
    background-color:#f5f7fa;
}

.title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:white;
    padding:20px;
    border-radius:15px;
    background:linear-gradient(to right,#0f4c81,#00b4d8);
}

.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 4px 12px rgba(0,0,0,0.15);
    margin-bottom:20px;
}

.stButton>button{
    width:100%;
    background:#0f4c81;
    color:white;
    font-size:18px;
    border-radius:10px;
    height:50px;
}

.stButton>button:hover{
    background:#0077b6;
    color:white;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Load Data
# -----------------------------
dataset = pd.read_csv("dataset.csv")
description = pd.read_csv("symptom_Description.csv")
precaution = pd.read_csv("symptom_precaution.csv")

# -----------------------------
# Header
# -----------------------------
st.markdown('<div class="title">🩺 Disease Prediction System</div>', unsafe_allow_html=True)

st.write("")

# -----------------------------
# Layout
# -----------------------------
left, right = st.columns([1,1])

# -----------------------------
# Left Column
# -----------------------------
with left:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("👤 Patient Information")

    name = st.text_input("Name")

    age = st.number_input("Age",1,120,25)

    height = st.number_input("Height (cm)",50,250,170)

    weight = st.number_input("Weight (kg)",10,250,70)

    sex = st.selectbox(
        "Gender",
        ["Male","Female","Other"]
    )

    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# Right Column
# -----------------------------
with right:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("🦠 Disease Information")

    disease_list = sorted(dataset["Disease"].unique())

    selected_disease = st.selectbox(
        "Select Disease",
        disease_list
    )

    show = st.button("🔍 Show Details")

    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# Result Section
# -----------------------------
if show:

    st.divider()

    c1, c2 = st.columns(2)

    with c1:

        st.success("Patient Details")

        st.write(f"**👤 Name:** {name}")
        st.write(f"**🎂 Age:** {age}")
        st.write(f"**📏 Height:** {height} cm")
        st.write(f"**⚖ Weight:** {weight} kg")
        st.write(f"**🚻 Gender:** {sex}")

    with c2:

        st.info("Selected Disease")

        st.write(f"### 🦠 {selected_disease}")

    # Description
    desc = description[
        description["Disease"] == selected_disease
    ]

    if not desc.empty:

        st.markdown("## 📖 Disease Description")

        st.success(desc.iloc[0]["Description"])

    # Precautions
    prec = precaution[
        precaution["Disease"] == selected_disease
    ]

    if not prec.empty:

        st.markdown("## 🛡 Precautions")

        cols = st.columns(2)

        precautions = []

        for col in prec.columns[1:]:
            if pd.notna(prec.iloc[0][col]):
                precautions.append(prec.iloc[0][col])

        for i, item in enumerate(precautions):
            cols[i % 2].success("✔ " + item)