import streamlit as st
import streamlit as st

python_questions = [
    {
        "question": "1) Which loop is used to iterate a specific number of times?",
        "options": ["while", "for", "if"],
        "answer": 1
    },
    {
        "question": "2) Which method converts all characters in a string txt to uppercase?",
        "options": ["big", "upper", "insert"],
        "answer": 1
    },
    {
        "question": "3) To add an element to a set, you use:",
        "options": ["add", "append", "insert"],
        "answer": 0
    },
    {
        "question": "4) What is the difference between a list and a tuple?",
        "options": [
            "both are mutable",
            "list is mutable, tuple is immutable",
            "tuple is mutable, list is immutable"
        ],
        "answer": 1
    },
    {
        "question": "5) How can you repeat the string x = Hi three times?",
        "options": ["x*3", "x+3", "x**3"],
        "answer": 0
    },
    {
        "question": "6) How do you check if an element exists in a set called my_set?",
        "options": ["my_set.find(x)", "my_set.has(x)", "x in my_set"],
        "answer": 2
    },
    {
        "question": "7) Which method removes a specific element from a list?",
        "options": ["list.pop(index)", "list.remove(value)", "Both 1 and 2"],
        "answer": 2
    },
    {
        "question": "8) Which of these data types is immutable?",
        "options": ["list", "set", "tuple"],
        "answer": 2
    },
    {
        "question": "9) How do you add multiple elements to a set at once?",
        "options": ["my_set.add", "my_set.update", "my_set.append"],
        "answer": 1
    },
    {
        "question": "10) What does the len function return?",
        "options": ["number of elements", "data type", "memory size"],
        "answer": 0
    }
]

religious_questions = [
    {
        "question": "1) في أي غزوة جرح النبي ﷺ وكسرت أسنانه؟",
        "options": ["غزوة أحد", "غزوة بدر", "غزوة خيبر"],
        "answer": 0
    },
    {
        "question": "2) من هو أبو الأنبياء؟",
        "options": ["يعقوب", "إبراهيم", "محمد"],
        "answer": 1
    },
    {
        "question": "3) من هو سيف الله المسلول؟",
        "options": ["خالد بن الوليد", "عمر بن الخطاب", "بلال بن رباح"],
        "answer": 0
    },
    {
        "question": "4) من هو النبي الذي عاد إليه بصره؟",
        "options": ["إبراهيم", "إسحاق", "يعقوب"],
        "answer": 2
    },
    {
        "question": "5) من هو النبي الملقب بالذبيح؟",
        "options": ["إسماعيل", "يونس", "يوسف"],
        "answer": 0
    }
]

# -------------------------------
# Streamlit App
# -------------------------------

st.set_page_config(page_title="Questions Game", page_icon="❓")

st.title("🎮 Welcome To Questions Game")

name = st.text_input("Enter your name")

if name:
    st.success(f"أهلاً بك {name}")

    topic = st.radio(
        "Choose the topic:",
        ["Python Questions", "Religious Questions"]
    )

    if topic == "Python Questions":
        questions = python_questions
    else:
        questions = religious_questions

    score = 0

    st.markdown("---")

    for i, q in enumerate(questions):
        st.subheader(q["question"])
        user_answer = st.radio(
            "Choose one:",
            q["options"],
            key=f"q{i}"
        )

        if user_answer == q["options"][q["answer"]]:
            score += 1

        st.markdown("---")

    if st.button("Submit Answers"):
        st.success(f"✅ Your final score is {score}/{len(questions)}")
