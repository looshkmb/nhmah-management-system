import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from data import get_all_traders, get_trader_points, get_points_by_region
from auth import require_role
require_role(["مدير", "موظف", "زائر"])



st.set_page_config(page_title="🎯 رصيد التاجر", layout="wide")
st.title("🎯 رصيد التاجر")

# ✅ اختيار التاجر
trader_names = [t[0] for t in get_all_traders()]
selected_trader = st.selectbox("👤 اختر التاجر", trader_names)

# ✅ عرض إجمالي النقاط
total_points = get_trader_points(selected_trader)
st.metric("📊 إجمالي النقاط", total_points)

# ✅ عرض النقاط حسب منطقة التحميل
region_data = get_points_by_region(selected_trader)

if region_data:
    df = pd.DataFrame(list(region_data.items()), columns=["📍 المنطقة", "🎯 النقاط"])
    st.subheader("📍 توزيع النقاط حسب منطقة التحميل")
    st.dataframe(df, use_container_width=True)
else:
    st.warning("⚠️ لا توجد بيانات نقاط لهذا التاجر حتى الآن.")
