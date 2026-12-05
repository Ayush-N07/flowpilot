
import streamlit as st
from datetime import datetime

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="FlowPilot | Workflow Automation",
    page_icon="⚡",
    layout="wide"
)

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

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Create Workflow",
        "Approval Dashboard"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Smart approvals. Faster decisions.")


# ---------------- HEADER ----------------

st.markdown("# ⚡ FlowPilot")
st.caption("AI-powered workflow automation platform")
st.divider()


# ---------------- CREATE WORKFLOW ----------------

if page == "Create Workflow":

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

                st.success("Your event request has been submitted!")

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

                    st.info("Waiting for Faculty Approval")

                    col1, col2 = st.columns(2)

                    with col1:

                        if st.button(
                            "✓ Approve - Faculty",
                            key=f"faculty_approve_{i}",
                            type="primary"
                        ):

                            request["status"] = "Pending HOD"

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

                            request["history"].append({
                                "stage": "Faculty Approval",
                                "action": "Faculty rejected the request",
                                "time": datetime.now().strftime(
                                    "%d %b %Y, %I:%M %p"
                                )
                            })

                            st.rerun()

                # HOD APPROVAL

                elif status == "Pending HOD":

                    st.info("Faculty approved. Waiting for HOD Approval.")

                    col1, col2 = st.columns(2)

                    with col1:

                        if st.button(
                            "✓ Approve - HOD",
                            key=f"hod_approve_{i}",
                            type="primary"
                        ):

                            request["status"] = "Pending Final Approval"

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

                            request["history"].append({
                                "stage": "HOD Approval",
                                "action": "HOD rejected the request",
                                "time": datetime.now().strftime(
                                    "%d %b %Y, %I:%M %p"
                                )
                            })

                            st.rerun()

                # FINAL APPROVAL

                elif status == "Pending Final Approval":

                    st.info("HOD approved. Waiting for Final Approval.")

                    col1, col2 = st.columns(2)

                    with col1:

                        if st.button(
                            "✓ Give Final Approval",
                            key=f"final_approve_{i}",
                            type="primary"
                        ):

                            request["status"] = "Approved"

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

                            request["history"].append({
                                "stage": "Final Approval",
                                "action": "Request rejected at final stage",
                                "time": datetime.now().strftime(
                                    "%d %b %Y, %I:%M %p"
                                )
                            })

                            st.rerun()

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
