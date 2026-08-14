import streamlit as st
import json
import os
from datetime import datetime, timedelta
import calendar

# إعداد الصفحة
st.set_page_config(page_title="PRO-MECHANIC | Enterprise Suite", page_icon="⚙️", layout="wide")

# إدارة الجلسة (اللغة، الثيم، المستخدم)
query_params = st.query_params
saved_user = query_params.get("user", None)

if "logged_in_user" not in st.session_state: st.session_state.logged_in_user = saved_user
if "active_tab" not in st.session_state: st.session_state.active_tab = "تسجيل ورشة جديدة / صيانة"
if "theme_mode" not in st.session_state: st.session_state.theme_mode = "داكن"
if "lang" not in st.session_state: st.session_state.lang = "العربية"
if "font_size_val" not in st.session_state: st.session_state.font_size_val = 15
if "show_password" not in st.session_state: st.session_state.show_password = False

DB_FILE = "users.json"
CARS_FILE = "cars_db.json"

def load_json(file, default):
    if not os.path.exists(file): return default
    with open(file, "r", encoding="utf-8") as f: return json.load(f)

def save_json(file, data):
    with open(file, "w", encoding="utf-8") as f: json.dump(data, f, ensure_ascii=False, indent=4)

users_db = load_json(DB_FILE, {"admin": {"name": "مدير النظام", "password": "admin123", "expiry_date": "2030-12-31", "role": "admin"}})
cars_db = load_json(CARS_FILE, [])

if st.session_state.logged_in_user:
    if st.session_state.logged_in_user not in users_db:
        st.session_state.logged_in_user = None
        st.query_params.clear()

is_dark = st.session_state.theme_mode == "داكن"
is_ar = st.session_state.lang == "العربية"
dir_val = "rtl" if is_ar else "ltr"
align_val = "right" if is_ar else "left"

# نصوص مترجمة سريعة
t = {
    "login_title": "🔐 تسجيل الدخول للورشة" if is_ar else "🔐 Workshop Login",
    "user_name": "👤 اسم المستخدم" if is_ar else "👤 Username",
    "password": "🔒 كلمة المرور" if is_ar else "🔒 Password",
    "login_btn": "🚀 دخول للنظام" if is_ar else "🚀 Login to System",
    "login_err": "❌ بيانات الدخول غير صحيحة" if is_ar else "❌ Invalid login details",
    "sub_title": "💳 طلب اشتراك أو تجديد جديد" if is_ar else "💳 Request Subscription / Renewal",
    "sub_desc": "للاشتراك في النظام أو تجديد حسابك، يرجى التحويل عبر إحدى الطرق أدناه:" if is_ar else "To subscribe or renew, please transfer via:",
    "master_lbl": "💳 رقم الماستر كارد (للتحويل المالي):" if is_ar else "💳 Master Card Number:",
    "zain_lbl": "📱 رقم زين كاش (للتحويل الفوري):" if is_ar else "📱 Zain Cash Number:",
    "contact_info": "📞 للإستفسار، طلب الحساب، والأسعار (تواصل مباشر):" if is_ar else "📞 For Inquiries & Pricing:",
    "main_menu": "القائمة الرئيسية" if is_ar else "Main Menu",
    "display_settings": "إعدادات العرض" if is_ar else "Display Settings",
    "font_size": "حجم الخط" if is_ar else "Font Size",
    "logout": "🚪  خروج" if is_ar else "🚪  Logout",
    "connected": "● متصل بنجاح" if is_ar else "● Connected",
    "save_success": "تم الحفظ بنجاح!" if is_ar else "Saved Successfully!",
}

bg_color = "#0f172a" if is_dark else "#f8fafc"
card_bg = "#1e293b" if is_dark else "#ffffff"
text_main = "#ffffff" if is_dark else "#0f172a"
text_muted = "#cbd5e1" if is_dark else "#334155"
input_bg = "#090d16" if is_dark else "#f1f5f9"
input_border = "#475569" if is_dark else "#94a3b8"
sidebar_bg = "#0b1120" if is_dark else "#ffffff"
card_border = "#334155" if is_dark else "#cbd5e1"

