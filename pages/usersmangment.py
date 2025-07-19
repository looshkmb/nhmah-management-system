import streamlit as st
import pandas as pd
from data import add_user, get_all_users, delete_user
from database import init_db
#from auth import require_role
#require_role(["مدير"])
st.title("👥 إدارة المستخدمين")



# تهيئة قاعدة البيانات (مرة واحدة)
init_db()
users = get_all_users()
usernames = [u[0] for u in users] if users else []

# ➕ إضافة مستخدم جديد
st.subheader("➕ إضافة مستخدم جديد")
with st.form("add_user_form"):
    username = st.text_input("اسم المستخدم")
    password = st.text_input("كلمة المرور", type="password")
    role = st.selectbox("الصلاحية", ["مدير", "موظف", "زائر"])
    submitted = st.form_submit_button("إضافة المستخدم")

if submitted:
    try:
        add_user(username, password, role)
        st.success(f"✅ تم إضافة المستخدم {username} بصلاحية {role}")
    except Exception as e:
        st.error(f"حدث خطأ أثناء الإضافة: {e}")

# 📋 عرض جميع المستخدمين
st.subheader("📋 قائمة المستخدمين")
users = get_all_users()
usernames = [u[0] for u in users] if users else []

if users:
    df = pd.DataFrame(users, columns=["اسم المستخدم", "الصلاحية"])
    st.dataframe(df)
else:
    st.info("لا توجد بيانات مستخدمين حتى الآن.")



# ✏️ تحديث صلاحية مستخدم
st.subheader("✏️ تعديل صلاحية مستخدم")


if users:
    with st.form("update_user_role_form"):
        user_to_update = st.selectbox("اختر اسم المستخدم", usernames, key="update_user")
        new_role = st.selectbox("اختر الصلاحية الجديدة", ["مدير", "موظف", "زائر"])
        update_submitted = st.form_submit_button("تحديث الصلاحية")

    if update_submitted:
        try:
            update_user_role(user_to_update, new_role)
            st.success(f"✅ تم تحديث صلاحية {user_to_update} إلى {new_role}")
        except Exception as e:
            st.error(f"حدث خطأ أثناء التحديث: {e}")



# ❌ حذف مستخدم
st.subheader("❌ حذف مستخدم")
usernames = [u[0] for u in users] if users else []
with st.form("delete_user_form"):
    user_to_delete = st.selectbox("اختر اسم المستخدم", usernames)
    confirm_delete = st.checkbox("أؤكد أنني أريد حذف هذا المستخدم")
    delete_submitted = st.form_submit_button("حذف المستخدم")

if delete_submitted and confirm_delete:
    try:
        delete_user(user_to_delete)
        st.warning(f"تم حذف المستخدم {user_to_delete} بنجاح.")
    except Exception as e:
        st.error(f"حدث خطأ أثناء الحذف: {e}")
elif delete_submitted:
    st.error("يرجى تأكيد الحذف قبل المتابعة.")
