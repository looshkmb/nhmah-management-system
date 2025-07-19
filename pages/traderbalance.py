import streamlit as st
import pandas as pd
from data import get_all_traders


import streamlit as st
import pandas as pd
from data import get_all_traders
from auth import require_role
require_role(["مدير", "موظف", "زائر"])



st.title("📊 أرصدة التجار")

# جلب البيانات من قاعدة البيانات
traders = get_all_traders()

if traders:
    df = pd.DataFrame(traders, columns=["اسم التاجر", "رصيد النقاط"])
    st.dataframe(df)
else:
    st.info("لا توجد بيانات حتى الآن.")
