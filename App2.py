
import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types
import json

# הגדרות עמוד
st.set_page_config(
    page_title="SEE - עוזר ראייה",
    page_icon="👁️",
    layout="centered"
)

# עיצוב
st.markdown("""
<style>
.stApp {
    background: linear-gradient(160deg, #081827, #102b3b);
    color: white;
    direction: rtl;
}
.block-container {
    max-width: 700px;
    padding-top: 2rem;
}
h1, h2, h3, p, label {
    color: white !important;
    text-align: center;
}
.header {
    text-align: center;
    padding: 15px;
}
.logo {
    font-size: 65px;
}
.subtitle {
    color: #9db8c8 !important;
    font-size: 17px;
}
.panel {
    background: #173449;
    padding: 24px;
    border-radius: 22px;
    border: 1px solid #28536b;
    margin-top: 20px;
    text-align: center;
}
.result {
    background: #102f3d;
    padding: 25px;
    border-radius: 20px;
    border: 1px solid #21b6a8;
    margin-top: 20px;
    direction: rtl;
    text-align: right;
    font-size: 21px;
    line-height: 1.8;
    color: white;
}
.stButton button {
    background: #13a99b;
    color: white;
    border: none;
    border-radius: 16px;
    min-height: 60px;
    width: 100%;
    font-size: 20px;
    font-weight: bold;
}
.stButton button:hover {
    background: #0d897f;
    color: white;
}
.warning {
    background: #3b3020;
    border: 1px solid #a98235;
    padding: 14px;
    border-radius: 14px;
    color: #ffe3a0;
    text-align: center;
    font-size: 14px;
    margin-top: 25px;
}
</style>
""", unsafe_allow_html=True)

# כותרת
st.markdown("""
<div class="header">
    <div class="logo">👁️</div>
    <h1>SEE</h1>
    <p class="subtitle">עוזר הראייה החכם שלך</p>
    <p class="subtitle">מזהים מכשולים. מקבלים התרעות בקול.</p>
</div>
""", unsafe_allow_html=True)

# חיבור ל-Gemini
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=API_KEY)
except Exception:
    st.error("האפליקציה עדיין לא הוגדרה. יש להוסיף מפתח Gemini ב-Secrets.")
    st.stop()

MODEL = "gemini-3.8-flash"

# אזור צילום
st.markdown("""
<div class="panel">
    <h2>📸 בדיקת הסביבה</h2>
    <p>צלם תמונה כדי לבדוק אם נראים מכשולים בסביבה.</p>
</div>
""", unsafe_allow_html=True)

photo = st.camera_input(
    "לחץ כאן כדי לצלם תמונה",
    key="camera"
)

# ניתוח התמונה
if photo is not None:

    st.image(photo, caption="התמונה שצולמה", use_container_width=True)

    if st.button("🔍 בדוק אם יש מכשולים"):

        with st.spinner("SEE בודקת את התמונה..."):

            try:
                image_bytes = photo.getvalue()

                response = client.models.generate_content(
                    model=MODEL,
                    contents=[
                        types.Part.from_bytes(
                            data=image_bytes,
                            mime_type=photo.type or "image/jpeg"
                        ),
                        """

"""
אתה SEE, עוזר ראייה חכם לאנשים עיוורים.

המטרה שלך היא לזהות מכשולים ולתת התרעות קצרות וברורות בעברית.

נתח את התמונה והתייחס לנושאים הבאים:

1. האם יש מכשול במסלול שנראה בתמונה?
2. מה סוג המכשול? למשל כיסא, קופסה, אדם, מדרגות או חפץ אחר.
3. האם נראה מרווח מצד ימין או מצד שמאל של המכשול?
4. האם ניתן לזהות בבירור מעבר אפשרי ליד המכשול?

כללי התשובה:

- אם יש כיסא לפניך ונראה מרווח משמאל, אמור:
"יש כיסא לפניך. נראה שיש מרווח משמאל, אבל צריך לבדוק שהוא פנוי לפני המעבר."

- אם נראה מרווח מימין, אמור:
"יש מכשול לפניך. נראה שיש מרווח מימין, אך בדוק את הדרך לפני שתמשיך."

- אם לא ניתן לזהות מעבר אפשרי, אמור:
"יש מכשול לפניך. עצור ובדוק את הדרך בעזרת אמצעי הניידות שלך."

- אם נראות מדרגות, התרֵע על כך במפורש והמלץ לעצור.
- אם לא זוהה מכשול ברור, אמור:
"לא זיהיתי מכשול ברור בתמונה, אך אין בכך הבטחה שהדרך פנויה."

חשוב מאוד:
- אל תמציא מכשולים או מעברים.
- אל תנחש מרחקים.
- אל תציג מעבר כבטוח בוודאות.
- אל תיתן הוראה חד-משמעית לפנות ימינה או שמאלה.
- אם התמונה מטושטשת או לא ברורה, אמור שאינך בטוח.
- השתמש במשפטים קצרים שמתאימים להקראה קולית.
"""

.
"""
                    ]
                )

                result = response.text

                if not result:
                    result = "לא התקבל תיאור. נסה לצלם שוב."

                st.session_state["see_result"] = result

            except Exception as e:
                st.error("לא הצלחנו לנתח את התמונה.")
                st.caption(str(e))

# הצגת התוצאה והקראה
if "see_result" in st.session_state:

    result = st.session_state["see_result"]

    st.markdown("""
    <div class="result">
        <h2>🔎 התרעת SEE</h2>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        f'<div class="result">{result}</div>',
        unsafe_allow_html=True
    )

    # הקראה בעברית
    speech_text = json.dumps(result, ensure_ascii=False)

    components.html(
        f"""
        <div style="
            direction:rtl;
            text-align:center;
            font-family:Arial;
            padding:10px;
        ">
            <button onclick="speakText()" style="
                background:#13a99b;
                color:white;
                border:none;
                border-radius:15px;
                padding:16px 25px;
                font-size:20px;
                font-weight:bold;
                width:100%;
                cursor:pointer;
            ">
                🔊 השמע את ההתרעה
            </button>
        </div>

        <script>
            const message = {speech_text};

            function speakText() {{
                if (!('speechSynthesis' in window)) {{
                    alert('הדפדפן אינו תומך בהקראה');
                    return;
                }}

                window.speechSynthesis.cancel();

                const speech = new SpeechSynthesisUtterance(message);
                speech.lang = "he-IL";
                speech.rate = 0.9;
                speech.pitch = 1;

                window.speechSynthesis.speak(speech);
            }}

            // ניסיון להקראה אוטומטית
            setTimeout(speakText, 500);
        </script>
        """,
        height=90
    )

# אזהרת בטיחות
st.markdown("""
<div class="warning">
⚠️ SEE היא מערכת ניסיונית המבוססת על תמונה אחת.
אין להסתמך עליה לצורך ניווט עצמאי או החלטה אם הדרך פנויה.
יש להשתמש באמצעי הניידות הרגילים ולהיעזר בהם לבדיקת הדרך.
</div>

<p style="
    color:#7896a8;
    text-align:center;
    margin-top:30px;
">
SEE AI · עוזרים לראות את העולם אחרת
</p>
""", unsafe_allow_html=True)