btn_grad = "linear-gradient(135deg, #059669, #047857)" if is_dark else "linear-gradient(135deg, #2563eb, #1d4ed8)"
btn_hover = "linear-gradient(135deg, #10b981, #059669)" if is_dark else "linear-gradient(135deg, #3b82f6, #2563eb)"

st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;900&display=swap');

    .stApp {{
        background-color: {bg_color};
        font-family: 'Cairo', sans-serif !important;
        font-size: {st.session_state.font_size_val}px !important;
        direction: {dir_val} !important;
        text-align: {align_val} !important;
    }}
    
    div.row-widget.stRadio > div {{
        display: none !important;
    }}

    [data-testid="stSidebarHeader"] {{
        display: none !important;
    }}
    header[data-testid="stHeader"] {{
        background: transparent !important;
    }}

    .custom-card {{
        background: {card_bg};
        border: 1px solid {card_border};
        padding: 26px;
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
        margin-bottom: 22px;
        direction: {dir_val} !important;
        text-align: {align_val} !important;
    }}

    div.stButton > button {{ 
        background: {btn_grad} !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        color: #ffffff !important;
        border-radius: 12px !important;
        padding: 10px 20px !important;
        font-weight: 900 !important;
        font-size: 16px !important;
        font-family: 'Cairo', sans-serif !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15) !important;
        text-shadow: 0 1px 2px rgba(0,0,0,0.3);
        transition: all 0.2s ease-in-out !important;
    }}
    div.stButton > button:hover {{
        background: {btn_hover} !important;
        transform: translateY(-1px);
    }}

    h1, h2, h3 {{ color: {text_main} !important; font-weight: 900 !important; font-family: 'Cairo', sans-serif !important; text-align: {align_val} !important; }}
    p, label, span, div {{ color: {text_muted} !important; font-weight: 700 !important; font-size: {st.session_state.font_size_val}px !important; font-family: 'Cairo', sans-serif !important; }}
    
    input, select, textarea, div[data-baseweb="select"] > div {{ 
        background-color: {input_bg} !important; 
        color: {text_main} !important; 
        border-radius: 10px !important;
        border: 1px solid {input_border} !important;
        font-family: 'Cairo', sans-serif !important;
        font-weight: 700 !important;
        direction: {dir_val} !important;
    }}
    
    [data-testid="stSidebar"] {{
        background-color: {sidebar_bg};
        border-left: 1px solid {input_border};
        padding-top: 15px;
        direction: {dir_val} !important;
    }}
    
    [data-testid="stMetricValue"] {{
        color: {"#34d399" if is_dark else "#2563eb"} !important;
        font-weight: 900 !important;
    }}
    </style>
