
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AI Project Orchestration Tower",
    page_icon="🎯",
    layout="wide"
)

# -----------------------------
# FICTIONAL MERIDIAN DATA
# -----------------------------

projects = pd.DataFrame([
    ["P01", "Merchant Onboarding", "Critical"],
    ["P02", "Payments Gateway Upgrade", "Critical"],
    ["P03", "Merchant Analytics", "High"],
    ["P04", "Risk & Fraud Engine", "Critical"],
    ["P05", "Settlement Automation", "High"],
    ["P06", "Customer Experience Revamp", "Medium"]
], columns=["project_id", "project_name", "priority"])

tasks = [
    ["T101","P01","Requirements signoff","Ananya","Completed","2026-11-25",None,"No","None"],
    ["T102","P01","Onboarding API development","Rahul","In Progress","2026-12-02","T201","No","Gateway API contract pending"],
    ["T103","P01","QA validation","Priya","Not Started","2026-12-05","T102","No","API development incomplete"],
    ["T201","P02","API contract finalisation","Amit","Delayed","2026-12-01",None,"Yes","Partner documentation pending"],
    ["T202","P02","Gateway integration testing","Neha","Delayed","2026-12-05","T201","No","API contract not available"],
    ["T203","P02","Production readiness","Vikram","Not Started","2026-12-09","T202","No","Integration testing pending"],
    ["T301","P03","Data architecture","Karan","Completed","2026-11-25",None,"No","None"],
    ["T302","P03","Dashboard development","Rahul","In Progress","2026-12-03","T301","No","None"],
    ["T303","P03","Data validation","Meera","Completed","2026-12-04","T302","No","None"],
    ["T401","P04","Fraud rule requirements","Sanjay","In Progress","2026-12-01",None,"No","None"],
    ["T402","P04","Model integration","Rahul","Not Started","2026-12-06","T401","No","Requirements pending"],
    ["T403","P04","Model validation","Priya","Not Started","2026-12-10","T402","No","Model integration pending"],
    ["T501","P05","Settlement requirements","Ananya","Completed","2026-11-24",None,"No","None"],
    ["T502","P05","Ledger integration","Amit","In Progress","2026-12-04","T201","No","Gateway contract dependency"],
    ["T503","P05","Reconciliation testing","Neha","Not Started","2026-12-09","T502","No","Ledger integration pending"],
    ["T601","P06","UX design approval","Ishita","Completed","2026-11-26",None,"No","None"],
    ["T602","P06","Frontend development","Rahul","In Progress","2026-12-06","T601","No","None"],
    ["T603","P06","Release validation","Priya","Not Started","2026-12-11","T602","No","Frontend pending"]
]

df = pd.DataFrame(tasks, columns=[
    "Task ID", "Project ID", "Task", "Owner",
    "Status", "Due Date", "Dependency",
    "Decision Required", "Blocker"
])

df["Due Date"] = pd.to_datetime(df["Due Date"])
review_date = pd.Timestamp("2026-11-27")
df["Days to Due"] = (df["Due Date"] - review_date).dt.days

# -----------------------------
# RISK ENGINE
# -----------------------------

status_lookup = df.set_index("Task ID")["Status"].to_dict()

def calculate_risk(row):
    if row["Status"] == "Completed":
        return "Closed"

    dependency_status = status_lookup.get(row["Dependency"], None)

    if row["Status"] == "Delayed" or dependency_status == "Delayed":
        return "High"

    if row["Decision Required"] == "Yes":
        return "Medium"

    if row["Days to Due"] <= 5:
        return "Medium"

    return "Low"

df["Risk"] = df.apply(calculate_risk, axis=1)

df = df.merge(
    projects,
    on="project_id" if "project_id" in df.columns else "Project ID",
    how="left"
) if False else df

df = df.merge(
    projects,
    left_on="Project ID",
    right_on="project_id",
    how="left"
)

# -----------------------------
# PAGE HEADER
# -----------------------------

st.markdown("""
# 🎯 AI PROJECT ORCHESTRATION TOWER
### MERIDIAN DIGITAL | Portfolio Command Centre
""")

