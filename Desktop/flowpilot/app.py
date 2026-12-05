
import streamlit as st
from datetime import datetime
import smtplib
from email.message import EmailMessage
def send_email(receiver, subject, body):

    try:
        msg = EmailMessage()

        msg["Subject"] = subject
        msg["From"] = st.secrets["email"]["sender"]
        msg["To"] = receiver

        msg.set_content(body)

        with smtplib.SMTP_SSL(
            "smtp.gmail.com", 465
        ) as server:

            server.login(
                st.secrets["email"]["sender"],
                st.secrets["email"]["password"]
            )

            server.send_message(msg)

        return True

    except Exception as e:
        st.error(f"Email sending failed: {e}")
        return False

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="FlowPilot | Workflow Automation",
    page_icon="⚡",
    layout="wide"
)

# ---------------- DEMO LOGIN ----------------


DEMO_USERS = {
    "student": {
        "password": "student123",
        "role": "Student",
        "email": "ayushn.cs26@bmsce.ac.in"
    },
    "faculty": {
        "password": "faculty123",
        "role": "Faculty",
        "email": "bathinidheeraj08@gmail.com"
    },
    "hod": {
        "password": "hod123",
        "role": "HOD",
        "email": "bathinidheeraj22@gmail.com"
    },
    "approver": {
        "password": "approver123",
        "role": "Final Approver",
        "email": "ppcvineeth@gmail.com"
    },

    "admin": 
    {
        "password": "admin123",
        "role": "Admin",
        "email": "ayushnagaraj2407@gmail.com"
    }
}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_user" not in st.session_state:
    st.session_state.current_user = ""

if "user_role" not in st.session_state:
    st.session_state.user_role = ""

if not st.session_state.logged_in:

    st.title("⚡ FlowPilot")
    st.subheader("Login to your account")
    st.write("Sign in using one of the demo accounts.")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_button = st.form_submit_button("Login")

    if login_button:
        if (
            username in DEMO_USERS
            and password == DEMO_USERS[username]["password"]
        ):
            st.session_state.logged_in = True
            st.session_state.current_user = username
            st.session_state.user_role = DEMO_USERS[username]["role"]
            st.rerun()
        else:
            st.error("Incorrect username or password.")

    st.stop()

# ---------------- END DEMO LOGIN ----------------


# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0b1020, #111827);
    color: #f8fafc;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #293449;
}

h1, h2, h3 {
    color: #f8fafc !important;
}

p, label {
    color: #cbd5e1;
}

[data-testid="stMetric"] {
    background: #1e293b;
    border: 1px solid #334155;
    padding: 20px;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #a78bfa;
}

div.stButton > button {
    border-radius: 9px;
    font-weight: 600;
    border: 1px solid #6366f1;
}

div.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
}

div[data-testid="stForm"] {
    background: #1e293b;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #334155;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #334155;
    border-radius: 14px;
}

