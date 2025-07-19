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
