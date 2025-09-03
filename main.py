import streamlit as st
from login import login
from database import init_db

init_db()
#الشريط الجانبي
#with st.sidebar.expander("📂 قائمة الصفحات"):
#    st.page_link("pages/setup.py", label="🛠️ تهيئة النظام")
#    st.page_link("pages/neworder.py", label="📝 تسجيل طلب")
#    st.page_link("pages/trcksout.py", label="🚚 إخراج شاحنة")
#    st.page_link("pages/traderbalance.py", label="📊 أرصدة التجار")
#    st.page_link("pages/traderoperation.py", label="📜 سجل العمليات")
#    st.page_link("pages/usersmangment.py", label="👥 إدارة المستخدمين")



# التحقق من تسجيل الدخول
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    login()
    st.stop()

username = st.session_state.username
role = st.session_state.role



# ✅ ترحيب واضح
st.markdown(f"""
## 👋 أهلاً بك يا **{username}**
🔐 صلاحيتك الحالية: **{role}**
""")

st.markdown("---")

# ✅ روابط لجميع الصفحات دون فلترة حسب الصلاحية
st.markdown("### 📂 الصفحات المتاحة")

st.page_link("pages/setup.py", label="🛠️ تهيئة النظام")
st.page_link("pages/neworder.py", label="📝 تسجيل طلب")
st.page_link("pages/trcksout.py", label="🚚 إخراج شاحنة")
st.page_link("pages/traderbalance.py", label="📊 أرصدة التجار")
st.page_link("pages/traderoperation.py", label="📜 سجل العمليات")
st.page_link("pages/usersmangment.py", label="👥 إدارة المستخدمين")



st.markdown("---")

# ✅ زر تسجيل الخروج
if st.button("🔓 تسجيل الخروج"):
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.role = None
    
