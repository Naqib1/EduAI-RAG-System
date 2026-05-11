# EduAI: Intelligent Educational System (RAG-Powered) 🎓🚀

**EduAI** هو منصة تعليمية متطورة تعتمد على تقنيات الذكاء الاصطناعي التوليدي، مصممة لتمكين المعلمين والطلاب من خلال نظام متكامل. يعتمد النظام على تقنية **Retrieval-Augmented Generation (RAG)** لضمان تقديم إجابات دقيقة ومستمدة حصرياً من المناهج الدراسية الرسمية، مما يحد من ظاهرة "الهلوسة" في نماذج اللغة الكبيرة.

---

## 🏗️ Project Architecture (معمارية النظام)

يعتمد المشروع على بنية **Modular RAG Architecture**، وتتكون من أربع طبقات رئيسية:

1.  **Data Ingestion Layer:** سحب البيانات من المناهج (PDFs/Web) وتحويلها إلى نصوص برمجية.
2.  **Indexing Layer (Vector DB):** تقسيم النصوص إلى Chunks وتحويلها إلى Embeddings باستخدام `HuggingFace` وتخزينها في `ChromaDB`.
3.  **Retrieval & Reasoning Layer:** عند استقبال سؤال، يقوم النظام بالبحث عن أكثر النصوص صلة في قاعدة البيانات، ثم إرسالها مع السؤال إلى نموذج **Llama 3.3 (70B)** عبر **Groq API**.
4.  **Presentation Layer (UI):** واجهة مستخدم تفاعلية مبنية بـ **Streamlit** توفر بوابتين (المعلم والطالب).

---

## 📁 Directory Structure (هيكل المشروع)

```text
edu-ai-project/
├── .env                    # مفاتيح الربط (API Keys)
├── .venv/                  # البيئة الوهمية للمشروع
├── app.py                  # ملف تشغيل واجهة المستخدم (Main Entry Point)
├── requirements.txt        # مكتبات المشروع وإصداراتها
├── README.md               # توثيق المشروع
│
├── ai/                     # منطق الذكاء الاصطناعي (AI Modules)
│   ├── llm_client.py       # إعدادات الاتصال بـ Groq و Llama
│   ├── grader.py           # نظام التصحيح التلقائي
│   ├── quiz_generator.py   # مولد الاختبارات الذكي
│   ├── study_plan.py       # مولد الخطط الدراسية والتقارير
│   └── lesson_prep.py      # أداة تحضير الدروس للمعلم
│
├── rag/                    # نظام استرجاع المعلومات (RAG Engine)
│   ├── indexer.py          # تكوين قاعدة البيانات الاتجاهية (Vector Store)
│   ├── rag_query.py        # محرك البحث والإجابة داخل المنهج
│   └── vector_store/       # قاعدة بيانات ChromaDB (بعد التوليد)
│
└── data/                   # المناهج والملفات المصدرية (PDFs)

🌟 Key Features (المميزات الرئيسية)
👨‍🏫 لوحة المعلم (Teacher Dashboard)
تحضير الدروس (Lesson Prep): توليد مادة علمية، أهداف دراسية، وملخصات من المنهج بضغطة زر.

إنشاء الاختبارات (Quiz Generator): إنشاء كويزات MCQs أو مقالية متوافقة تماماً مع محتوى الدرس.

تقارير الأداء: استلام تحليلات دقيقة عن نقاط ضعف الطلاب وخطط علاجية موجهة.

🎓 بوابة الطالب (Student Portal)
المساعد الذكي (RAG Chatbot): شات بوت يجيب على أسئلة الطالب من داخل الكتب الدراسية فقط.

التصحيح الفوري (Auto-Grader): تقييم إجابات الطالب وإعطاؤه درجة وتغذية راجعة فورية.

الجدول الدراسي الشخصي: توليد خطة مذاكرة يومية بناءً على المادة والمستوى الحالي.

🛠️ Tech Stack (التقنيات المستخدمة)
Language: Python 3.11+

LLM: Llama-3.3-70b (via Groq Cloud)

Orchestration: LangChain

Vector Database: ChromaDB

Embedding Model: sentence-transformers (all-MiniLM-L6-v2)

Interface: Streamlit

Package Manager: uv

🚀 How to Run (طريقة التشغيل)
تفعيل البيئة الوهمية:

Bash
source .venv/Scripts/activate
تثبيت المكتبات:

Bash
uv sync
إعداد مفتاح API:
قم بإنشاء ملف .env وأضف مفتاح Groq الخاص بك:

مقتطف الرمز
GROQ_API_KEY=your_api_key_here
تشغيل المنصة:

Bash
uv run streamlit run app.py
Developed with ❤️ as part of DEPI - Data Analyst Track
Engineer: Mostafa Kamal (Al-Naqib)


---

### ملاحظة لك يا مصطفى:
الملف ده بيغطي كل جوانب المشروع (Technical & Functional). لو هترفع المشروع على **GitHub**، الملف ده هيظهر كواجهة احترافية جداً لأي حد يشوف الـ Profile بتاعك. 

بالتوفيق يا بطل في الـ Presentation بكرا! 🚀🏆