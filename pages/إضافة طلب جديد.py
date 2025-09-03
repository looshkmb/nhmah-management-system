import streamlit as st
from utils import calculate_points
from data import update_trader_points, save_order, get_all_traders
from auth import require_role
require_role(["مدير", "موظف"])



import streamlit as st
from data import save_order, update_trader_points, get_all_traders

st.set_page_config(page_title="📝 تسجيل طلب جديد", layout="wide")
st.title("📝 تسجيل طلب جديد")

# التاجر
trader_names = [t[0] for t in get_all_traders()]
trader_name = st.selectbox("👤 التاجر", trader_names)

# المدينة
city = st.text_input("🏙️ المدينة")

# منطقة النهمة
region = st.selectbox("📍 منطقة النهمة", [
    "صوامع السنابل", "صوامع البحر الأحمر", "صوامع العربية"
])

# وزن الكيس
bag_weight = st.number_input("⚖️ وزن الكيس (كجم)", min_value=1, value=50)

# عدد الأكياس
num_bags = st.number_input("📦 عدد الأكياس", min_value=1, step=1)

# نوع الحمولة
load_type = st.selectbox("🛒 نوع الحمولة", ["دقيق ", "قمح", "نخالة", "أخرى"])

# الوصف
description = st.text_area("📃 وصف الطلب")

# الوزن والعدد
total_weight = num_bags * bag_weight
trailers = total_weight // 37500
st.info(f"💡 الوزن الإجمالي: {total_weight} كجم")
st.write(f"🚚 يعادل تقريبًا: {trailers} قاطرة")

# النقاط
points = 1 if num_bags == 750 else int(total_weight / 1000)

if st.button("✅ حفظ الطلب"):
    # دمج المدينة مع المنطقة مثلاً: "الحديدة - صوامع السنابل"
    full_city = f"{city} - {region}"

    save_order(trader_name, full_city, total_weight, load_type, description, points)
    update_trader_points(trader_name, points)
    st.success("🎉 تم تسجيل الطلب وتحديث نقاط التاجر")