import streamlit as st
import random
import database as db
import utils

db.init_database()

st.title("⛑️ Smart Helmet SMS Alert System")

menu = ["Register","Login","Add Contact","Trigger Accident"]
choice = st.sidebar.selectbox("Menu",menu)

# ---------------- REGISTER ----------------
if choice=="Register":
    u = st.text_input("Username")
    p = st.text_input("Password")
    n = st.text_input("Name")
    ph = st.text_input("Phone")

    if st.button("Register"):
        db.register_user(u,p,n,ph)
        st.success("Registered!")

# ---------------- LOGIN ----------------
if choice=="Login":
    u = st.text_input("Username")
    p = st.text_input("Password")

    if st.button("Login"):
        user = db.login_user(u,p)
        if user:
            st.session_state["user"]=user
            st.success("Logged in!")
        else:
            st.error("Wrong credentials")

# ---------------- ADD CONTACT ----------------
if choice=="Add Contact":
    if "user" not in st.session_state:
        st.warning("Login first")
    else:
        name = st.text_input("Contact Name")
        phone = st.text_input("Phone (NO +91)")

        if st.button("Add"):
            db.add_contact(st.session_state["user"]["id"],name,phone)
            st.success("Added!")

# ---------------- ACCIDENT ----------------
if choice=="Trigger Accident":
    if "user" not in st.session_state:
        st.warning("Login first")
    else:
        if st.button("Simulate Accident"):
            lat = round(17.38+random.random(),6)
            lon = round(78.48+random.random(),6)

            contacts = db.get_contacts(st.session_state["user"]["id"])

            if not contacts:
                st.error("No contacts!")
            else:
                results = utils.send_sms(
                    st.session_state["user"]["id"],
                    st.session_state["user"]["full_name"],
                    contacts,
                    lat,
                    lon
                )

                for r in results:
                    st.write(r)