import streamlit as st
import pickle

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Email Spam Detection",
    page_icon="📧",
    layout="centered"
)

# -----------------------------
# Load Model
# -----------------------------
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("📌 About")
st.sidebar.info(
"""
**Project:** Email Spam Detection

**Algorithm:** Logistic Regression

**Language:** Python

**Framework:** Streamlit
"""
)

st.sidebar.success("Model Loaded Successfully")

# -----------------------------
# Main Title
# -----------------------------
st.markdown(
"""
<h1 style='text-align:center;color:#0E76A8;'>
📧 Email Spam Detection System
</h1>
""",
unsafe_allow_html=True
)

st.write("---")

st.markdown(
"""
### Enter an Email or SMS Message
"""
)

message = st.text_area(
    "",
    height=180,
    placeholder="Type your email or SMS message here..."
)

col1, col2 = st.columns(2)

with col1:
    predict = st.button("🔍 Predict")

with col2:
    clear = st.button("🗑 Clear")

# -----------------------------
# Prediction
# -----------------------------
if predict:

    if message.strip() == "":
        st.warning("⚠ Please enter a message.")

    else:

        vector = vectorizer.transform([message])

        prediction = model.predict(vector)[0]

        st.write("---")

        st.subheader("Prediction Result")

        if prediction == 1:

            st.error("🚫 SPAM MESSAGE")

            st.markdown(
            """
            <div style="
            background-color:#ffcccc;
            padding:15px;
            border-radius:10px;
            font-size:20px;
            text-align:center;
            color:red;">
            This message appears to be <b>SPAM</b>.<br>
            Avoid clicking unknown links.
            </div>
            """,
            unsafe_allow_html=True
            )

        else:

            st.success("✅ HAM (SAFE MESSAGE)")

            st.markdown(
            """
            <div style="
            background-color:#ccffcc;
            padding:15px;
            border-radius:10px;
            font-size:20px;
            text-align:center;
            color:green;">
            This message is <b>SAFE</b>.
            </div>
            """,
            unsafe_allow_html=True
            )

        st.write("---")

        st.subheader("Entered Message")

        st.info(message)

# -----------------------------
# Footer
# -----------------------------
st.write("---")

st.markdown(
"""
<center>
Developed using ❤️ Python, Scikit-learn & Streamlit
</center>
""",
unsafe_allow_html=True
)