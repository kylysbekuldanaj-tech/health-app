
import streamlit as st
from db import init_db, get_conn
from auth import login, register
from utils import bmi_calculate, calories_need, water_need
import pandas as pd
from datetime import datetime

init_db()

st.set_page_config(page_title="Health Tracker", layout="centered")

if "user" not in st.session_state:
    st.session_state.user = None

menu = st.sidebar.selectbox("Menu", ["Login", "Register", "Dashboard"])

if menu == "Register":
    st.title("Register")
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")

    if st.button("Create"):
        if register(u, p):
            st.success("Account created")
        else:
            st.error("User already exists")

elif menu == "Login":
    st.title("Login")
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")

    if st.button("Login"):
        if login(u, p):
            st.session_state.user = u
            st.success("Logged in")
        else:
            st.error("Wrong credentials")

elif menu == "Dashboard":
    if not st.session_state.user:
        st.warning("Please login first")
    else:
        st.title(f"Welcome {st.session_state.user}")

        weight = st.number_input("Weight (kg)")
        height = st.number_input("Height (m)")
        gender = st.selectbox("Gender", ["male", "female"])

        if st.button("Calculate"):
            bmi, status = bmi_calculate(weight, height)
            cal = calories_need(weight, gender)
            water = water_need(weight)

            st.write("BMI:", round(bmi, 2))
            st.write("Status:", status)
            st.write("Calories:", round(cal))
            st.write("Water (L):", round(water, 2))

            conn = get_conn()
            c = conn.cursor()
            c.execute("INSERT INTO weight (username, weight, date) VALUES (?, ?, ?)",
                      (st.session_state.user, weight, str(datetime.now().date())))
            conn.commit()
            conn.close()

        st.subheader("Weight history")

        conn = get_conn()
        df = pd.read_sql("SELECT date, weight FROM weight WHERE username=?",
                         conn, params=(st.session_state.user,))

        if not df.empty:
            st.line_chart(df.set_index("date"))
