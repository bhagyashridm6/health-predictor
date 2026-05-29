import streamlit as st
import pandas as pd
from datetime import date

from database import Patient, session
from model import predict_health

st.set_page_config(page_title="Health Prediction App")

st.title("AI/ML Health Prediction Application")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Patient", "View Patients", "Update Patient", "Delete Patient"]
)

# ---------------- ADD PATIENT ---------------- #

if menu == "Add Patient":

    st.header("Add Patient")

    name = st.text_input("Full Name")

    dob = st.date_input("Date of Birth")

    email = st.text_input("Email Address")

    glucose = st.number_input("Glucose", min_value=0.0)

    haemoglobin = st.number_input("Haemoglobin", min_value=0.0)

    cholesterol = st.number_input("Cholesterol", min_value=0.0)

    if st.button("Save Patient"):

        # Validation

        if name == "":
            st.error("Name is required")

        elif "@" not in email:
            st.error("Invalid Email")

        elif dob > date.today():
            st.error("DOB cannot be future date")

        else:

            remarks = predict_health(
                glucose,
                haemoglobin,
                cholesterol
            )

            patient = Patient(
                name=name,
                dob=str(dob),
                email=email,
                glucose=glucose,
                haemoglobin=haemoglobin,
                cholesterol=cholesterol,
                remarks=remarks
            )

            session.add(patient)
            session.commit()

            st.success("Patient Added Successfully")

            st.info(f"AI Prediction: {remarks}")

# ---------------- VIEW PATIENTS ---------------- #

elif menu == "View Patients":

    st.header("Patient Records")

    patients = session.query(Patient).all()

    patient_data = []

    for p in patients:

        patient_data.append({
            "ID": p.id,
            "Name": p.name,
            "DOB": p.dob,
            "Email": p.email,
            "Glucose": p.glucose,
            "Haemoglobin": p.haemoglobin,
            "Cholesterol": p.cholesterol,
            "Remarks": p.remarks
        })

    df = pd.DataFrame(patient_data)

    st.dataframe(df)

# ---------------- UPDATE PATIENT ---------------- #

elif menu == "Update Patient":

    st.header("Update Patient")

    patient_id = st.number_input(
        "Enter Patient ID",
        min_value=1,
        step=1
    )

    patient = session.query(Patient).filter_by(id=patient_id).first()

    if patient:

        name = st.text_input("Full Name", patient.name)

        email = st.text_input("Email", patient.email)

        glucose = st.number_input(
            "Glucose",
            value=float(patient.glucose)
        )

        haemoglobin = st.number_input(
            "Haemoglobin",
            value=float(patient.haemoglobin)
        )

        cholesterol = st.number_input(
            "Cholesterol",
            value=float(patient.cholesterol)
        )

        if st.button("Update"):

            remarks = predict_health(
                glucose,
                haemoglobin,
                cholesterol
            )

            patient.name = name
            patient.email = email
            patient.glucose = glucose
            patient.haemoglobin = haemoglobin
            patient.cholesterol = cholesterol
            patient.remarks = remarks

            session.commit()

            st.success("Patient Updated Successfully")

    else:
        st.warning("Patient ID not found")

# ---------------- DELETE PATIENT ---------------- #

elif menu == "Delete Patient":

    st.header("Delete Patient")

    patient_id = st.number_input(
        "Enter Patient ID to Delete",
        min_value=1,
        step=1
    )

    if st.button("Delete"):

        patient = session.query(Patient).filter_by(id=patient_id).first()

        if patient:

            session.delete(patient)

            session.commit()

            st.success("Patient Deleted Successfully")

        else:
            st.error("Patient not found")