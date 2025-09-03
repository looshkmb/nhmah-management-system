import streamlit as st
import pandas as pd
from data import get_trader_transactions, get_all_traders
from auth import require_role
require_role(["مدير", "موظف"])



st.title("📜 سجل العمليات للتجار")

# جلب أسماء التجار
traders = get_all_traders()
trader_names = [t[0] for t in traders]

selected_trader = st.selectbox("اختر التاجر", trader_names)

if selected_trader:
    transactions = get_trader_transactions(selected_trader)

    if transactions:
        df = pd.DataFrame(transactions, columns=["العملية", "النقاط", "التاريخ"])
        df["التاريخ"] = pd.to_datetime(df["التاريخ"])

        # اختيار نوع العملية
        filter_type = st.radio("نوع العملية", ["الكل", "إضافة", "خصم"])

        # اختيار التاريخ
        col1, col2 = st.columns(2)
        start_date = col1.date_input("📅 من تاريخ", value=df["التاريخ"].min().date())
        end_date = col2.date_input("📅 إلى تاريخ", value=df["التاريخ"].max().date())

        # تطبيق التصفية
        filtered_df = df[
            (df["التاريخ"].dt.date >= start_date) &
            (df["التاريخ"].dt.date <= end_date)
        ]

        if filter_type != "الكل":
            filtered_df = filtered_df[filtered_df["العملية"] == filter_type]

        # حساب الإجماليات
        total_add = filtered_df[filtered_df["العملية"] == "إضافة"]["النقاط"].sum()
        total_deduct = filtered_df[filtered_df["العملية"] == "خصم"]["النقاط"].sum()

        st.markdown(f"""
        ### 📊 إجمالي العمليات لـ {selected_trader} بين {start_date} و {end_date}
        - ✅ مجموع النقاط المضافة: `{total_add}`
        - ❌ مجموع النقاط المخصومة: `{total_deduct}`
        """)

        st.subheader(f"📋 العمليات ({filter_type})")
        st.dataframe(filtered_df)
    else:
        st.info("لا توجد عمليات مسجلة لهذا التاجر.")

