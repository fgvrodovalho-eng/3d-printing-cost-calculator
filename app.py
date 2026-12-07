import pandas as pd
import streamlit as st

from estimate import estimate

st.title("3D printing cost calculator")
st.caption("Estimate one finished part in Brazilian reais (BRL).")
def amount(label, default):
    return st.number_input(label, min_value=0.0, value=float(default))

left, right = st.columns(2)
with left:
    grams = amount("Filament before waste (g)", 50)
    waste = amount("Extra waste (% of entered mass)", 10)
    price_kg = amount("Filament price (R$/kg)", 80)
    hours = amount("Print time (h)", 2)
with right:
    watts = amount("Average printer power (W)", 100)
    tariff = amount("Electricity (R$/kWh)", 1)
    hourly = amount("Machine time excluding energy (R$/h)", 1)
    extras = amount("Labor, packaging and extras (R$)", 0.8)
margin = st.slider("Target gross margin (% of selling price)", 0, 95, 25)
costs, price = estimate(grams, waste, price_kg, hours, watts, tariff, hourly, extras, margin)
table = pd.DataFrame(costs.items(), columns=["Component", "BRL"])
st.dataframe(table.style.format({"BRL": "{:.2f}"}), hide_index=True)
st.metric("Total cost", f"R$ {sum(costs.values()):.2f}")
st.metric("Price for target margin", f"R$ {price:.2f}")
