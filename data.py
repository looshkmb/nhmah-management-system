# data.py
#"""
#trader_data = {}
#
#def get_trader_points(trader_name):
#    """
#    إرجاع رصيد التاجر. إذا لم يكن موجودًا، يرجع 0.
#    """
#    return trader_data.get(trader_name, 0)
#
#def update_trader_points(trader_name, points):
#    """
#    تحديث رصيد التاجر بإضافة أو خصم نقاط.
#    """
#    current = trader_data.get(trader_name, 0)
#    trader_data[trader_name] = current + points
#-------------------------------------------------------------------------------الكود السابق
import sqlite3
import hashlib
import arabic_reshaper
from arabic_reshaper import reshape
from bidi.algorithm import get_display
from fpdf import FPDF
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def add_user(username, password, role):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    hashed = hash_password(password)
    cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", (username, hashed, role))
    conn.commit()
    conn.close()

def authenticate_user(username, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    hashed = hash_password(password)
    cursor.execute("SELECT role FROM users WHERE username = ? AND password = ?", (username, hashed))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None


DB_NAME = 'database.db'

# ✅ إضافة أو تحديث رصيد التاجر
def update_trader_points(trader_name, points):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # تحقق هل التاجر موجود
    cursor.execute("SELECT points FROM traders WHERE name = ?", (trader_name,))
    result = cursor.fetchone()

    if result:
        new_points = result[0] + points
        cursor.execute("UPDATE traders SET points = ? WHERE name = ?", (new_points, trader_name))
    else:
        cursor.execute("INSERT INTO traders (name, points) VALUES (?, ?)", (trader_name, points))

    # سجل العملية
    action = "إضافة" if points > 0 else "خصم"
    cursor.execute("INSERT INTO transactions (trader_name, action, points) VALUES (?, ?, ?)",
                   (trader_name, action, abs(points)))

    conn.commit()
    conn.close()

# 📊 جلب رصيد التاجر
def get_trader_points(trader_name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT points FROM traders WHERE name = ?", (trader_name,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else 0

# 📝 حفظ طلب جديد
def save_order(trader_name, city, weight,load_type ,description, points_awarded):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO orders (trader_name, city, weight,load_type, description, points_awarded)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (trader_name, city, weight,load_type ,description, points_awarded))
    conn.commit()
    conn.close()

# 📋 جلب جميع أرصدة التجار
def get_all_traders():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT name, points FROM traders")
    result = cursor.fetchall()
    conn.close()
    return result

# 📜 جلب سجل العمليات لتاجر معين
def get_trader_transactions(trader_name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT action, points ,date FROM transactions WHERE trader_name = ?", (trader_name,))
    result = cursor.fetchall()
    conn.close()
    return result
#تصفير قاعدة البيانات
def reset_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM traders")
    cursor.execute("DELETE FROM orders")
    cursor.execute("DELETE FROM transactions")
    conn.commit()
    conn.close()

#حذف سجل تاجر معين
def delete_trader(trader_name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM traders WHERE name = ?", (trader_name,))
    cursor.execute("DELETE FROM orders WHERE trader_name = ?", (trader_name,))
    cursor.execute("DELETE FROM transactions WHERE trader_name = ?", (trader_name,))
    conn.commit()
    conn.close()

def get_all_users():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT username, role FROM users")
    result = cursor.fetchall()
    conn.close()
    return result

def delete_user(username):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE username = ?", (username,))
    conn.commit()
    conn.close()

def update_user_role(username, new_role):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET role = ? WHERE username = ?", (new_role, username))
    conn.commit()
    conn.close()

def count_traders():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM traders")
    return cursor.fetchone()[0]

def count_orders():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM orders")
    return cursor.fetchone()[0]

def count_today_orders(today):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM orders WHERE date = ?", (today,))
    return cursor.fetchone()[0]

def count_transactions_by_action(action):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM transactions WHERE action = ?", (action,))
    return cursor.fetchone()[0]

def get_total_points():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(points) FROM traders")
    result = cursor.fetchone()[0]
    return result if result else 0

def get_order_counts_by_day():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT date, COUNT(*) 
        FROM orders 
        GROUP BY date 
        ORDER BY date DESC 
        LIMIT 7
    ''')
    result = cursor.fetchall()
    conn.close()
    return result

def get_order_distribution_by_trader():
    import sqlite3
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT trader_name, COUNT(*) 
        FROM orders 
        GROUP BY trader_name
    ''')
    result = cursor.fetchall()
    conn.close()
    return result
def get_trader_order_history(trader_name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT date, city, weight, load_type, description, points_awarded
        FROM orders
        WHERE trader_name = ?
        ORDER BY date DESC
    ''', (trader_name,))
    result = cursor.fetchall()
    conn.close()
    return result

def generate_trader_report(trader_name, transactions):
    pdf = FPDF()
    pdf.add_page()

    # تحميل خط يدعم العربية
    pdf.add_font("ArialUnicode", "", "fonts/ArialUnicode.otf", uni=True)
    pdf.set_font("ArialUnicode", size=12)

    pdf.cell(200, 10, txt=f"تقرير معاملات التاجر: {trader_name}", ln=True, align='C')
    pdf.ln(10)

    pdf.cell(30, 10, "التاريخ", border=1)
    pdf.cell(30, 10, "المدينة", border=1)
    pdf.cell(30, 10, "الوزن", border=1)
    pdf.cell(40, 10, "نوع الحمولة", border=1)
    pdf.cell(60, 10, "الوصف", border=1)
    pdf.ln()

    for entry in transactions:
        date, city, weight, load_type, description, points = entry
        pdf.cell(30, 10, date, border=1)
        pdf.cell(30, 10, city, border=1)
        pdf.cell(30, 10, str(weight), border=1)
        pdf.cell(40, 10, load_type, border=1)
        pdf.cell(60, 10, description[:30], border=1)
        pdf.ln()

    file_name = f"{trader_name}_report.pdf"
    pdf.output(file_name)
    return

def get_points_by_region(trader_name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT city, SUM(points_awarded)
        FROM orders
        WHERE trader_name = ?
        GROUP BY city
    ''', (trader_name,))
    region_points = cursor.fetchall()
    conn.close()

    # فصل المنطقة عن المدينة
    result = {}
    for row in region_points:
        full_city = row[0]  # مثال: "الحديدة - صوامع السنابل"
        if " - " in full_city:
            region = full_city.split(" - ")[-1].strip()
        else:
            region = full_city
        result[region] = row[1]
    return result



def get_points_by_region(trader_name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT city, SUM(points_awarded)
        FROM orders
        WHERE trader_name = ?
        GROUP BY city
    ''', (trader_name,))
    rows = cursor.fetchall()
    conn.close()

    result = {}
    for city, points in rows:
        if " - " in city:
            region = city.split(" - ")[-1].strip()
        else:
            region = city
        result[region] = result.get(region, 0) + points
    return result

def reshape_arabic(text):
    reshaped = arabic_reshaper.reshape(text)
    return get_display(reshaped)

def reshape_arabic(text):
    return get_display(reshape(text))

def generate_region_points_report(trader_name, region_data, total_points):
    pdf = FPDF()
    pdf.add_page()
    pdf.add_font("Arabic", "", "fonts/ArialUnicode.otf", uni=True)
    pdf.set_font("Arabic", size=14)

    header = reshape_arabic(f"تقرير توزيع النقاط حسب المناطق للتاجر: {trader_name}")
    pdf.cell(0, 10, txt=header, ln=True, align="C")
    pdf.ln(10)

    pdf.set_font("Arabic", size=12)
    pdf.cell(70, 10, reshape_arabic("📍 المنطقة"), border=1, align="C")
    pdf.cell(50, 10, reshape_arabic("🎯 النقاط"), border=1, align="C")
    pdf.ln()

    for region, points in region_data.items():
        pdf.cell(70, 10, reshape_arabic(region), border=1, align="C")
        pdf.cell(50, 10, str(points), border=1, align="C")
        pdf.ln()

    pdf.ln(5)
    pdf.set_font("Arabic", size=13)
    pdf.cell(0, 10, txt=reshape_arabic(f"📊 إجمالي النقاط: {total_points}"), ln=True, align="R")

    file_name = f"{trader_name}_region_report.pdf"
    pdf.output(file_name)
    return file_name

