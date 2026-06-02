from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st

load_dotenv()



st.set_page_config(
    page_title="Financial Health Analysis",
    page_icon="💰", 
    layout="wide"
)

st.title("Personal Financial Health Analysis")
st.info("Enter your financial details in the sidebar and click 'Analyze Financial Health' to get started.")


with st.sidebar:
    st.header("📊 Enter Your Financial Details")
    monthly_income = st.number_input("Monthly Income (₹)", min_value=0, value=150000)
    monthly_expenses = st.number_input("Monthly Expenses (₹)", min_value=0, value=80000)
    current_savings = st.number_input("Current Savings (₹)", min_value=0, value=500000)
    risk_tolerance = st.selectbox("Risk Tolerance", ["Low", "Moderate", "High"])
    investment_years = st.slider("Investment Timeline (Years)", 1, 30, 15)
    analyze_button = st.button("🚀 Analyze Financial Health", type="primary")

if analyze_button:
    try:
        with st.spinner("🤖 Analyzing your financial health..."):
            chain = create_financial_chain()
            inputs = {
                "monthly_income": monthly_income,
                "monthly_expenses": monthly_expenses,
                "current_savings": current_savings,
                "risk_tolerance": risk_tolerance,
                "investment_years": investment_years,
            }
            analysis_result = chain.invoke(inputs)
            st.markdown(analysis_result)
            st.success("✅ Analysis completed!")
    except Exception as e:
        st.error(f"❌ An error occurred: {str(e)}")
        st.error("💡 Make sure your OpenAI API key is set in your .env file")
else:
    st.info("👈 Enter your financial details in the sidebar and click 'Analyze Financial Health' to get started.")
    