.stProgress > div > div > div > div {
    background-color: #8b5cf6;
}
[data-testid="stMetric"] {
    background-color: #24334c !important;
    padding: 25px !important;
    border-radius: 15px !important;
    border: 1px solid #6366f1 !important;
}
</style>
""", unsafe_allow_html=True)


# ---------------- SESSION DATA ----------------

if "requests" not in st.session_state:
    st.session_state.requests = []

if "generated" not in st.session_state:
    st.session_state.generated = False


# ---------------- SIDEBAR ----------------

st.sidebar.markdown("# ⚡ FlowPilot")
st.sidebar.caption("AI Workflow Automation")
st.sidebar.divider()

role = st.session_state.user_role

if role == "Student":
    pages = ["Create Workflow"]

elif role == "Admin":
    pages = [
        "Admin Analytics",
        "Approval Dashboard"
    ]

else:
    pages = ["Approval Dashboard"]

page = st.sidebar.radio(
    "NAVIGATION",
    pages
)

st.sidebar.divider()
st.sidebar.caption("Smart approvals. Faster decisions.")
st.sidebar.divider()

st.sidebar.write("👤 Logged in as:")
st.sidebar.success(
    f"{st.session_state.current_user} "
    f"({st.session_state.user_role})"
)

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.session_state.current_user = ""
    st.session_state.user_role = ""
    st.rerun()


# ---------------- EMAIL TEST ----------------

if st.session_state.user_role == "Student":

    with st.expander("📧 Test Email Notifications"):

        receiver_email = st.text_input(
            "Enter your email address"
        )

        if st.button("Send Test Email"):

            if receiver_email.strip():

                success = send_email(
                    receiver_email,
                    "FlowPilot Email Test",
                    "Congratulations! Your FlowPilot email notifications are working."
                )

                if success:
                    st.success("Test email sent successfully!")

            else:
                st.warning("Please enter an email address.")

# ---------------- HEADER ----------------

st.markdown("# ⚡ FlowPilot")
st.caption("AI-powered workflow automation platform")
st.divider()


# ---------------- ADMIN ANALYTICS DASHBOARD ----------------

if page == "Admin Analytics":

    st.header("👑 Admin Analytics Dashboard")
    st.caption("Complete overview of FlowPilot workflow activities.")

    requests = st.session_state.requests

    total = len(requests)

    pending = sum(
        1 for r in requests
        if r["status"].startswith("Pending")
    )

    approved = sum(
        1 for r in requests
        if r["status"] == "Approved"
    )

    rejected = sum(
        1 for r in requests
        if r["status"] == "Rejected"
    )

    total_budget = sum(
        r["budget"] for r in requests
    )

    # TOP ANALYTICS CARDS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📋 Total Requests", total)
    col2.metric("⏳ Pending", pending)
    col3.metric("✅ Approved", approved)
    col4.metric("❌ Rejected", rejected)

    st.divider()

    # BUDGET OVERVIEW

    st.subheader("💰 Budget Overview")

    st.metric(
        "Total Event Budget",
        f"₹{total_budget:,.2f}"
    )

    st.divider()

    # REQUEST ANALYTICS

    st.subheader("📊 Request Status Analytics")

    if requests:

        chart_data = {
            "Status": [
                "Pending",
                "Approved",
                "Rejected"
            ],
            "Requests": [
                pending,
                approved,
                rejected
            ]
        }

        st.bar_chart(
            chart_data,
            x="Status",
            y="Requests"
        )

    else:
        st.info("No request data available yet.")

    st.divider()

    # ALL REQUEST DETAILS

    st.subheader("📁 All Workflow Requests")

    if requests:

        for i, request in enumerate(requests, 1):

            with st.container(border=True):

                st.write(f"**{i}. {request['event_name']}**")

                st.write("Date:", request["event_date"])
                st.write("Venue:", request["venue"])
                st.write("Budget:", f"₹{request['budget']:,}")
                st.write("Status:", request["status"])

    else:
        st.info("No workflows have been submitted.")

    st.divider()

    # CSV EXPORT

    import csv
    from io import StringIO

    csv_buffer = StringIO()

    writer = csv.writer(csv_buffer)

    writer.writerow([
        "Event Name",
        "Event Date",
        "Budget",
        "Venue",
        "Status"
    ])

    for request in requests:

        writer.writerow([
            request["event_name"],
            request["event_date"],
            request["budget"],
            request["venue"],
            request["status"]
        ])

    st.download_button(
        label="📥 Download Request Report (CSV)",
        data=csv_buffer.getvalue(),
        file_name="FlowPilot_Analytics.csv",
        mime="text/csv"
    )

# ---------------- END ADMIN ANALYTICS ----------------

# ---------------- CREATE WORKFLOW ----------------

elif page == "Create Workflow":

    st.header("Create a New Workflow")

    st.write(
        "Describe your process in simple English. "
        "FlowPilot will turn it into an automated workflow."
    )

    description = st.text_area(
        "Describe your workflow",
        placeholder=(
            "Example: I want to organize a college event. "
            "Faculty, HOD and final authority should approve it."
        ),
        height=130
    )

    if st.button("⚡ Generate Workflow", type="primary"):

        if description.strip():
            st.session_state.generated = True
            st.session_state.workflow_description = description
            st.success("Workflow generated successfully!")

        else:
            st.warning("Please describe your workflow first.")

    if st.session_state.generated:

        st.divider()

        st.subheader("Your Workflow Preview")

        steps = [
            "Submit Event Request",
            "Faculty Approval",
            "HOD Approval",
            "Final Approval",
            "Send Confirmation"
        ]

        for i, step in enumerate(steps, 1):

            st.markdown(
                f"**{i}.** {step}  "
                f"{'→' if i != len(steps) else '✓'}"
            )

        st.divider()

        st.subheader("📝 Submit Your Event Request")

        with st.form("event_request"):

            event_name = st.text_input("Event Name")

            event_date = st.date_input("Event Date")

            budget = st.number_input(
                "Budget (₹)",
                min_value=0
            )

            venue = st.text_input("Venue")

            submitted = st.form_submit_button(
                "Submit Event Request",
                type="primary"
            )

        
        if submitted:

            if not event_name.strip() or not venue.strip():

                st.warning("Please enter the event name and venue.")

            else:

                request = {
                    "event_name": event_name,
                    "event_date": str(event_date),
                    "budget": budget,
                    "venue": venue,
                    "status": "Pending Faculty",
                    "history": [
                        {
                            "stage": "Request Submitted",
                            "action": "Event request submitted",
                            "time": datetime.now().strftime(
                                "%d %b %Y, %I:%M %p"
                            )
                        }
                    ]
                }

                st.session_state.requests.append(request)

                # SEND EMAIL TO FACULTY

                email_sent = send_email(
                    DEMO_USERS["faculty"]["email"],
                    "New FlowPilot Request",
                    f"""
