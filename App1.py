
import streamlit as st
from google import genai
from google.genai import types

# =========================
# הגדרות
# =========================

st.set_page_config(
    page_title="SEE - עוזר ראייה",
    page_icon="👁️",
    layout="centered"
)

# =========================
# עיצוב
# =========================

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
    text-align: center;
    color: white !important;
}

.header {
    text-align: center;
    padding: 20px;
}

.logo {
    font-size: 65px;
    margin-bottom: 0px;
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
    font-size: 20px;
    line-height: 1.8;
}

.stButton button {
    background: #13a99b;
    color: white;
    border: none;
    border-radius: 16px;
    height: 60px;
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

# =========================
# כותרת
# =========================

st.markdown("""
<div class="header">
    <div class="logo">👁️</div>
    <h1>SEE</h1>
    <p class="subtitle">עוזר הראייה החכם שלך</p>
    <p class="subtitle">העולם סביבך. במילים שלך.</p>
</div>
""", unsafe_allow_html=True)

# =========================
# התחברות ל-GEMINI
# =========================

try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=API_KEY)
except Exception:
    st.error("האפליקציה עדיין לא הוגדרה. יש להוסיף מפתח Gemini ב-Secrets.")
    st.stop()

MODEL = "gemini-3.8-flash"

# =========================
# אזור צילום
# =========================

st.markdown("""
<div class="panel">
    <h2>📸 מה נמצא סביבך?</h2>
    <p>צלם תמונה כדי שהבינה המלאכותית תוכל לתאר לך את הסביבה.</p>
</div>
""", unsafe_allow_html=True)

photo = st.camera_input(
    "לחץ כאן כדי לצלם תמונה",
    key="camera",
    resolution="720p"
)

# =========================
# הצגת תמונה
# =========================

if photo is not None:

    st.image(
        photo,
        caption="התמונה שצילמת",
        use_container_width=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # =====================
    # כפתור ניתוח
    # =====================

    if st.button("🔍  נתח את הסביבה"):

        with st.spinner("SEE בודקת מה נמצא סביבך..."):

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
                        אתה עוזר ראייה חכם לאדם עיוור.

                        תאר בעברית ברורה, קצרה ומדויקת
                        את הסביבה שמופיעה בתמונה.

                        התייחס לנושאים הבאים:

                        1. מה נמצא מול המשתמש?
                        2. האם נראית דלת?
                        3. האם נראים מכשולים?
                        4. האם נראית מדרכה?
                        5. האם יש אנשים או חפצים?
                        6. האם יש משהו חשוב שהמשתמש צריך לדעת?

                        הנחיות חשובות:

                        - אל תנחש מרחקים.
                        - אל תמציא פרטים.
                        - אם אינך בטוח, תגיד זאת.
                        - תן עדיפות למכשולים ולמידע חשוב.
                        - השתמש במשפטים קצרים.
                        - אל תבטיח שהדרך פנויה או בטוחה.
                        - הבהר שהתיאור מבוסס על תמונה אחת.
                        """
                    ]
                )

                result = response.text

                if not result:
                    st.error("לא התקבל תיאור. נסה שוב.")
                else:
                    st.markdown("""
                    <div class="result">
                        <h2>🔎 מה SEE רואה?</h2>
                    </div>
                    """, unsafe_allow_html=True)

                    st.markdown(
                        f"""
                        <div class="result">
                            {result}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.success("הניתוח הסתיים!")

            except Exception as e:
                st.error("לא הצלחנו לנתח את התמונה.")
                st.caption(str(e))

# =========================
# הודעת בטיחות
# =========================

st.markdown("""
<div class="warning">
    ⚠️ SEE היא מערכת ניסיונית.
    אין להסתמך על תיאור מתמונה לצורך ניווט עצמאי
    או להחלטה אם הדרך בטוחה.
</div>
""", unsafe_allow_html=True)

st.markdown("""
<p style="color:#7896a8; text-align:center; margin-top:30px;">
    SEE AI · עוזרים לראות את העולם אחרת
</p>
""", unsafe_allow_html=True)
