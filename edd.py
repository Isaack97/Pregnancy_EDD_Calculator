# -----------------------------------------------
# EDD Calculator Streamlit App
# -----------------------------------------------

import streamlit as st
from datetime import datetime, timedelta

#Page Configuration
st.set_page_config(page_title = "Pregnancy EDD Calculator",
                   page_icon = "logo.png")

# -----------------------------------------------
# App Title
# -----------------------------------------------

st.title('Pregnancy EDD Calculator')
st.write("This application calculates the Expected Date of Delivery (EDD) "
         "using Naegele's Rule.")

# -----------------------------------------------
# User Input
# -----------------------------------------------

lmp = st.date_input('Select First Day of Last Menstrual Period (LMP)')

# -----------------------------------------------
# Calculate Button
# -----------------------------------------------

if st.button('Calculate EDD'):
    # Expected Delivery Date
    edd = lmp + timedelta(days = 280)

    # Today's Date
    today = datetime.today().date()

    # Gestational Age
    pregnancy_days = (today - lmp).days
    weeks = pregnancy_days // 7
    days = pregnancy_days % 7

    # Remaining Days
    remaining_days = (edd - today).days

    # Trimester
    if weeks < 13:
        trimester = 'First Trimester'
    elif weeks < 27:
        trimester = 'Second Trimester'
    else:
        trimester = 'Third Trimester'
    # ----------------------------------------------
    # Results
    # ----------------------------------------------

    st.success(f'Expected Delivery Date (EDD): {edd}')
    st.info(f'Gestational Age: {weeks} weeks and {days} days')
    st.warning(f'Trimester: {trimester}')
    st.write(f'Days Remaining Until Delivery: {remaining_days}')

    

