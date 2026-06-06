import streamlit as st
import pickle

# Load the trained model
with open(r'C:\Users\sahoo\OneDrive\Desktop\Titanic\Titanic prediction.pkl', 'rb') as file:    model = pickle.load(file)

# Title
st.title("🚢 Titanic Survival Prediction App")
st.write("Fill in the passenger details to predict survival.")

# Sidebar for user input
pclass = st.selectbox("Passenger Class", [1, 2, 3], index=2)
sex = st.selectbox("Sex", ["male", "female"])
embarked = st.selectbox("Port of Embarkation", ["S", "C", "Q"])
age = st.slider("Age", 0, 80, 25)
fare = st.slider("Fare", 0.0, 512.3, 32.2)
fam_type = st.selectbox("Family Type", ["Solo", "Small", "Medium", "Big"])
title = st.selectbox("Title", ['Mr', 'Mrs', 'Miss', 'Master', 'Officers', 'VIP'])

# Encoding maps (must match training)
sex_map = {'male': 1, 'female': 0}
embarked_map = {'S': 2, 'C': 0, 'Q': 1}
fam_type_map = {'Solo': 2, 'Small': 3, 'Medium': 1, 'Big': 0}
title_map = {'Mr': 4, 'Mrs': 3, 'Miss': 2, 'Master': 1, 'Officers': 0, 'VIP': 5}

# Transform age and fare to match training buckets
def transform_age(age):
    if age <= 17: return 0
    elif age <= 32: return 1
    elif age <= 48: return 2
    elif age <= 64: return 3
    else: return 4

def transform_fare(fare):
    if fare <= 7: return 0
    elif fare <= 14: return 1
    elif fare <= 42: return 2
    else: return 3

# Prediction button
if st.button("Predict"):
    input_data = [[
        pclass,
        sex_map[sex],
        embarked_map[embarked],
        transform_age(age),
        transform_fare(fare),
        fam_type_map[fam_type],
        title_map[title]
    ]]

    prediction = model.predict(input_data)[0]
    result = "🟢 Survived" if prediction == 1 else "🔴 Did Not Survive"
    st.subheader("Prediction Result")
    st.success(result)
