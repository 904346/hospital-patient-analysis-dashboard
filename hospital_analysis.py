import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("patient_data.csv")

st.title("🏥 Hospital Patient Analysis Dashboard")

st.subheader("Patient Dataset")
st.dataframe(df)

total_patients = len(df)
total_revenue = df["Bill_Amount"].sum()
avg_bill = int(df["Bill_Amount"].mean())

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("👨‍⚕️ Total Patients", total_patients)

with col2:
    st.metric("💰 Total Revenue", f"₹{total_revenue}")

with col3:
    st.metric("📊 Average Bill", f"₹{avg_bill}")

# Disease Chart
st.subheader("Disease Distribution")

disease_count = df["Disease"].value_counts()

fig, ax = plt.subplots()
ax.bar(disease_count.index, disease_count.values)

st.pyplot(fig)

# Pie Chart
st.subheader("Disease Percentage")

fig2, ax2 = plt.subplots()

ax2.pie(
    disease_count.values,
    labels=disease_count.index,
    autopct="%1.1f%%"
)

st.pyplot(fig2)

# Bill Chart
st.subheader("Average Bill by Disease")

bill_data = df.groupby("Disease")["Bill_Amount"].mean()

fig3, ax3 = plt.subplots()
ax3.bar(bill_data.index, bill_data.values)

st.pyplot(fig3)

# Download Button

csv = df.to_csv(index=False)

st.download_button(
    "Download CSV",
    csv,
    "patient_data.csv",
    "text/csv"
)