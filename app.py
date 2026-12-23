import streamlit as st
import pandas as pd

st.set_page_config(page_title="NeuroStudy", page_icon="🧠", layout="wide")

# اختيار الثيم
theme = st.sidebar.selectbox(
    "اختر لون المنصة (Theme):",
    ["Baby Blue (سمائي فاتح)", "Baby Pink (وردي فاتح)", "Dark Mode (ليلي بارد)"]
)

if theme == "Baby Blue (سمائي فاتح)":
    bg = "#EBF7FF"          # سمائي فاتح كلش هادئ
    card_bg = "#FFFFFF"     # خلفية المربعات أبيض نقي
    primary = "#5FA8D3"     # أزرق سمائي لطيف للأزرار
    text = "#1B3A4B"        # كتابة واضحة مريحة
    heading = "#1D5B79"     # عناوين أوضح
    border = "#BEE3F8"      # حدود سمائية ناعمة
    info_bg = "#DFF2FF"     # مربع الواجب سمائي فاتح
elif theme == "Baby Pink (وردي فاتح)":
    bg = "#FFF5F7"
    card_bg = "#FFFFFF"
    primary = "#E899AE"
    text = "#4A2530"
    heading = "#A64D68"
    border = "#F6D5DF"
    info_bg = "#FFE8EE"
else:  # Dark Mode بارد ومريح مو أسود بأسود
    bg = "#1A2332"          # كحلي-رمادي بارد
    card_bg = "#243144"     # درجة أفتح للمربعات
    primary = "#6BA3BE"     # أزرق بارد للأزرار
    text = "#F0F4F8"        # كتابة بيضاء فاتحة
    heading = "#A8D5E5"     # عناوين سمائية فاتحة
    border = "#36475E"
    info_bg = "#243144"

st.markdown(f"""
    <style>
    /* الخلفية العامة والنصوص */
    .stApp {{ background-color: {bg}; color: {text}; }}
    .stApp p, .stApp label, .stApp span, .stMarkdown, .stMarkdown p {{ color: {text} !important; }}
    h1, h2, h3 {{ color: {heading} !important; }}

    /* القائمة الجانبية */
    [data-testid="stSidebar"] {{
        background-color: {card_bg} !important;
        border-left: 1px solid {border};
    }}

    /* التبويبات */
    .stTabs [data-baseweb="tab"] {{ color: {text} !important; font-weight: 600; }}
    .stTabs [aria-selected="true"] {{ color: {heading} !important; border-bottom: 3px solid {primary} !important; }}

    /* الأزرار */
    .stButton>button {{
        background-color: {primary} !important;
        color: #FFFFFF !important;
        border-radius: 12px;
        border: none;
        font-weight: bold;
    }}

    /* إصلاح لون القوائم المنسدلة (Selectbox) حتى ما تصير سودة */
    [data-baseweb="select"] > div {{
        background-color: {card_bg} !important;
        color: {text} !important;
        border: 1px solid {border} !important;
        border-radius: 10px !important;
    }}
    [data-baseweb="select"] span, [data-baseweb="select"] div {{
        color: {text} !important;
    }}

    /* إصلاح لون مربع رفع الملفات (File Uploader) */
    [data-testid="stFileUploader"] section {{
        background-color: {card_bg} !important;
        border: 2px dashed {primary} !important;
        border-radius: 12px !important;
    }}
    [data-testid="stFileUploader"] section small,
    [data-testid="stFileUploader"] section span,
    [data-testid="stFileUploader"] section div {{
        color: {text} !important;
    }}
    [data-testid="stFileUploader"] button {{
        background-color: {primary} !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px !important;
    }}

    /* إصلاح مربع التنبيه/الواجب (Info Box) */
    [data-testid="stAlert"] {{
        background-color: {info_bg} !important;
        border: 1px solid {border} !important;
        border-radius: 12px !important;
    }}
    [data-testid="stAlert"] p {{
        color: {text} !important;
    }}
    </style>
""", unsafe_allow_html=True)

# قائمة مواد المرحلة الأولى - هندسة الذكاء الاصطناعي
SUBJECTS = [
    "أساسيات الذكاء الاصطناعي (Fundamentals of AI)",
    "برمجة بايثون (Python Programming)",
    "الرسم الهندسي (Engineering Drawing / AutoCAD)",
    "الرياضيات 1 (Mathematics 1)",
    "الدوائر الكهربائية (Electrical Circuits)",
    "اللغة الإنكليزية (English)",
    "حقوق الإنسان (Human Rights)"
]

