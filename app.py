import streamlit as st
import pandas as pd
# test
st.set_page_config(page_title="Salon AI Dashboard", layout="wide")

# ===== DEMO DATA =====
data = {
    "CUSTOMER_NAME": ["Sara", "Youssef", "Nadia", "Tom", "Fatima"],
    "SERVICE_NAME": ["Knippen", "Kleuren", "Baard", "Föhnen", "Highlights"],
    "STYLIST_NAME": ["Lina", "Amir", "Amir", "Lina", "Sofia"],
    "STATUS": ["Bevestigd", "Bevestigd", "Wachtend", "Geannuleerd", "Bevestigd"],
    "PRICE": [35, 95, 25, 40, 130]
}

appointments = pd.DataFrame(data)

# ===== KPI =====
total_appointments = len(appointments)
total_revenue = appointments["PRICE"].sum()
cancelled = len(appointments[appointments["STATUS"] == "Geannuleerd"])
top_customer = appointments.groupby("CUSTOMER_NAME")["PRICE"].sum().idxmax()

# ===== UI =====
st.title("🚀 Salon AI Cockpit")
st.subheader("MBUX-style dashboard voor kapsalons")

st.markdown("### 💼 Meer klanten. Minder werk. Volledig automatisch.")

# KPI blokken
col1, col2, col3, col4 = st.columns(4)

col1.metric("Afspraken", total_appointments)
col2.metric("Omzet", f"€ {total_revenue:.2f}")
col3.metric("Geannuleerd", cancelled)
col4.metric("Top klant", top_customer)

st.divider()

# Grafieken
st.subheader("📊 Omzet per klant")
revenue_per_customer = appointments.groupby("CUSTOMER_NAME")["PRICE"].sum()
st.bar_chart(revenue_per_customer)

st.subheader("📊 Omzet per behandeling")
revenue_per_service = appointments.groupby("SERVICE_NAME")["PRICE"].sum()
st.bar_chart(revenue_per_service)

st.divider()

# Tabel
st.subheader("📋 Alle afspraken")
st.dataframe(appointments, use_container_width=True)
