import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="NepSE AI Dashboard", layout="wide")
st.title("📈 NepSE AI Dashboard (Minimal Version)")

# --- Select Stock ---
option = st.selectbox(
    "Choose Stock / Market:",
    ["NEPSE Index", "Bitcoin", "Apple", "Tesla", "Google"]
)

# --- Simulated Stock Prices ---
np.random.seed(42)
prices = np.cumsum(np.random.randn(30)) + 100  # random walk prices
dates = pd.date_range(end=pd.Timestamp.today(), periods=30)
data = pd.DataFrame({"Date": dates, "Close": prices})

# --- Plot Graph ---
fig, ax = plt.subplots()
ax.plot(data['Date'], data['Close'], marker='o', linestyle='-')
ax.set_xlabel("Date")
ax.set_ylabel("Closing Price")
ax.set_title(f"{option} Price Chart")
plt.xticks(rotation=45)
st.pyplot(fig)

# --- High / Low ---
highest = data['Close'].max()
lowest = data['Close'].min()
st.markdown(f"**Highest Price (30 days):** {highest:.2f}")
st.markdown(f"**Lowest Price (30 days):** {lowest:.2f}")

# --- AI Suggestion ---
current_price = data['Close'].iloc[-1]
next_day_estimate = current_price + np.random.randn()  # simple random estimate

def ai_suggestion(current, estimate):
    if estimate > current * 1.01:
        return "BUY 📈"
    elif estimate < current * 0.99:
        return "SELL 📉"
    else:
        return "HOLD ⏸️"

suggestion = ai_suggestion(current_price, next_day_estimate)
st.markdown(f"**AI Suggestion:** {suggestion}")