# الجدول الأسبوعي الحقيقي (قابل للتعديل من داخل الموقع)
if "schedule_df" not in st.session_state:
    st.session_state.schedule_df = pd.DataFrame([
        {"اليوم": "السبت", "الوقت": "09:00 - 10:30", "المادة": "حقوق الإنسان والديمقراطية", "الدراسة / النوع": "مسائي - نظري", "القاعة": "قاعة 37 - قديم"},
        {"اليوم": "السبت", "الوقت": "10:30 - 12:00", "المادة": "أساسيات البرمجة", "الدراسة / النوع": "صباحي - نظري", "القاعة": "قاعة 16 - جديد"},
        {"اليوم": "السبت", "الوقت": "12:00 - 13:30", "المادة": "أساسيات البرمجة", "الدراسة / النوع": "صباحي - نظري", "القاعة": "قاعة 16 - جديد"},
        {"اليوم": "السبت", "الوقت": "13:30 - 15:00", "المادة": "حقوق الإنسان والديمقراطية", "الدراسة / النوع": "مسائي - نظري", "القاعة": "حاسوب (1)"},
        {"اليوم": "السبت", "الوقت": "15:00 - 16:30", "المادة": "أساسيات الذكاء الاصطناعي", "الدراسة / النوع": "مسائي - نظري", "القاعة": "حاسوب (1)"},
        {"اليوم": "السبت", "الوقت": "16:30 - 18:00", "المادة": "أساسيات البرمجة", "الدراسة / النوع": "مسائي - نظري", "القاعة": "حاسوب (2)"},
        {"اليوم": "السبت", "الوقت": "18:00 - 19:30", "المادة": "أساسيات البرمجة", "الدراسة / النوع": "مسائي - نظري", "القاعة": "حاسوب (1)"},

        {"اليوم": "الأحد", "الوقت": "09:00 - 10:30", "المادة": "أساسيات الذكاء الاصطناعي", "الدراسة / النوع": "صباحي - نظري", "القاعة": "-"},
        {"اليوم": "الأحد", "الوقت": "10:30 - 12:00", "المادة": "الرياضيات 1", "الدراسة / النوع": "صباحي - نظري", "القاعة": "حاسوب (1)"},
        {"اليوم": "الأحد", "الوقت": "12:00 - 13:30", "المادة": "الرياضيات 1", "الدراسة / النوع": "صباحي - نظري", "القاعة": "حاسوب (1)"},
        {"اليوم": "الأحد", "الوقت": "13:30 - 15:00", "المادة": "الرياضيات 1", "الدراسة / النوع": "مسائي - نظري", "القاعة": "حاسوب (1)"},
        {"اليوم": "الأحد", "الوقت": "15:00 - 16:30", "المادة": "الرياضيات 1", "الدراسة / النوع": "مسائي - نظري", "القاعة": "حاسوب (1)"},

        {"اليوم": "الثلاثاء", "الوقت": "09:00 - 10:30", "المادة": "الرسم الهندسي", "الدراسة / النوع": "صباحي - نظري", "القاعة": "المرسم الهندسي"},
        {"اليوم": "الثلاثاء", "الوقت": "10:30 - 12:00", "المادة": "الرسم الهندسي", "الدراسة / النوع": "صباحي - نظري", "القاعة": "المرسم الهندسي"},
        {"اليوم": "الثلاثاء", "الوقت": "12:00 - 13:30", "المادة": "الرسم الهندسي", "الدراسة / النوع": "مسائي - نظري", "القاعة": "المرسم الهندسي"},
        {"اليوم": "الثلاثاء", "الوقت": "13:30 - 15:00", "المادة": "الرسم الهندسي", "الدراسة / النوع": "مسائي - نظري", "القاعة": "المرسم الهندسي"},

        {"اليوم": "الخميس", "الوقت": "09:00 - 10:30", "المادة": "دوائر كهربائية", "الدراسة / النوع": "صباحي - نظري", "القاعة": "قاعة 55 - قديم"},
        {"اليوم": "الخميس", "الوقت": "10:30 - 12:00", "المادة": "دوائر كهربائية", "الدراسة / النوع": "صباحي - نظري", "القاعة": "قاعة 55 - قديم"},
        {"اليوم": "الخميس", "الوقت": "12:00 - 13:30", "المادة": "اللغة الإنكليزية 1", "الدراسة / النوع": "مسائي - نظري", "القاعة": "مختبر اللغة الإنكليزية"},
        {"اليوم": "الخميس", "الوقت": "13:30 - 15:00", "المادة": "اللغة الإنكليزية 1", "الدراسة / النوع": "صباحي - نظري", "القاعة": "مختبر اللغة الإنكليزية"},
        {"اليوم": "الخميس", "الوقت": "15:00 - 16:30", "المادة": "دوائر كهربائية", "الدراسة / النوع": "مسائي - نظري", "القاعة": "حاسوب (2)"},
        {"اليوم": "الخميس", "الوقت": "16:30 - 18:00", "المادة": "دوائر كهربائية", "الدراسة / النوع": "مسائي - نظري", "القاعة": "قاعة 55 - قديم"},
    ])

