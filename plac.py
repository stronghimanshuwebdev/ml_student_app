import streamlit as st
import pandas as pd
import numpy as np
import pickle
from sklearn.preprocessing import StandardScaler,LabelEncoder


def load_model():
    with open("student_lr_final_model.pkl","rb") as file:
        model,scaler,le = pickle.load(file)
    return model,scaler,le


def preprocessing_input_data(data,scaler,le):
    data["Extracurricular Activities"] = le.transform([data["Extracurricular Activities"]])[0]
    df = pd.DataFrame([data])
    df_transformed = scaler.transform(df)
    return df_transformed


def predict_data(data):
    model,scaler,le = load_model()
    processed_data = preprocessing_input_data(data,scaler,le)
    prediction=model.predict(processed_data)
    return prediction

def main():
    st.title("Student Perfirmance Prediction")
    st.write("Enter your data to get a prediction for your performance")
    hour_studied = st.number_input("Hours studied",min_value=1,max_value = 10,value=3)
    previous_score = st.number_input("Previous Score",min_value=1,max_value = 100,value=10)
    extra_curricular_activities = st.selectbox("Extra Curricular Activities",["Yes","No"])
    sleeping_hours = st.number_input("Sleeping Hours",min_value=4,max_value = 10,value=7)
    Number_of_question_paper_solved = st.number_input("Number of Question Paper Solved",min_value=1,max_value = 10,value=3)
    if st.button("Predict Your Score"):
        user_data={
            "Hours Studied":hour_studied,
            "Previous Scores":previous_score,
            "Extracurricular Activities":extra_curricular_activities,
            "Sleep Hours":sleeping_hours,
            "Sample Question Papers Practiced":Number_of_question_paper_solved

        }
        prediction = predict_data(user_data)
        st.success(f"Your Prediction Score is {prediction}")



if __name__=="__main__":
    main()