st.caption("Fictional demonstration data · Day 2 simulation")

selected = st.selectbox(
    "Select portfolio view",
    ["All Projects"] + projects["project_name"].tolist()
)

if selected == "All Projects":
    view = df.copy()
else:
    view = df[df["project_name"] == selected].copy()

# -----------------------------
# KPI CARDS
# -----------------------------

total = len(view)
completed = (view["Status"] == "Completed").sum()
delayed = (view["Status"] == "Delayed").sum()
in_progress = (view["Status"] == "In Progress").sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Projects", view["Project ID"].nunique())
c2.metric("Total Tasks", total)
c3.metric("Completed", completed)
c4.metric("Delayed", delayed)

st.divider()

# -----------------------------
# CHARTS
# -----------------------------

left, right = st.columns(2)

with left:
    st.subheader("Project Delivery Health")

    delivery = view.groupby(
        ["project_name", "Status"]
    ).size().reset_index(name="Tasks")

    fig = px.bar(
        delivery,
        x="Tasks",
        y="project_name",
        color="Status",
        orientation="h",
        barmode="stack",
        color_discrete_map={
            "Completed": "#239B68",
            "In Progress": "#4285F4",
            "Not Started": "#AAB2BD",
            "Delayed": "#D9534F"
        }
    )

    fig.update_layout(
        height=380,
        yaxis_title="",
        xaxis_title="Number of tasks",
        legend_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Delivery Risk Distribution")

    risk = view["Risk"].value_counts().reset_index()
    risk.columns = ["Risk", "Tasks"]

    fig2 = px.pie(
        risk,
        names="Risk",
        values="Tasks",
        hole=0.58,
        color="Risk",
        color_discrete_map={
            "High": "#D9534F",
            "Medium": "#F0AD4E",
            "Low": "#4285F4",
            "Closed": "#239B68"
        }
    )

    fig2.update_layout(height=380)
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# -----------------------------
# MY ATTENTION TODAY
# -----------------------------

st.subheader("🚨 My Attention Today")

attention = view[
    (view["Status"] == "Delayed") |
    (view["Risk"].isin(["High", "Medium"])) |
    (view["Decision Required"] == "Yes")
].copy()

if not attention.empty:
    attention["Recommended Action"] = attention.apply(
        lambda r:
        "Resolve blocker and confirm recovery date"
        if r["Status"] == "Delayed"
        else "Obtain pending business decision"
        if r["Decision Required"] == "Yes"
        else "Validate dependency and delivery date",
        axis=1
    )

    st.dataframe(
        attention[[
            "project_name", "Task ID", "Task",
            "Owner", "Status", "Risk",
            "Due Date", "Recommended Action"
        ]].rename(columns={"project_name": "Project"}),
        use_container_width=True,
        hide_index=True
    )
else:
    st.success("No active attention items.")

# -----------------------------
# PROJECT REGISTER
# -----------------------------

st.divider()
st.subheader("📋 Project Task Register")

st.dataframe(
    view[[
        "Project ID", "Task ID", "Task",
        "Owner", "Status", "Due Date",
        "Dependency", "Risk", "Blocker"
    ]],
    use_container_width=True,
    hide_index=True
)

# -----------------------------
# PROJECT DETAILS
# -----------------------------

st.divider()
st.subheader("🔎 Project Drill-down")

project_name = st.selectbox(
    "Choose a project to inspect",
    projects["project_name"].tolist(),
    key="drilldown"
)

detail = df[df["project_name"] == project_name]

st.write(f"**Business priority:** {detail['priority'].iloc[0]}")

for _, row in detail.iterrows():
    with st.expander(f"{row['Task ID']} · {row['Task']}"):
        st.write("Owner:", row["Owner"])
        st.write("Status:", row["Status"])
        st.write("Due date:", row["Due Date"].date())
        st.write("Dependency:", row["Dependency"] or "None")
        st.write("Risk:", row["Risk"])
        st.write("Blocker:", row["Blocker"])
        st.write("Decision required:", row["Decision Required"])

st.divider()
st.caption("AI Project Orchestration Tower · Prototype V1")
