import streamlit as st
def require_role(allowed_roles):
    role = st.session_state.get("role")
    if role not in allowed_roles:
        st.error("❌ لا تملك صلاحية الوصول إلى هذه الصفحة.")
        st.stop()
