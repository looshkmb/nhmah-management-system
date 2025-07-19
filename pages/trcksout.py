import streamlit as st
from data import get_trader_points, update_trader_points, get_all_traders
from auth import require_role
require_role(["مدير", "موظف", "زائر"])


st.title("🚚 إخراج شاحنة")

# جلب أسماء التجار
traders = get_all_traders()
trader_names = [t[0] for t in traders]

trader = st.selectbox("اختر اسم التاجر", trader_names)

if st.button("تنفيذ الإخراج"):
    current_points = get_trader_points(trader)
    if current_points >= 1:
        update_trader_points(trader, -1)
        st.success(f"تم خصم نقطة من {trader}. الرصيد الحالي: {current_points - 1}")
    else:
        st.error(f"{trader} لا يملك نقاط كافية.")
