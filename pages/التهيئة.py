import streamlit as st
import pandas as pd
from database import init_db
from data import update_trader_points, get_all_traders
from auth import require_role
import shutil
from datetime import datetime
require_role(["مدير"])



st.title("🛠️ صفحة تهيئة النظام")

# زر تهيئة قاعدة البيانات
if st.button("🔄 تهيئة قاعدة البيانات"):
    init_db()
    st.success("تم تهيئة قاعدة البيانات بنجاح!")

st.subheader("🧹 تصفير قاعدة البيانات")
if st.button("⚠️ حذف جميع البيانات"):
    from data import reset_database
    reset_database()
    st.warning("تم حذف جميع البيانات من النظام.")

# 💾 النسخ الاحتياطي واستيراد البيانات
st.subheader("💾 النسخ الاحتياطي واستيراد البيانات")

# 📤 إنشاء نسخة احتياطية
if st.button("📤 إنشاء نسخة احتياطية"):
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"backup_{timestamp}.db"
        shutil.copy("database.db", backup_filename)
        st.success(f"✅ تم إنشاء نسخة احتياطية باسم {backup_filename}")
    except Exception as e:
        st.error(f"❌ فشل النسخ الاحتياطي: {e}")

# 📥 استيراد نسخة احتياطية
uploaded_backup = st.file_uploader("📥 اختر ملف النسخة الاحتياطية (SQLite)", type=["db"])
if uploaded_backup:
    st.warning("⚠️ سيتم استبدال قاعدة البيانات الحالية بهذه النسخة. تأكد من أنك تريد المتابعة.")
    if st.button("✅ تأكيد الاستيراد"):
        try:
            with open("database.db", "wb") as f:
                f.write(uploaded_backup.getbuffer())
            st.success("✅ تم استيراد النسخة الاحتياطية بنجاح.")
        except Exception as e:
            st.error(f"❌ فشل الاستيراد: {e}")

# إضافة تاجر يدويًا
st.subheader("🧑‍💼 إضافة تاجر جديد")
with st.form("add_trader_form"):
    trader_name = st.text_input("اسم التاجر")
    initial_points = st.number_input("الرصيد الابتدائي", min_value=0, value=0)
    submitted = st.form_submit_button("إضافة")

if submitted:
    update_trader_points(trader_name, initial_points)
    st.success(f"تم إضافة التاجر {trader_name} برصيد {initial_points} نقطة.")
#تحديث بيانات التاجر
st.subheader("✏️ تحديث رصيد تاجر موجود")

# جلب أسماء التجار
traders = get_all_traders()
trader_names = [t[0] for t in traders]

with st.form("update_trader_form"):
    trader_name_update = st.selectbox("اختر اسم التاجر", trader_names)
    new_points = st.number_input("الرصيد الجديد", min_value=0, value=0)
    update_submitted = st.form_submit_button("تحديث الرصيد")

if update_submitted:
    from data import get_trader_points
    current = get_trader_points(trader_name_update)
    diff = new_points - current
    update_trader_points(trader_name_update, diff)
    st.success(f"تم تحديث رصيد {trader_name_update} من {current} إلى {new_points}")

# حذف تاجر معين
st.subheader("❌ حذف تاجر معين")

# جلب أسماء التجار
traders = get_all_traders()
trader_names = [t[0] for t in traders]

with st.form("delete_trader_form"):
    trader_to_delete = st.selectbox("اختر اسم التاجر", trader_names)
    confirm_delete = st.checkbox("أؤكد أنني أريد حذف هذا التاجر")
    delete_submitted = st.form_submit_button("حذف التاجر")

if delete_submitted and confirm_delete:
    from data import delete_trader
    delete_trader(trader_to_delete)
    st.warning(f"تم حذف التاجر {trader_to_delete} وسجله بالكامل.")
elif delete_submitted:
    st.error("يرجى تأكيد الحذف قبل المتابعة.")


# 📥 تحميل تجار من ملف Excel
st.subheader("📥 تحميل تجار من ملف Excel")
uploaded_file = st.file_uploader("اختر ملف Excel", type=["xlsx"])

if uploaded_file:
    try:
        df_excel = pd.read_excel(uploaded_file)
        if "اسم التاجر" in df_excel.columns and "الرصيد" in df_excel.columns:
            for _, row in df_excel.iterrows():
                name = str(row["اسم التاجر"]).strip()
                points = int(row["الرصيد"])
                update_trader_points(name, points)
            st.success("✅ تم تحميل التجار بنجاح من الملف.")
        else:
            st.error("⚠️ تأكد أن الملف يحتوي على الأعمدة: 'اسم التاجر' و 'الرصيد'")
    except Exception as e:
        st.error(f"حدث خطأ أثناء قراءة الملف: {e}")

# عرض التجار الحاليين
st.subheader("📋 التجار الحاليون")
traders = get_all_traders()
if traders:
    df = pd.DataFrame(traders, columns=["اسم التاجر", "الرصيد"])
    st.dataframe(df)
else:
    st.info("لا توجد بيانات حتى الآن.")

