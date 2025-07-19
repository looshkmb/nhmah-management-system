import streamlit as st
from utils import calculate_points
from data import update_trader_points, save_order, get_all_traders
from auth import require_role
require_role(["مدير", "موظف"])



st.title("📝 تسجيل طلب جديد")

# جلب أسماء التجار من قاعدة البيانات
traders = get_all_traders()
trader_names = [t[0] for t in traders]

with st.form("order_form"):
    trader = st.selectbox("اختر اسم التاجر", trader_names)
    city = st.selectbox("المدينة", ["صنعاء", "تعز", "عدن", "الحديدة"])
    weight = st.number_input("الوزن بالطن", min_value=1)
    load_type = st.selectbox("نوع الحمولة", ["مواد غذائية", "صناعية", "زراعية", "أخرى"])
    description = st.text_area("وصف الطلب")
    submitted = st.form_submit_button("تسجيل الطلب")

if submitted:
    points = calculate_points(weight)
    update_trader_points(trader, points)
    save_order(trader, city, weight,load_type, description, points)
    st.success(f"تم تسجيل الطلب بنجاح! وتمت إضافة {points} نقطة لـ {trader}")
