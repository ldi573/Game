
import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types
import json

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
    <h1>SEE NAVIGATION</h1>
    <p class="subtitle">עוזר הראייה החכם שלך</p>
    <p class="subtitle">מזהים מכשולים ומקבלים הנחיות קוליות</p>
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
    <p>צלם תמונה כדי לזהות מכשולים ואפשרויות מעבר שנראות לעין.</p>
</div>
""", unsafe_allow_html=True)

photo = st.camera_input(
    "צלם את הסביבה",
    key="camera"
)

if photo is not None:

    st.image(photo, caption="התמונה שצולמה", use_container_width=True)

    if st.button("🧭 נתח את הדרך"):

        with st.spinner("SEE סורקת את הסביבה..."):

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
אתה SEE NAVIGATION, עוזר ראייה קולי.

המטרה:
לזהות מכשולים בתמונה ולתת מידע קצר ושימושי בעברית.

בדוק:
1. האם יש מכשול במסלול הנראה?
2. מהו המכשול?
3. האם נראה מרווח מצד ימין או מצד שמאל?
4. האם התמונה מאפשרת לזהות בבירור את גבולות המעבר?
5. האם יש מדרגות, שפת מדרכה או סכנה אפשרית?

הנחיות לתשובה:
- השתמש במשפטים קצרים מאוד.
- דבר בסגנון של הוראות ניווט קוליות.
- ציין את סוג המכשול ואת הצד שבו הוא נראה.
- אם נראה מרווח, תאר אותו כאפשרות בלבד ולא כהוראה לעבור.
- אל תאמר "פנה שמאלה" או "פנה ימינה" כאילו הכיוון בטוח.
- אם יש מדרגות, אמור לעצור ולהיזהר.
- אם התמונה לא ברורה, אמור שאינך בטוח.
- אל תנחש מרחקים.

דוגמאות:
"עצור. יש כיסא לפניך. נראה מרווח בצד שמאל, אך צריך לבדוק אותו לפני מעבר."

"זהירות. נראות מדרגות לפניך. עצור והיעזר באמצעי הניידות שלך."

"יש קופסה במסלול הנראה. לא ניתן לקבוע מהתמונה אם אפשר לעבור לידה."

"לא זיהיתי מכשול ברור בתמונה. אין בכך הבטחה שהדרך פנויה."

חשוב:
התמונה היא תמונה בודדת ואינה מספקת מידע על תנועה, עומק או מכשולים מחוץ לשדה הראייה.
לעולם אל תבטיח שהמסלול בטוח.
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

# הצגת התוצאה
if "see_result" in st.session_state:

    result = st.session_state["see_result"]

    st.markdown("""
    <div class="result">
        <h2>🧭 הנחיית SEE</h2>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        f'<div class="result">{result}</div>',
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
                🔊 השמע הנחיה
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

            setTimeout(speakText, 500);
        </script>
        """,
        height=90
    )

# אזהרת בטיחות
st.markdown("""
<div class="warning">
⚠️ SEE היא מערכת ניסיונית המבוססת על תמונה בודדת.
אין להשתמש בה להחלטה אם הדרך בטוחה או להכוונת הליכה עצמאית.
יש להמשיך להשתמש באמצעי הניידות הרגילים.
</div>

<p style="
    color:#7896a8;
    text-align:center;
    margin-top:30px;
">
SEE AI · SEE THE WORLD DIFFERENTLY
</p>
""", unsafe_allow_html=True)
