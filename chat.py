import streamlit as st
import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime
import pytz
from streamlit_autorefresh import st_autorefresh

# Auto-refresh every 2 seconds
st_autorefresh(interval=2000, key="chat-refresh")

# Initialize Firebase
if not firebase_admin._apps:
    cred = credentials.Certificate("serviceAccountKey.json")
    firebase_admin.initialize_app(cred)

db = firestore.client()
messages_ref = db.collection("chat")

# UI
st.title("🧑‍🏫 Classroom Chat App")
username = st.text_input("Enter your name")

# Input inside a form to avoid repeated sending
with st.form("chat_form"):
    msg = st.text_input("Type your message")
    send = st.form_submit_button("Send")

    if send and username and msg:
        now = datetime.now(pytz.timezone("Asia/Jerusalem"))
        messages_ref.add({
            "name": username,
            "message": msg,
            "timestamp": now
        })
        st.success("Message sent!")

# Show only last 5 messages
st.subheader("Messages:")
msgs = list(messages_ref.order_by("timestamp", direction=firestore.Query.ASCENDING).stream())
for m in msgs[-5:]:
    data = m.to_dict()
    time_str = data['timestamp'].strftime("%H:%M:%S")
    st.markdown(f"**{data['name']}** ({time_str}): {data['message']}")
