import streamlit as st

st.set_page_config(page_title="NeuroStudy", page_icon="🎀", layout="wide")

# اختيار الثيم
theme = st.sidebar.selectbox(
    "🎨 اختر لون المنصة (Theme):",
    ["Baby Pink (وردي)", "Baby Blue (أزرق)", "Dark Mode (ليلي)"]
)

if theme == "Baby Pink (وردي)":
    bg, primary, text, heading = "#FFF5F7", "#F4A6B8", "#4A3038", "#B85D75"
elif theme == "Baby Blue (أزرق)":
    bg, primary, text, heading = "#F0F8FF", "#89CFF0", "#1E3A5F", "#2B6CB0"
else:
    bg, primary, text, heading = "#1E1E2E", "#BB86FC", "#F5F5F5", "#E0B0FF"

st.markdown(f"""
    <style>
    .stApp {{ background-color: {bg}; color: {text}; }}
    .stButton>button {{
        background-color: {primary};
        color: white;
        border-radius: 12px;
        border: none;
        font-weight: bold;
    }}
    h1, h2, h3 {{ color: {heading}; }}
    </style>
""", unsafe_allow_html=True)

st.title("🎀 NeuroStudy")
st.write("منصة الدراسة الذكية لطلبة هندسة الذكاء الاصطناعي")

st.sidebar.header("تسجيل الدخول")
role = st.sidebar.radio("اختر الصلاحية:", ["طالب (Student)", "دكتور / مشرف (Professor)"])

if role == "طالب (Student)":
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📚 منقذ الملازم",
        "📝 تسليم الواجبات",
        "📅 الجدول الأسبوعي",
        "⏱️ مؤقت الدراسة",
        "⭕ Study Circle"
    ])
    
    with tab1:
        st.header("منقذ الملازم الذكي")
        uploaded_file = st.file_uploader("ارفع ملف الملزمة (PDF)", type=["pdf"])
        if uploaded_file:
            st.success("تم رفع الملف بنجاح! (قريباً سيتم ربط Gemini API للتلخيص وعمل Quiz)")
            
    with tab2:
        st.header("قائمة الواجبات وتسليم الهوم وورك")
        st.info("📌 واجب برمجة بايثون - موعد التسليم: الأحد القادم")
        hw_file = st.file_uploader("ارفع صورة أو ملف الحل للتصحيح التلقائي", type=["png", "jpg", "pdf"], key="hw")
        if hw_file:
            st.success("تم إرسال الواجب! سيقوم الذكاء الاصطناعي بفحص التشابه واقتراح الدرجة.")
            
    with tab3:
        st.header("الجدول الأسبوعي")
        st.table({
            "اليوم": ["الأحد", "الإثنين", "الثلاثاء"],
            "المادة": ["أساسيات الذكاء الاصطناعي", "برمجة بايثون", "الرياضيات 1"],
            "الوقت": ["8:30 ص", "10:30 ص", "9:00 ص"]
        })
        
    with tab4:
        st.header("مؤقت الدراسة (Pomodoro)")
        minutes = st.slider("مدة جلسة الدراسة (دقائق):", 15, 60, 25)
        if st.button("ابدأ الجلسة"):
            st.balloons()
            st.write(f"بدأ التحدي! ركزي لمدة {minutes} دقيقة 🎀")
            
    with tab5:
        st.header("⭕ دائرة الدراسة (Study Circle)")
        st.metric(label="مجموع ساعات دراستك هذا الأسبوع", value="12.5 ساعة", delta="+2.5 ساعة عن الأسبوع الماضي")
        st.progress(0.65)
        st.write("الهدف الأسبوعي: 20 ساعة دراسة (أنجزتِ 65% منه!)")

else:
    st.header("لوحة تحكم الدكتور / المشرف")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("إضافة واجب جديد")
        hw_title = st.text_input("عنوان الواجب:")
        hw_due = st.date_input("موعد التسليم:")
        if st.button("نشر الواجب للطلاب"):
            st.success(f"تم نشر واجب '{hw_title}' بنجاح!")
            
    with col2:
        st.subheader("متابعة تسليمات الطلاب")
        st.table({
            "اسم الطالب": ["إيلاف محمد", "أحمد علي"],
            "نسبة التشابه": ["5%", "82% ⚠️"],
            "الدرجة المقترحة": ["9.5 / 10", "مراجعة مطلوبة"]
        })