st.title("NeuroStudy")
st.write("منصة الدراسة الذكية لطلبة هندسة الذكاء الاصطناعي")

st.sidebar.header("تسجيل الدخول")
role = st.sidebar.radio("اختر الصلاحية:", ["طالب (Student)", "دكتور / مشرف (Professor)"])

if role == "طالب (Student)":
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "منقذ الملازم",
        "تسليم الواجبات",
        "الجدول الأسبوعي",
        "مؤقت الدراسة",
        "Study Circle"
    ])
    
    with tab1:
        st.header("منقذ الملازم الذكي")
        selected_subject = st.selectbox("اختر المادة:", SUBJECTS, key="pdf_subject") 
                # ربط ملزمة أساسيات البرمجة - الجزء الأول
        if selected_subject == "برمجة بايثون (Python Programming)":
            st.markdown("### الملازم المتوفرة للتحميل:")
            try:
                with open("البرمجة p1.pdf", "rb") as pdf_file:
                    st.download_button(
                        label="📥 تحميل ملزمة أساسيات البرمجة - الجزء الأول (23 صفحة)",
                        data=pdf_file,
                        file_name="البرمجة p1.pdf",
                        mime="application/pdf"
                    )
            except FileNotFoundError:
                st.warning("الملف غير موجود، تأكدي من اسم الملف في GitHub.")

        uploaded_file = st.file_uploader(
            f"ارفع ملف الملزمة لمادة {selected_subject} (PDF)",
            type=["pdf"]
        )
        if uploaded_file:
            st.success(f"تم رفع ملزمة ({uploaded_file.name}) ضمن مادة: {selected_subject}")
            
    with tab2:
        st.header("قائمة الواجبات وتسليم الهوم وورك")
        hw_subject = st.selectbox("اختر مادة الواجب:", SUBJECTS, key="hw_subject")
        st.info("واجب برمجة بايثون - موعد التسليم: الأحد القادم")
        hw_file = st.file_uploader(
            f"ارفع صورة أو ملف الحل لمادة {hw_subject}",
            type=["png", "jpg", "pdf"],
            key="hw"
        )
        if hw_file:
            st.success(f"تم إرسال واجب مادة {hw_subject} بنجاح! سيقوم الذكاء الاصطناعي بفحص التشابه واقتراح الدرجة.")
            
    with tab3:
        st.header("الجدول الأسبوعي (قابل للتعديل)")
        st.write("تقدرين تضغطين على أي خانة وتعدلينها مباشرةً أو تضيفين سطر جديد جوة:")
        edited_df = st.data_editor(
            st.session_state.schedule_df,
            num_rows="dynamic",
            use_container_width=True
        )
        st.session_state.schedule_df = edited_df
        
    with tab4:
        st.header("مؤقت الدراسة (Pomodoro)")
        minutes = st.slider("مدة جلسة الدراسة (دقائق):", 15, 90, 50)
        if st.button("ابدأ الجلسة"):
            st.balloons()
            st.success(f"بدأ التحدي! ركزي لمدة {minutes} دقيقة متواصلة.")
            
    with tab5:
        st.header("دائرة الدراسة (Study Circle)")
        st.metric(label="مجموع ساعات دراستك هذا الأسبوع", value="12.5 ساعة", delta="+2.5 ساعة عن الأسبوع الماضي")
        st.progress(0.65)
        st.write("الهدف الأسبوعي: 20 ساعة دراسة (أنجزتِ 65% منه!)")

else:
    st.header("لوحة تحكم الدكتور / المشرف")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("إضافة واجب جديد")
        prof_subject = st.selectbox("اختر المادة:", SUBJECTS, key="prof_subject")
        hw_title = st.text_input("عنوان الواجب:")
        hw_due = st.date_input("موعد التسليم:")
        if st.button("نشر الواجب للطلاب"):
            st.success(f"تم نشر واجب '{hw_title}' لمادة {prof_subject} بنجاح!")
            
    with col2:
        st.subheader("متابعة تسليمات الطلاب")
        st.table({
            "اسم الطالب": ["إيلاف محمد", "أحمد علي"],
            "نسبة التشابه": ["5%", "82%"],
            "الدرجة المقترحة": ["9.5 / 10", "مراجعة مطلوبة"]
        })
