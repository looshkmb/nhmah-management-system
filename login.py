import streamlit as st
from data import authenticate_user

def login():
    st.title("🔐 تسجيل الدخول")

    username = st.text_input("اسم المستخدم")
    password = st.text_input("كلمة المرور", type="password")
    if st.button("تسجيل الدخول"):
        role = authenticate_user(username, password)
        if role:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.session_state.role = role
            st.success(f"مرحبًا {username}! تم تسجيل الدخول كـ {role}")
            
        else:
            st.error("❌ اسم المستخدم أو كلمة المرور غير صحيحة")
