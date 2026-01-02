import streamlit as st
import joblib
import tempfile
from pose.pose_analysis import analyze_pose

model = joblib.load("model/model.pkl")
le = joblib.load("model/label_encoder.pkl")

st.set_page_config(page_title="Basketball Talent Finder", layout="centered")

st.title("🏀 سیستم استعداد‌یابی بسکتبال")

age = st.number_input("سن", 10, 40)
height = st.number_input("قد (cm)", 140, 220)
weight = st.number_input("وزن (kg)", 40, 140)

uploaded = st.file_uploader("آپلود عکس (اختیاری)", type=["jpg","png","jpeg"])

if st.button("تحلیل"):
    pred = model.predict([[age, height, weight]])
    position = le.inverse_transform(pred)[0]

    if uploaded:
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(uploaded.read())
            pose = analyze_pose(tmp.name)
            if pose:
                st.info("Pose Detection اعمال شد")

    st.success(f"🔍 پوزیشن پیشنهادی: **{position}**")
