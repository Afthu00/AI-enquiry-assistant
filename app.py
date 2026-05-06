from flask import Flask, render_template, request, jsonify
import pywhatkit
import datetime

app = Flask(__name__)

# -------------------------------
# COURSE DATA
# -------------------------------
courses = {
    "data science": "Fee: ₹50,000 | Duration: 6 months",
    "ai": "Fee: ₹60,000 | Duration: 6 months",
    "web development": "Fee: ₹30,000 | Duration: 4 months"
}

# -------------------------------
# USER STATES
# -------------------------------
user_states = {}

# -------------------------------
# HOME PAGE
# -------------------------------
@app.route("/")
def home():
    return render_template("index.html")

# -------------------------------
# CHAT ROUTE
# -------------------------------
@app.route("/chat", methods=["POST"])
def chat():

    user_msg = request.json.get("message", "").strip()
    user_msg_lower = user_msg.lower()

    # Simulated single user
    user_id = "default_user"

    print("User:", user_msg)

    # -------------------------------
    # STEP 1 — CAPTURE NAME
    # -------------------------------
    if user_states.get(user_id) == "awaiting_name":

        user_states[user_id] = {
            "name": user_msg,
            "step": "awaiting_phone"
        }

        return jsonify({
            "reply": "Please enter your WhatsApp number with country code.\nExample: +919876543210"
        })

    # -------------------------------
    # STEP 2 — CAPTURE PHONE
    # -------------------------------
    if isinstance(user_states.get(user_id), dict):

        state = user_states[user_id]

        if state.get("step") == "awaiting_phone":

            name = state["name"]
            phone = user_msg

            try:

                message = f"""
Hello {name} 👋

Thank you for your interest in our courses 🎓

Our admission team will contact you shortly.

Regards,
AI Enquiry Assistant
"""

                # Schedule WhatsApp message
                now = datetime.datetime.now()

                hour = now.hour
                minute = now.minute + 2

                pywhatkit.sendwhatmsg(
                    phone,
                    message,
                    hour,
                    minute
                )

                user_states.pop(user_id)

                return jsonify({
                    "reply": f"Thank you {name}! A WhatsApp follow-up message has been scheduled successfully."
                })

            except Exception as e:

                print("WhatsApp Error:", e)

                return jsonify({
                    "reply": "WhatsApp follow-up failed. Please check the phone number."
                })

    # -------------------------------
    # SPECIFIC COURSE QUERY
    # -------------------------------
    for course in courses:

        if course in user_msg_lower:

            return jsonify({
                "reply": f"{course.title()} details:\n{courses[course]}\n\nReply YES to enroll."
            })

    # -------------------------------
    # GENERIC COURSE QUERY
    # -------------------------------
    if any(word in user_msg_lower for word in [
        "courses",
        "course details",
        "what courses",
        "offer"
    ]):

        reply = "We offer the following courses:\n\n"

        for course, details in courses.items():
            reply += f"{course.title()} → {details}\n"

        return jsonify({
            "reply": reply
        })

    # -------------------------------
    # ENROLLMENT FLOW
    # -------------------------------
    if any(word in user_msg_lower for word in [
        "join",
        "enroll",
        "admission",
        "yes"
    ]):

        user_states[user_id] = "awaiting_name"

        return jsonify({
            "reply": "Great! Please enter your name."
        })

    # -------------------------------
    # DEFAULT RESPONSE
    # -------------------------------
    return jsonify({
        "reply": "Please ask about available courses or enrollment."
    })

# -------------------------------
# RUN APP
# -------------------------------
if __name__ == "__main__":

    print("SERVER STARTED")

    app.run(debug=True)