A new event request has been submitted.

Event: {request['event_name']}
Date: {request['event_date']}
Budget: ₹{request['budget']}
Venue: {request['venue']}

Please log in to FlowPilot to review it.
"""
                )

                st.success("Your event request has been submitted!")

                if email_sent:
                    st.success("Faculty has been notified by email.")
                else:
                    st.warning(
                        "Request submitted, but the notification email failed."
                    )

                st.info("Current Status: Pending Faculty")



# ---------------- APPROVAL DASHBOARD ----------------

elif page == "Approval Dashboard":

    st.header("📊 Approval Dashboard")

    st.caption("Monitor and manage all your event approval requests.")

    requests = st.session_state.requests

    # DASHBOARD STATISTICS

    total = len(requests)

    pending = sum(
        1 for r in requests
        if r["status"].startswith("Pending")
    )

    approved = sum(
        1 for r in requests
        if r["status"] == "Approved"
    )

    rejected = sum(
        1 for r in requests
        if r["status"] == "Rejected"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📋 Total Requests", total)
    col2.metric("⏳ Pending", pending)
    col3.metric("✅ Approved", approved)
    col4.metric("❌ Rejected", rejected)

    st.divider()

    st.subheader("📁 Submitted Requests")

    if not requests:

        st.info(
            "No requests submitted yet. "
            "Go to Create Workflow to submit your first request."
        )

    else:

        for i, request in enumerate(requests):

            # SUPPORT OLDER REQUESTS
            request.setdefault("history", [])

            with st.container(border=True):

                st.subheader(f"📌 {request['event_name']}")

                # REQUEST DETAILS

                col1, col2, col3 = st.columns(3)

                col1.write("📅 **Event Date**")
                col1.write(request["event_date"])

                col2.write("💰 **Budget**")
                col2.write(f"₹{request['budget']:,}")

                col3.write("📍 **Venue**")
                col3.write(request["venue"])

                st.divider()

                status = request["status"]

                # STATUS DISPLAY

                if status == "Approved":
                    st.success("✅ APPROVED")

                elif status == "Rejected":
                    st.error("❌ REJECTED")

                else:
                    st.warning(f"⏳ {status.upper()}")

                # APPROVAL PROGRESS

                st.write("**Approval Progress**")

                progress_values = {
                    "Pending Faculty": 0.25,
                    "Pending HOD": 0.50,
                    "Pending Final Approval": 0.75,
                    "Approved": 1.0
                }

                progress = progress_values.get(status, 0)

                st.progress(progress)

                stage_cols = st.columns(3)

                stage_statuses = [
                    ("Faculty", [
                        "Pending HOD",
                        "Pending Final Approval",
                        "Approved"
                    ]),
                    ("HOD", [
                        "Pending Final Approval",
                        "Approved"
                    ]),
                    ("Final", [
                        "Approved"
                    ])
                ]

                for col, (stage, completed_statuses) in zip(
                    stage_cols, stage_statuses
                ):

                    if status in completed_statuses:

                        col.success(f"✓ {stage}")

                    elif status == "Rejected":

                        col.error(f"✕ {stage}")

                    else:

                        col.info(f"○ {stage}")

                st.divider()

                                # FACULTY APPROVAL

                if status == "Pending Faculty":

                    if st.session_state.user_role == "Faculty":

                        st.info("Waiting for Faculty Approval")

                        col1, col2 = st.columns(2)

                        with col1:

                            if st.button(
                                "✓ Approve - Faculty",
                                key=f"faculty_approve_{i}",
                                type="primary"
                            ):

                                request["status"] = "Pending HOD"
                                email_sent = send_email(
                                    DEMO_USERS["hod"]["email"],
                                    "FlowPilot: Request Awaiting HOD Approval",
                                    f"""
