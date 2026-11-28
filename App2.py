
import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types
import json
import html

st.set_page_config(
    page_title="SEE Navigation",
    page_icon="👁️",
    layout="centered"
)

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
    font-size: 23px;
    line-height: 1.7;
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
.test-label {
    background: #4a351c;
    border: 1px solid #c58b35;
    padding: 12px;
    border-radius: 12px;
    color: #ffe3a0;
    text-align: center;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# כותרת
st.markdown("""
<div class="header">
    <div class="logo">👁️</div>
    <h1>SEE NAVIGATION</h1>
    <p class="subtitle">עוזר ראייה חכם</p>
    <p class="subtitle">זיהוי מכשולים והנחיות קוליות</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="test-label">
    🧪 מצב ניסוי בלבד – הוראות הכיוון אינן מיועדות לניווט אמיתי
</div>
""", unsafe_allow_html=True)

# חיבור ל-Gemini
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=API_KEY)
except Exception:
    st.error("יש להוסיף מפתח Gemini ב-Secrets.")
    st.stop()

MODEL = "gemini-3.8-flash"

# צילום
st.markdown("""
<div class="panel">
    <h2>📸 סריקת הסביבה</h2>
    <p>צלם תמונה מבוקרת כדי לבדוק את זיהוי המכשולים והכיוונים.</p>
</div>
""", unsafe_allow_html=True)

photo = st.camera_input(
    "צלם את הסביבה",
    key="camera"
)

if photo is not None:

    st.image(
        photo,
        caption="התמונה שצולמה",
        use_container_width=True
    )

    if st.button("🧭 נתח את הדרך"):

        with st.spinner("SEE מנתחת את התמונה..."):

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
אתה SEE NAVIGATION במצב ניסוי.

המטרה היא לבדוק האם ניתן לזהות מכשולים ולבחור כיוון אפשרי בתמונה.

נתח:
1. האם יש מכשול במסלול?
2. מהו המכשול?
3. האם נראה מרווח מצד ימין?
4. האם נראה מרווח מצד שמאל?
5. האם יש מכשול נוסף באחד הצדדים?

החזר הוראה קצרה בסגנון Waze, לצורך ניסוי בתמונות בלבד.

דוגמאות:
"יש אופני כושר לפניך. פנה שמאלה."
"יש כיסא לפניך. פנה ימינה."
"עצור! יש מדרגות לפניך."
"יש מכשול לפניך. אין כיוון מעבר ברור."
"לא זוהה מכשול ברור בתמונה."

כללים:
- בחר שמאלה רק אם נראה מרווח בצד שמאל ואין בו מכשול גלוי.
- בחר ימינה רק אם נראה מרווח בצד ימין ואין בו מכשול גלוי.
- אם שני הצדדים נראים חסומים או לא ברורים, אמור לעצור.
- אם יש מדרגות או סכנה משמעותית, התרֵע עליהן.
- אל תמציא מכשולים או מעברים.
- אל תנחש מרחקים.
- אל תוסיף תיאורים ארוכים.
- החזר משפט אחד או שניים בלבד.
- אם אינך בטוח, אמור זאת.

חשוב:
ההוראה היא הצעת כיוון ניסיונית המבוססת על תמונה בודדת בלבד.
אין אפשרות לוודא באמצעות התמונה שהמסלול אכן פנוי או בטוח.
"""
                    ]
                )

                result = response.text

                if not result:
                    result = "לא התקבלה תשובה. נסה לצלם שוב."

                st.session_state["see_result"] = result

            except Exception as e:
                st.error("לא הצלחנו לנתח את התמונה.")
                st.caption(str(e))

# הצגת תוצאה
if "see_result" in st.session_state:

    result = st.session_state["see_result"]

    st.markdown("""
    <div class="result">
        <h2>🧭 הוראת SEE</h2>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        f'<div class="result">{html.escape(result)}</div>',
        unsafe_allow_html=True
    )

    # הקראה קולית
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
            ">
                🔊 השמע הוראה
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
                speech.rate = 0.95;
                speech.pitch = 1;

                window.speechSynthesis.speak(speech);
            }}

            setTimeout(speakText, 500);
        </script>
        """,
        height=90
    )

# אזהרת בטיחות
st.markdown("""
<div class="warning">
🧪 מצב ניסוי בלבד. הוראות פנייה נוצרות מתוך תמונה בודדת ואינן מאמתות שהמעבר פנוי.
אין להשתמש בהן להליכה או לניווט עצמאי.
</div>

<p style="
    color:#7896a8;
    text-align:center;
    margin-top:30px;
">
SEE AI · SEE THE WORLD DIFFERENTLY
</p>
""", unsafe_allow_html=True)