""", unsafe_allow_html=True)

def render_calendar():
    st.markdown("---")
    st.subheader("📅 التقويم الشهري" if is_ar else "📅 Monthly Calendar")
    now = datetime.now()
    cal_text = calendar.month(now.year, now.month)
    st.code(cal_text, language="text")

if st.session_state.logged_in_user is None:
    st.markdown(f"""
        <div style="text-align: center; padding: 50px 20px 30px 20px;">
            <div style="font-size: 120px; margin-bottom: 20px; line-height: 1;">⚙️</div>
            <h1 style="font-size: 48px; color: {text_main}; margin-bottom: 10px; font-weight: 900; text-align: center;">PRO-MECHANIC SUITE</h1>
            <p style="font-size: 22px; color: {text_muted}; margin-top: 0; text-align: center;">{'منصة إدارة ورشة الصيانة والخدمات الهندسية الفاخرة' if is_ar else 'Advanced Workshop Management Suite'}</p>
        </div>
    """, unsafe_allow_html=True)
    
    col_login, col_sub = st.columns([1.1, 1.1], gap="large")
    
    with col_login:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.subheader(t["login_title"])
        username_input = st.text_input(t["user_name"], key="login_user_input")
        
        pwd_type = "default" if st.session_state.show_password else "password"
        password_input = st.text_input(t["password"], type=pwd_type, key="login_pass_input")
        
        col_space, col_eye = st.columns([3, 1])
        with col_eye:
            eye_label = "👁️ إخفاء" if st.session_state.show_password else "👁️‍🗨️ إظهار"
            if st.button(eye_label, key="clean_eye_btn", use_container_width=True):
                st.session_state.show_password = not st.session_state.show_password
                st.rerun()

        st.write("")
        if st.button(t["login_btn"], use_container_width=True, key="login_submit_btn"):
            if username_input in users_db and users_db[username_input]["password"] == password_input:
                st.session_state.logged_in_user = username_input
                st.query_params["user"] = username_input
                st.rerun()
            else:
                st.error(t["login_err"])
        st.markdown('</div>', unsafe_allow_html=True)

    with col_sub:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.subheader(t["sub_title"])
        st.write(t["sub_desc"])
        st.text_input(t["master_lbl"], value="5282126845", disabled=True, key="sub_master")
        st.text_input(t["zain_lbl"], value="77415870784", disabled=True, key="sub_zain")
        st.info("💡 " + ("بعد إتمام التحويل، يرجى مراسلتنا عبر الواتساب أو الاتصال بالرقم أدناه لإرسال الحساب والرمز والأسعار." if is_ar else "After transfer, contact us via WhatsApp."))
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(f"""
        <div class="custom-card" style="text-align: center; background: {sidebar_bg}; padding: 20px; margin-top: 10px;">
            <h3 style="margin-bottom: 10px; font-size: 18px; text-align: center;">{t["contact_info"]}</h3>
            <p style="font-size: 18px; font-weight: bold; color: {'#34d399' if is_dark else '#2563eb'}; direction: ltr; text-align: center;">+964 774 928 8379</p>
        </div>
    """, unsafe_allow_html=True)

else:
    current_username = st.session_state.logged_in_user
    user_info = users_db[current_username]
    
    with st.sidebar:
        col_ctrl1, col_ctrl2 = st.columns(2)
        with col_ctrl1:
            theme_btn_label = "🌙" if is_dark else "☀️"
            if st.button(theme_btn_label, use_container_width=True, key="theme_toggle_btn"):
                st.session_state.theme_mode = "فاتح" if is_dark else "داكن"
                st.rerun()
        with col_ctrl2:
            lang_btn_label = "EN" if is_ar else "عربي"
            if st.button(lang_btn_label, use_container_width=True, key="lang_toggle_btn"):
                st.session_state.lang = "English" if is_ar else "العربية"
                st.rerun()

        st.write("")

        workshop_box_bg = "#111827" if is_dark else "#f1f5f9"
        workshop_title_color = "#ffffff" if is_dark else "#0f172a"
        workshop_sub_color = "#34d399" if is_dark else "#2563eb"
        
        st.markdown(f"""
            <div style="background: {workshop_box_bg}; padding: 16px; border-radius: 14px; border: 1px solid {card_border}; margin-bottom: 20px; direction: {dir_val}; text-align: {align_val};">
                <div style="font-weight: 900; color: {workshop_title_color}; font-size: 15px; margin-bottom: 4px;">🏢 {user_info['name']}</div>
                <div style="color: {workshop_sub_color}; font-size: 11px; font-weight: 700;">{t["connected"]}</div>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"<p style='color: {text_main}; font-size: 11px; font-weight: 900; letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 10px;'>{t['main_menu']}</p>", unsafe_allow_html=True)
        
        if is_ar:
            nav_items = [
                ("🚗", "تسجيل ورشة جديدة / صيانة"),
                ("🔍", "البحث برقم الشاصي (VIN)"),
                ("📊", "التقرير اليومي"),
                ("📅", "التقرير الأسبوعي"),
                ("📈", "التقرير الشهري")
            ]
        else:
            nav_items = [
                ("🚗", "New Workshop / Maintenance"),
                ("🔍", "Search by VIN"),
                ("📊", "Daily Report"),
                ("📅", "Weekly Report"),
                ("📈", "Monthly Report")
            ]
        
        for icon, label in nav_items:
            is_active = st.session_state.active_tab == label
            if st.button(f"{icon}  {label}", key=f"nav_{label}", use_container_width=True):
                st.session_state.active_tab = label
                st.rerun()

        st.markdown(f"<div style='margin: 25px 0 15px 0; border-top: 1px solid {input_border};'></div>", unsafe_allow_html=True)
        
        st.markdown(f"<p style='color: {text_main}; font-size: 11px; font-weight: 900; letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 8px;'>{t['display_settings']}</p>", unsafe_allow_html=True)
        st.session_state.font_size_val = st.slider(t["font_size"], min_value=12, max_value=22, value=st.session_state.font_size_val, label_visibility="collapsed", key="font_slider_main")
        
        st.write("")
        if st.button(t["logout"], use_container_width=True, key="logout_btn"):
            st.session_state.logged_in_user = None
            st.query_params.clear()
            st.rerun()

    menu_option = st.session_state.active_tab

    if user_info["role"] == "admin":
        st.title("🛠️ لوحة تحكم الإدارة العليا" if is_ar else "🛠️ Admin Dashboard")
        with st.form("add_user"):
            new_u = st.text_input("اسم المستخدم:" if is_ar else "Username:", key="admin_new_u")
            new_n = st.text_input("اسم الورشة:" if is_ar else "Workshop Name:", key="admin_new_n")
            new_p = st.text_input("كلمة المرور:" if is_ar else "Password:", key="admin_new_p")
            months = st.number_input("مدة الاشتراك (بالشهور):" if is_ar else "Subscription Months:", 1, 12, 1, key="admin_months")
            if st.form_submit_button("إضافة الورشة الجديدة" if is_ar else "Add New Workshop"):
                calc_exp = (datetime.now() + timedelta(days=30*months)).strftime("%Y-%m-%d")
                users_db[new_u] = {"name": new_n, "password": new_p, "expiry_date": calc_exp, "role": "user"}
                save_json(DB_FILE, users_db)
                st.success(t["save_success"])

    else:
        if menu_option in ["تسجيل ورشة جديدة / صيانة", "New Workshop / Maintenance"]:
            with st.container():
                st.markdown('<div class="custom-card">', unsafe_allow_html=True)
                st.subheader("📝 تسليم سيارة جديدة / صيانة" if is_ar else "📝 New Car / Maintenance Registration")
                c1, c2, c3 = st.columns(3)
                with c1: vin = st.text_input("رقم الشاسي (VIN)*" if is_ar else "VIN Number*", key="car_vin")
                with c2: owner_name = st.text_input("اسم صاحب السيارة" if is_ar else "Owner Name", key="car_owner")
                with c3: phone = st.text_input("رقم الهاتف" if is_ar else "Phone Number", key="car_phone")
                st.markdown('</div>', unsafe_allow_html=True)

            with st.container():
                st.markdown('<div class="custom-card">', unsafe_allow_html=True)
                st.subheader("🚗 تفاصيل السيارة والشركة المصنعة" if is_ar else "🚗 Car Details & Brand")
                
                brand_logos = {
                    "تويوتا (Toyota)": "🇯🇵 🔴 تويوتا",
                    "هيونداي (Hyundai)": "🇰🇷 🔵 هيونداي",
                    "كيا (Kia)": "🇰🇷 🏎️ كيا",
                    "نيسان (Nissan)": "🇯🇵 ⚪ نيسان",
                    "فورد (Ford)": "🇺🇸 🔷 فورد",
                    "شيفروليه (Chevrolet)": "🇺🇸 ➕ شيفروليه",
                    "مرسيدس (Mercedes-Benz)": "🇩🇪 ⭐ مرسيدس",
                    "بي إم دبليو (BMW)": "🇩🇪 🎡 بي إم دبليو",
                    "أودي (Audi)": "🇩🇪 ⭕ أودي",
                    "لكزس (Lexus)": "🇯🇵 🔲 لكزس",
                    "هوندا (Honda)": "🇯🇵 🇭 هوندا",
                    "ميتسوبيشي (Mitsubishi)": "🇯🇵 🔺 ميتسوبيشي",
                    "مازدا (Mazda)": "🇯🇵 🦅 مازدا",
                    "جي إم سي (GMC)": "🇺🇸 🟥 جي إم سي",
                    "جيب (Jeep)": "🇺🇸 🚙 جيب",
                    "دودج (Dodge)": "🇺🇸 🐏 دودج",
                    "رينو (Renault)": "🇫🇷 💠 رينو",
                    "بيجو (Peugeot)": "🇫🇷 🦁 بيجو",
                    "شيري (Chery)": "🇨🇳 🟠 شيري",
                    "هافال (Haval)": "🇨🇳 🚙 هافال",
                    "جيلي (Geely)": "🇨🇳 🔵 جيلي",
                    "بي واي دي (BYD)": "🇨🇳 ⚡ بي واي دي",
                    "أخرى": "🚗 🌐 أخرى"
                }
                
                col_b1, col_b2 = st.columns([2, 1])
                with col_b1:
                    car_brand = st.selectbox("شركة السيارة" if is_ar else "Car Brand", list(brand_logos.keys()), key="car_brand_select")
                with col_b2:
                    st.markdown(f"""
                        <div style="text-align: center; margin-top: 28px; padding: 11px; background: {input_bg}; border-radius: 10px; border: 1px solid {input_border}; font-weight: bold; color: {text_main};">
                            {brand_logos[car_brand]}
                        </div>
                    """, unsafe_allow_html=True)
                
                c_model, c_year = st.columns(2)
                with c_model: car_model = st.text_input("الموديل" if is_ar else "Model", key="car_model_input")
                with c_year: car_year = st.number_input("سنة الصنع" if is_ar else "Manufacturing Year", 1990, 2026, 2020, key="car_year_input")
                st.markdown('</div>', unsafe_allow_html=True)

            with st.container():
                st.markdown('<div class="custom-card">', unsafe_allow_html=True)
                st.subheader("⚠️ الأعطال والخدمات المطلوبة" if is_ar else "⚠️ Faults & Requested Services")
                
                fault_categories = {
                    "كهربائيات": ["فحص الفيوزات", "الضفيرة والأسلاك", "السلف (المارش)", "الدينامو (الشحن)", "الإضاءة والشمعات", "الباور ستيرنج", "النوافذ والمرايا", "نظام الـ ABS", "طرمبة البنزين"],
                    "التبريد والتكييف": ["شحن غاز الفريون", "إصلاح تنسيم المكيف", "كمبريسور التكييف", "الثلاجة الداخلية", "مروحة المكيف", "راديتر التبريد"],
                    "ميكانيك المحرك": ["تغيير الدهن والفلتر", "توقيت المحرك (الشفت)", "رأس المحرك", "البلكات والكويلات", "حرارة المحرك", "قواعد المحرك"],
                    "التعليق والحدادية": ["المساعدين والامورتيزر", "نظام التوجيه (الستيرنج)", "أقراص البريك والفحمات", "العطاسات وعامود الكردان"],
                    "البرمجة والفحص": ["فحص بالكمبيوتر (السكینر)", "برمجة جير بوكس", "مسح أخطاء Check Engine", "برمجة المفاتيح"]
                }
                
                sel_cat = st.selectbox("القسم الرئيسي" if is_ar else "Main Category", list(fault_categories.keys()), key="fault_cat_select")
                faults = st.multiselect("الأعطال المحددة" if is_ar else "Selected Faults", fault_categories[sel_cat], key="faults_multiselect")
                
                co1, co2 = st.columns(2)
                with co1:
                    est_cost = st.number_input("الكلفة التقديرية (دينار عراقي)" if is_ar else "Estimated Cost", 0, step=5000, value=50000, key="est_cost_input")
                with co2:
                    delivery_date = st.date_input("موعد التسليم المتوقع" if is_ar else "Expected Delivery Date", key="delivery_date_input")

                notes = st.text_area("ملاحظات إضافية" if is_ar else "Additional Notes", key="notes_input")
                
                if st.button("حفظ واستلام السيارة 💾" if is_ar else "Save & Receive Car 💾", use_container_width=True, key="save_car_btn"):
                    if vin and owner_name:
                        new_record = {
                            "vin": vin,
                            "owner": owner_name,
                            "phone": phone,
                            "brand": car_brand,
                            "model": car_model,
                            "year": car_year,
                            "cost": est_cost,
                            "date": datetime.now().strftime("%Y-%m-%d"),
                            "workshop": user_info['name']
                        }
                        cars_db.append(new_record)
                        save_json(CARS_FILE, cars_db)
                        st.success(t["save_success"])
                    else:
                        st.warning("يرجى ملء رقم الشاسي واسم صاحب السيارة." if is_ar else "Please fill VIN and Owner Name.")
                st.markdown('</div>', unsafe_allow_html=True)

        elif menu_option in ["البحث برقم الشاصي (VIN)", "Search by VIN"]:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.subheader("🔍 البحث برقم الشاصي (VIN)" if is_ar else "🔍 Search by VIN")
            search_vin = st.text_input("أدخل رقم الشاسي للبحث:" if is_ar else "Enter VIN to search:", key="search_vin_input")
            
            if search_vin:
                results = [c for c in cars_db if search_vin.lower() in c["vin"].lower()]
                if results:
                    st.success(f"تم العثور على {len(results)} نتيجة:" if is_ar else f"Found {len(results)} results:")
                    for car in results:
                        st.markdown(f"""
                            - **المالك / Owner:** {car['owner']} | **الهاتف / Phone:** {car['phone']}
                            - **السيارة / Car:** {car['brand']} ({car['model']} - {car['year']})
                            - **رقم الشاسي / VIN:** `{car['vin']}` | **الكلفة / Cost:** {car['cost']:,} | **التاريخ / Date:** {car['date']}
                        """)
                else:
                    st.warning("لم يتم العثور على نتائج." if is_ar else "No results found.")
            st.markdown('</div>', unsafe_allow_html=True)

        elif menu_option in ["التقرير اليومي", "Daily Report"]:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            today_str = datetime.now().strftime("%Y-%m-%d")
            st.subheader(f"📊 {'التقرير اليومي' if is_ar else 'Daily Report'} ({today_str})")
            
            today_cars = [c for c in cars_db if c['date'] == today_str and c['workshop'] == user_info['name']]
            total_revenue = sum(c['cost'] for c in today_cars)
            
            col_t1, col_t2 = st.columns(2)
            with col_t1: st.metric("عدد السيارات اليوم" if is_ar else "Cars Today", len(today_cars))
            with col_t2: st.metric("إجمالي الوارد" if is_ar else "Total Revenue", f"{total_revenue:,}")
            
            st.divider()
            for c in today_cars:
                st.write(f"- **{c['owner']}** | {c['brand']} {c['model']} | `{c['cost']:,}`")
            
            render_calendar()
            st.markdown('</div>', unsafe_allow_html=True)

        elif menu_option in ["التقرير الأسبوعي", "Weekly Report"]:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.subheader("📅 التقرير الأسبوعي" if is_ar else "📅 Weekly Report")
            now_date = datetime.now()
            week_ago = now_date - timedelta(days=7)
            
            week_cars = []
            for c in cars_db:
                try:
                    c_date = datetime.strptime(c['date'], "%Y-%m-%d")
                    if week_ago <= c_date <= now_date and c['workshop'] == user_info['name']:
                        week_cars.append(c)
                except:
                    pass
            
            total_week_revenue = sum(c['cost'] for c in week_cars)
            col_w1, col_w2 = st.columns(2)
            with col_w1: st.metric("عدد سيارات الأسبوع" if is_ar else "Weekly Cars", len(week_cars))
            with col_w2: st.metric("الإجمالي" if is_ar else "Total", f"{total_week_revenue:,}")
            
            st.divider()
            for c in week_cars:
                st.write(f"- `{c['date']}` | **{c['owner']}** | {c['brand']} | `{c['cost']:,}`")
            
            render_calendar()
            st.markdown('</div>', unsafe_allow_html=True)

        elif menu_option in ["التقرير الشهري", "Monthly Report"]:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            current_month = datetime.now().strftime("%Y-%m")
            st.subheader(f"📈 {'التقرير الشهري' if is_ar else 'Monthly Report'} ({current_month})")
            
            month_cars = [c for c in cars_db if c['date'].startswith(current_month) and c['workshop'] == user_info['name']]
            total_month_revenue = sum(c['cost'] for c in month_cars)
            
            col_m1, col_m2 = st.columns(2)
            with col_m1: st.metric("عدد سيارات الشهر" if is_ar else "Monthly Cars", len(month_cars))
            with col_m2: st.metric("الإجمالي" if is_ar else "Total", f"{total_month_revenue:,}")
            
            st.divider()
            for c in month_cars:
                st.write(f"- `{c['date']}` | **{c['owner']}** | {c['brand']} | `{c['cost']:,}`")
            
            render_calendar()
            st.markdown('</div>', unsafe_allow_html=True)