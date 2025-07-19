import streamlit as st
from data import count_traders, count_orders, count_today_orders, count_transactions_by_action, get_total_points
from datetime import date
import pandas as pd
import matplotlib.pyplot as plt
from data import get_order_counts_by_day
import matplotlib.pyplot as plt
from data import get_order_distribution_by_trader
st.set_page_config(page_title="📊 لوحة التحكم", layout="wide")
st.title("📊 لوحة التحكم")



st.markdown("### 📈 نشاط الطلبات خلال آخر 7 أيام")

data = get_order_counts_by_day()
if data:
    df = pd.DataFrame(data, columns=["التاريخ", "عدد الطلبات"])
    df = df.sort_values("التاريخ")  # لترتيب الأيام تصاعديًا

    st.line_chart(df.set_index("التاريخ"))  # يمكنك استخدام st.bar_chart(df.set_index("التاريخ")) أيضًا
else:
    st.info("لا توجد بيانات كافية لعرض مخطط الأيام.")

#مخطط لطلبات التجار
order_data = get_order_distribution_by_trader()
if order_data:
    traders = [item[0] for item in order_data]
    counts = [item[1] for item in order_data]
    total = sum(counts)
    percentages = [round((c / total) * 100, 1) for c in counts]

    # عرض الجدول
    df = pd.DataFrame({
        "التاجر": traders,
        "عدد الطلبات": counts,
        "النسبة (%)": percentages
    })
    st.markdown("### 🧾 تفاصيل الطلبات لكل تاجر")
    st.dataframe(df)

    # عرض مخطط الكعكة
    fig, ax = plt.subplots()
    ax.pie(
        counts, labels=traders, autopct="%1.1f%%", startangle=90
    )
    ax.axis("equal")
    
else:
    st.info("لا توجد بيانات كافية لعرض المخطط والجدول.")
# بطاقات الإحصاء
col1, col2, col3 = st.columns(3)
col1.metric("👥 عدد التجار", count_traders())
col2.metric("📝 عدد الطلبات", count_orders())
col3.metric("🗓️ طلبات اليوم", count_today_orders(date.today().isoformat()))

col4, col5, col6 = st.columns(3)
col4.metric("🚚 الشاحنات الخارجة", count_transactions_by_action("خصم"))
col5.metric("🎯 إجمالي النقاط", get_total_points())