Faculty has approved the event request.

Event: {request['event_name']}
Date: {request['event_date']}
Budget: ₹{request['budget']}
Venue: {request['venue']}

Please log in to FlowPilot to review and approve it.
"""
                                )

                                if email_sent:
                                    st.success("HOD has been notified by email.")
                                else:
                                    st.warning("HOD notification email could not be sent.")

                                request["history"].append({
                                    "stage": "Faculty Approval",
                                    "action": "Faculty approved the request",
                                    "time": datetime.now().strftime(
                                        "%d %b %Y, %I:%M %p"
                                    )
                                })

                                st.rerun()

                        with col2:

                            if st.button(
                                "✕ Reject - Faculty",
                                key=f"faculty_reject_{i}"
                            ):

                                request["status"] = "Rejected"
                                send_email(
                                    DEMO_USERS["student"]["email"],
                                    "FlowPilot: Event Request Rejected",
                                    f"""
Your event request was rejected by Faculty.

Event: {request['event_name']}
Date: {request['event_date']}
Venue: {request['venue']}

Status: REJECTED

Please contact Faculty for further details.
"""
                                )

                                request["history"].append({
                                    "stage": "Faculty Approval",
                                    "action": "Faculty rejected the request",
                                    "time": datetime.now().strftime(
                                        "%d %b %Y, %I:%M %p"
                                    )
                                })

                                st.rerun()

                    else:
                        st.info("Waiting for Faculty approval.")
                
                # HOD APPROVAL

                elif status == "Pending HOD":

                    if st.session_state.user_role == "HOD":

                        st.info("Faculty approved. Waiting for HOD Approval.")

                        col1, col2 = st.columns(2)

                        with col1:

                            if st.button(
                                "✓ Approve - HOD",
                                key=f"hod_approve_{i}",
                                type="primary"
                            ):

                                request["status"] = "Pending Final Approval"

                                email_sent = send_email(
                                    DEMO_USERS["approver"]["email"],
                                    "FlowPilot: Final Approval Required",
                                    f"""
HOD has approved the event request.

Event: {request['event_name']}
Date: {request['event_date']}
Budget: ₹{request['budget']}
Venue: {request['venue']}

