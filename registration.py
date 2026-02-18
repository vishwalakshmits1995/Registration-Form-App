import streamlit as st
st.markdown('''<h1 style='text-align:center;'>USER REGISTRATION</h1>''',unsafe_allow_html=True)
with st.form("form2"):
    col1,col2=st.columns(2)
    f_name=col1.text_input("First name")
    l_name=col2.text_input("Last name")
    Email=st.text_input("Enter Email adress")
    password=st.text_input("Enter password")
    s_state=st.form_submit_button("Submit")
    if s_state:
        if f_name=="" or l_name=="" or Email=="" or password=="":
            st.warning("Recheck on the fields")
        else:
            st.success("Form submitted successfully")

 