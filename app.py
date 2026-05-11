import streamlit as st
import time

# Importing our custom AI modules
from ai.quiz_generator import generate_quiz
from ai.grader import grade_student_answer
from ai.study_plan import generate_study_plan
from ai.lesson_prep import prepare_lesson
from rag.rag_query import get_answer

# --- Page Configuration ---
st.set_page_config(page_title="EduAI - Intelligent Learning System", layout="wide", page_icon="🎓")

# --- Custom CSS for Layout ---
st.markdown("""
    <style>
        body { direction: RTL; text-align: right; }
        .stButton>button { width: 100%; border-radius: 10px; background-color: #1E3A8A; color: white; }
        .stTextInput>div>div>input { text-align: right; }
        .stTextArea>div>div>textarea { text-align: right; }
        .report-box { padding: 20px; border-radius: 10px; background-color: #f0f2f6; border-right: 5px solid #1E3A8A; }
    </style>
""", unsafe_allow_html=True)

# --- Sidebar Navigation ---
st.sidebar.title("🚀 نظام EduAI الذكي")
st.sidebar.markdown("---")
app_mode = st.sidebar.radio("اختر الدور:", ["👨‍🏫 لوحة المعلم", "🎓 بوابة الطالب"])

# ==========================================
#              TEACHER DASHBOARD
# ==========================================
if app_mode == "👨‍🏫 لوحة المعلم":
    st.title("👨‍🏫 لوحة المعلم الذكية")
    tab1, tab2, tab3 = st.tabs(["📚 تحضير الدروس", "📝 إنشاء الاختبارات", "📊 تقارير الأداء"])
    
    with tab1:
        st.subheader("تحضير المادة العلمية للشرح")
        topic = st.text_input("موضوع الحصة القادمة:")
        if st.button("✨ تحضير الدرس"):
            with st.spinner("جاري استخراج البيانات وتحضير المادة..."):
                prep = prepare_lesson(topic)
                st.markdown(prep)

    with tab2:
        st.subheader("إنشاء كويز أو أسايمنت للطلاب")
        q_topic = st.text_input("موضوع الاختبار:")
        num_q = st.slider("عدد الأسئلة", 1, 5, 3)
        if st.button("🛠️ إنشاء الاختبار"):
            with st.spinner("جاري صياغة الأسئلة من المنهج..."):
                quiz = generate_quiz(q_topic, num_questions=num_q)
                st.session_state['current_quiz'] = quiz # حفظ الكويز عشان الطالب يشوفه
                st.success("تم إنشاء الاختبار ونشره للطلاب!")
                st.markdown(quiz)

    with tab3:
        st.subheader("تقارير أداء الطلاب المستلمة")
        # Sample static data to simulate system reports
        st.info("التقارير التالية تم توليدها بناءً على تسليمات الطلاب:")
        if st.button("🔄 تحديث التقارير"):
            report = generate_study_plan("أحمد محمد", "الذكاء الاصطناعي", "ضعف في فهم الأخلاقيات")
            st.markdown(f"<div class='report-box'>{report}</div>", unsafe_allow_html=True)

# ==========================================
#              STUDENT PORTAL
# ==========================================
else:
    st.title("🎓 بوابة الطالب المساعدة")
    tab1, tab2, tab3, tab4 = st.tabs(["✍️ حل الكويز", "📅 جدولي الدراسي", "💬 الشات بوت التعليمي", "💯 تصحيح الواجبات"])

    with tab1:
        st.subheader("الاختبارات المتاحة")
        if 'current_quiz' in st.session_state:
            st.markdown(st.session_state['current_quiz'])
            st.divider()
            ans = st.text_area("اكتب إجاباتك هنا (مثلاً: 1-أ، 2-ب... أو إجابة مقالية):")
            if st.button("✅ تسليم الاختبار"):
                with st.spinner("جاري التصحيح..."):
                    # هنا بنستخدم الـ grader لتصحيح إجابة الطالب
                    result = grade_student_answer("General Quiz Assessment", ans)
                    st.markdown("### 📊 نتيجتك وتقييمك:")
                    st.markdown(result)
        else:
            st.info("لا توجد اختبارات منشورة حالياً من قبل المعلم.")

    with tab2:
        st.subheader("خطة المذاكرة المقترحة")
        subject = st.text_input("المادة التي تريد تنظيمها:")
        if st.button("🗓️ إنشاء الجدول"):
            with st.spinner("جاري تنظيم الوقت بناءً على المنهج..."):
                plan = generate_study_plan("الطالب", subject, "مراجعة عامة")
                st.markdown(plan)

    with tab3:
        st.subheader("🤖 شات بوت المنهج الذكي")
        st.caption("اسألني أي سؤال في المنهج وسأجيبك فوراً.")
        user_q = st.text_input("سؤالك:")
        if st.button("إرسال"):
            with st.spinner("جاري البحث في الكتب المدرسية..."):
                answer = get_answer(user_q)
                st.chat_message("assistant").write(answer)

    with tab4:
        st.subheader("صحح واجبك بنفسك")
        q_text = st.text_input("نص السؤال:")
        a_text = st.text_area("إجابتك المقترحة:")
        if st.button("🔍 تصحيح"):
            with st.spinner("جاري التحقق..."):
                grading = grade_student_answer(q_text, a_text)
                st.markdown(grading)