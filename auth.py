import pandas as pd
import os

# المسار الصحيح للـ CSV
CSV_FILE = "data/users.csv"

# تهيئة الملف لو مش موجود
def init_users():
    if not os.path.exists(CSV_FILE):
        df = pd.DataFrame(columns=["username", "role"])
        df.to_csv(CSV_FILE, index=False)

# التحقق لو الاسم موجود مسبقًا
def username_exists(username):
    init_users()
    df = pd.read_csv(CSV_FILE)
    return username in df["username"].values

# تسجيل مستخدم جديد
def register_user(username, role):
    init_users()
    if username_exists(username):
        return False  # الاسم موجود بالفعل
    df = pd.read_csv(CSV_FILE)
    df.loc[len(df)] = [username, role]
    df.to_csv(CSV_FILE, index=False)
    return True

# تسجيل الدخول
def login_user(username, role):
    init_users()
    df = pd.read_csv(CSV_FILE)
    user = df[(df["username"] == username) & (df["role"] == role)]
    return not user.empty

# للحصول على كل المستخدمين (لـ Admin)
def get_all_users():
    init_users()
    return pd.read_csv(CSV_FILE)