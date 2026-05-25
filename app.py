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
        status_values=status_values
    )

if __name__ == '__main__':
    app.run(debug=True)