Please log in to FlowPilot for final approval.
"""
                                )

                                if email_sent:
                                    st.success(
                                        "Final Approver has been notified!"
                                    )
                                else:
                                    st.warning(
                                        "Final Approver email could not be sent."
                                    )


                                request["history"].append({
                                    "stage": "HOD Approval",
                                    "action": "HOD approved the request",
                                    "time": datetime.now().strftime(
                                        "%d %b %Y, %I:%M %p"
                                    )
                                })

                                st.rerun()

                        with col2:

                            if st.button(
                                "✕ Reject - HOD",
                                key=f"hod_reject_{i}"
                            ):

                                request["status"] = "Rejected"
                                send_email(
    DEMO_USERS["student"]["email"],
    "FlowPilot: Event Request Rejected by HOD",
    f"""
Your event request was rejected by HOD.

Event: {request['event_name']}
Date: {request['event_date']}
Venue: {request['venue']}

Status: REJECTED

Please contact HOD for further details.
"""
)

                                

                                request["history"].append({
                                    "stage": "HOD Approval",
                                    "action": "HOD rejected the request",
                                    "time": datetime.now().strftime(
                                        "%d %b %Y, %I:%M %p"
                                    )
                                })

                                st.rerun()

                    else:
                        st.info("Waiting for HOD approval.")


                # FINAL APPROVAL


                # FINAL APPROVAL

                elif status == "Pending Final Approval":

                    st.info("HOD approved. Waiting for Final Approval.")

                    st.write(
                        "Logged-in role:",
                        repr(st.session_state.user_role)
                    )

                    if st.session_state.user_role == "Final Approver":

                        col1, col2 = st.columns(2)

                        with col1:
                            if st.button(
                                "✓ Give Final Approval",
                                key=f"final_approve_{i}",
                                type="primary"
                            ):
                                request["status"] = "Approved"
                                email_sent = send_email(
                                    DEMO_USERS["student"]["email"],
                                    "FlowPilot: Event Request Approved",
                                    f"""
Congratulations! Your event request has received
all three approvals.

Event: {request['event_name']}
Date: {request['event_date']}
Budget: ₹{request['budget']}
Venue: {request['venue']}

Final Status: APPROVED

Thank you for using FlowPilot!
"""
                                )

                                if email_sent:
                                    st.success(
                                        "Student has been notified by email!"
                                    )
                                else:
                                    st.warning(
                                        "Student notification email failed."
                                    )

                                request["history"].append({
                                    "stage": "Final Approval",
                                    "action": "Final approval completed",
                                    "time": datetime.now().strftime(
                                        "%d %b %Y, %I:%M %p"
                                    )
                                })

                                st.rerun()

                        with col2:
                            if st.button(
                                "✕ Reject - Final",
                                key=f"final_reject_{i}"
                            ):
                                request["status"] = "Rejected"

                                send_email(
                                    DEMO_USERS["student"]["email"],
                                    "FlowPilot: Final Approval Rejected",
                                    f"""
Your event request was rejected by the Final Approver.

Event: {request['event_name']}
Date: {request['event_date']}
Venue: {request['venue']}

Status: REJECTED

Please contact the administration for further details.
"""
                                )


                                request["history"].append({
                                    "stage": "Final Approval",
                                    "action": "Request rejected at final stage",
                                    "time": datetime.now().strftime(
                                        "%d %b %Y, %I:%M %p"
                                    )
                                })

                                st.rerun()

                    else:
                        st.warning("You are not authorized for final approval.")


                # COMPLETED REQUESTS


                # COMPLETED REQUESTS

                elif status == "Approved":

                    st.success(
                        "All three approval stages completed!"
                    )

                elif status == "Rejected":

                    st.error("This request has been rejected.")

                # APPROVAL HISTORY

                with st.expander("🕒 View Approval History"):

                    if request["history"]:

                        for item in request["history"]:

                            st.markdown(
                                f"**✓ {item['stage']}**"
                            )

                            st.caption(item["action"])

                            st.caption(
                                f"Time: {item['time']}"
                            )

                            st.divider()

                    else:

                        st.info("No approval history available.")
