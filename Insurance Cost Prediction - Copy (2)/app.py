import streamlit as st

st.set_page_config(page_title="Insurance Cost Prediction", page_icon="🩺", layout="centered")

st.markdown(
    """
    <div style='background:linear-gradient(90deg,#1f4ed8,#3b82f6);padding:20px;border-radius:12px;color:white;'>
    <h1 style='margin:0;'>Insurance Cost Prediction</h1>
    <p style='margin:5px 0 0 0;'>Estimate your yearly insurance premium in seconds.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")
st.write("Fill in the details below to get an estimate.")

with st.container():
    age = st.slider("Age", 18, 80, 30)
    sex = st.selectbox("Sex", ["male", "female"])
    bmi = st.slider("BMI", 15.0, 53.0, 30.0)
    children = st.slider("Number of children", 0, 5, 0)
    smoker = st.selectbox("Smoker", ["no", "yes"])
    region = st.selectbox("Region", ["southwest", "southeast", "northwest", "northeast"])


def predict_cost(age, sex, bmi, children, smoker, region):
    base_cost = 1200
    age_cost = age * 20
    bmi_cost = max(0, bmi - 30) * 100
    children_cost = children * 300
    smoker_cost = 10000 if smoker == "yes" else 0
    region_cost = {
        "southwest": 0,
        "southeast": 3000,
        "northwest": 1500,
        "northeast": 2000,
    }[region]
    sex_cost = 500 if sex == "male" else 0
    return base_cost + age_cost + bmi_cost + children_cost + smoker_cost + region_cost + sex_cost

st.write("")
if st.button("Predict Cost", use_container_width=True):
    estimated_cost = predict_cost(age, sex, bmi, children, smoker, region)
    st.success(f"Estimated yearly insurance cost: ${estimated_cost:,.2f}")
    st.caption("This is a simple demo prediction page for your project.")
