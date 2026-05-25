from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# LOAD DATA
billing = pd.read_excel(
    "Medical_Practice_Dashboard_Data.xlsx",
    sheet_name="Billing"
)

appointments = pd.read_excel(
    "Medical_Practice_Dashboard_Data.xlsx",
    sheet_name="Appointments"
)

patients = pd.read_excel(
    "Medical_Practice_Dashboard_Data.xlsx",
    sheet_name="Patients"
)

# KPIs
total_revenue = round(billing["Revenue"].sum(), 2)

total_patients = patients["Patient_ID"].nunique()

total_appointments = appointments["Appointment_ID"].nunique()

completed = appointments[
    appointments["Appointment_Status"] == "Completed"
].shape[0]
# ALERT ENGINE

alerts = []

# OVERDUE INVOICES
overdue_invoices = billing[
    billing["Invoice_Status"] == "Overdue"
].shape[0]

if overdue_invoices > 30:

    alerts.append({
        "type": "critical",
        "message": f"{overdue_invoices} overdue invoices require urgent attention"
    })




# NO SHOW RATE

no_shows = appointments[
    appointments["Appointment_Status"] == "No Show"
].shape[0]

no_show_rate = (
    no_shows / total_appointments
) * 100


# ALERT CHECK

if no_show_rate > 15:

    alerts.append({
        "type": "warning",
        "message": "Patient no-show rate is increasing"
    })


# MONTHLY REVENUE
billing["Invoice_Date"] = pd.to_datetime(
    billing["Invoice_Date"]
)

billing["Month"] = billing["Invoice_Date"].dt.strftime("%b")

monthly_revenue = billing.groupby("Month")["Revenue"].sum()

months = monthly_revenue.index.tolist()

revenues = monthly_revenue.values.tolist()


# REVENUE DROP CHECK
monthly_revenue_values = monthly_revenue.values

latest_month = monthly_revenue_values[-1]

previous_month = monthly_revenue_values[-2]

revenue_change = (
    (latest_month - previous_month)
    / previous_month
) * 100

if revenue_change < -10:

    alerts.append({
        "type": "critical",
        "message": "Revenue dropped significantly this month"
    })
# BUSINESS HEALTH SCORE

health_score = 100

if overdue_invoices > 30:
    health_score -= 20

if no_show_rate > 15:
    health_score -= 15

if revenue_change < 0:
    health_score -= 20


# HEALTH STATUS
if health_score >= 80:

    health_status = "Healthy"

elif health_score >= 60:

    health_status = "Attention Needed"

else:

    health_status = "Critical"

# RISK LEVELS

if overdue_invoices > 50:

    billing_risk = "HIGH"

elif overdue_invoices > 20:

    billing_risk = "MEDIUM"

else:

    billing_risk = "LOW"    

# MONTHLY REVENUE
billing["Invoice_Date"] = pd.to_datetime(
    billing["Invoice_Date"]
)

billing["Month"] = billing["Invoice_Date"].dt.strftime("%b")

monthly_revenue = billing.groupby("Month")["Revenue"].sum()

months = monthly_revenue.index.tolist()

revenues = monthly_revenue.values.tolist()

# APPOINTMENT STATUS
status_counts = appointments[
    "Appointment_Status"
].value_counts()

status_labels = status_counts.index.tolist()

status_values = status_counts.values.tolist()

@app.route('/')

def dashboard():

    return render_template(

    "index.html",

    revenue=total_revenue,
    patients=total_patients,
    appointments=total_appointments,
    completed=completed,

    months=months,
    revenues=revenues,

    status_labels=status_labels,
    status_values=status_values,

    alerts=alerts,

    health_score=health_score,

    health_status=health_status,

    billing_risk=billing_risk
)

if __name__ == '__main__':
    app.run(debug=True)