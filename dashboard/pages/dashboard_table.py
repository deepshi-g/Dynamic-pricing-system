import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
)



from src.simulation.simulation import run_simulation

st.title("🚕 Dynamic Pricing Dashboard")

st.write("This dashboard shows simulation results for ride pricing system.")

# Run simulation
result = run_simulation()

df = pd.DataFrame(result["hourly"])

st.subheader("📊 Hourly Data")
st.dataframe(df)
st.subheader("📈 Surge Over Time")
st.line_chart(df.set_index("hour")["surge"])


st.subheader("📊 Demand vs Supply")
st.line_chart(df.set_index("hour")[["requests", "drivers"]])


st.subheader("💰 Revenue Over Time")
st.line_chart(df.set_index("hour")["revenue"])


st.subheader("⚙️ Driver Utilization")
st.line_chart(df.set_index("hour")["utilization"])

st.metric("Total Revenue", f"₹{int(result['total_revenue'])}")

st.subheader("🧠 Business Insights")

# Peak surge hour
peak_surge_hour = df.loc[df["surge"].idxmax(), "hour"]
peak_surge_value = df["surge"].max()

# Peak demand hour
peak_demand_hour = df.loc[df["requests"].idxmax(), "hour"]

# Peak revenue hour
peak_revenue_hour = df.loc[df["revenue"].idxmax(), "hour"]

# Avg utilization
avg_util = df["utilization"].mean()

# Supply-demand imbalance
high_unmet_hours = df[df["unmet_requests"] > df["requests"] * 0.3]["hour"].tolist()

# -------------------------------
# Display insights
# -------------------------------
st.write(f"⚡ Highest surge observed at **hour {peak_surge_hour}** ({round(peak_surge_value,2)}x)")

st.write(f"📈 Peak demand occurs at **hour {peak_demand_hour}**")

st.write(f"💰 Maximum revenue generated at **hour {peak_revenue_hour}**")

st.write(f"⚙️ Average driver utilization: **{round(avg_util,2)}**")

