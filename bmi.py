import streamlit as st 

st.set_page_config(page_title='BMI Calculator',page_icon='⚖️',layout='centered')
st.title('🧮 BMI Calculator')
st.write('Let\'s Calculate Your **BODY MASS INDEX (BMI)** and Understand What It Means')

st.header('✍🏻 Enter Your Details')

height = st.number_input('Enter Your Height(in cm)',min_value=90,max_value=200,value=160)
weight = st.number_input('Enter Your Weight(in kg)',min_value=10,max_value=200,value=65)

st.write(f'📶 Your Height : {height}cm')
st.write(f'🏋🏻‍♂️ Your Weight : {weight}kg')

if st.button('Calculate BMI'):
    h_m = height / 100          # converting cm to meters
    bmi = weight / (h_m ** 2)   # calculating bmi
    st.success(f'Your BMI **{bmi:.2f}**') 

    # Print BMI
    if bmi < 18.5: 
        category = 'Underweight 🥹 Hidup lebih indah jika anda sulamkan dengan makanan'
        color = '#EEF06E'

    elif 18.5 <= bmi < 25:
        category = 'Normal 🫡 Jangan bangga sangat hidup ni macam roda! Kejap je boleh jadi Overweight'
        color = '#2FF796'
        st.balloons()
    
    elif 25 <= bmi < 30:
        category = 'Overweight 😟 Dah masuk 2026 kan bila nak kurus'
        color = '#F77C2F'

    else: 
        category = 'Obese 🥵 Gemuk Gemuk Gemukk! Bila nak kurus'
        color = '#ED0000'

    st.markdown(
        f"""
    <div style='background-color:{color};padding:15px;border-radius:10px;text-align:center'>
    <h3>Your BMI Category : {category}</h3>
    </div>
        """,
        unsafe_allow_html=True
    )




