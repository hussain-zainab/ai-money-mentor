import streamlit as st

st.set_page_config(page_title="FinSight AI", layout="centered")

st.title("🤖 FinSight AI – Smart Money Mentor")

st.markdown("### 💰 Enter Your Monthly Details")

income = st.number_input("Monthly Income (₹)", min_value=0)

col1, col2 = st.columns(2)
with col1:
    food = st.number_input("🍔 Food", min_value=0)
    rent = st.number_input("🏠 Rent", min_value=0)

with col2:
    shopping = st.number_input("🛍 Shopping", min_value=0)
    other = st.number_input("📦 Other", min_value=0)

if st.button("🚀 Analyze My Financial Health"):

    total_expenses = food + rent + shopping + other
    savings = income - total_expenses

    st.divider()
    st.subheader("📊 Financial Overview")
    st.write(f"💸 Total Expenses: ₹{total_expenses}")
    st.write(f"💵 Net Savings: ₹{savings}")

    # Health Score
    if income == 0:
        score = 0
    else:
        score = (savings / income) * 100

    st.subheader("🧠 AI Financial Health Score")
    st.progress(int(max(score, 0)))

    if score > 30:
        st.success("Excellent Financial Stability 💚")
    elif score > 10:
        st.warning("Moderate Stability ⚠️")
    else:
        st.error("High Financial Risk ❌")

    # AI Insights
    st.subheader("🤖 AI Insights & Recommendations")

    if savings <= 0:
        st.write("⚠️ You are overspending. Immediate action required.")
    else:
        st.write("✅ You have positive savings. Good job!")

    if shopping > income * 0.25:
        st.write("🛑 High discretionary spending detected (Shopping). Reduce it.")

    if rent > income * 0.4:
        st.write("🏠 Rent burden is high. Consider cost optimization.")

    if food > income * 0.3:
        st.write("🍔 Food expenses are above optimal level.")

    st.write("📈 Suggested Actions:")
    st.write("- Start SIP investment")
    st.write("- Build emergency fund (3–6 months expenses)")
    st.write("- Track expenses weekly")

    st.divider()
    st.subheader("🔮 Future Projection")

    if savings > 0:
        future = savings * 12
        st.write(f"💡 At this rate, you can save ₹{future} in 1 year!")
    else:
        st.write("⚠️ No savings projection due to negative balance.")