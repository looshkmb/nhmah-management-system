import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from data import (
    get_all_traders,
    get_trader_points,
    get_points_by_region,
    generate_region_points_report
)

st.set_page_config(page_title="📄 التقارير", layout="wide")
st.title("📄 تقرير توزيع النقاط حسب مناطق التحميل")

# التاجر
trader_names = [t[0] for t in get_all_traders()]
selected_trader = st.selectbox("👤 اختر التاجر", trader_names)

# النقاط
total_points = get_trader_points(selected_trader)
region_data = get_points_by_region(selected_trader)

if region_data:
    st.metric("🎯 إجمالي النقاط", total_points)
    
    # جدول
    st.subheader("📍 توزيع النقاط حسب المنطقة")
    df = pd.DataFrame(list(region_data.items()), columns=["📍 المنطقة", "🎯 النقاط"])
    st.dataframe(df, use_container_width=True)


    # تقرير PDF
    if st.button("📥 إنشاء تقرير PDF"):
        file_path = generate_region_points_report(selected_trader, region_data, total_points)
        with open(file_path, "rb") as f:
            st.download_button("📄 تحميل التقرير", data=f.read(), file_name=file_path)
else:
    st.warning("⚠️ لا توجد بيانات لهذا التاجر بعد.")
