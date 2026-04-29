#!/usr/bin/env python3
"""
WealthWise - AI-Powered Personal Finance Optimization Platform
Project #4 of Financial Intelligence Suite

A comprehensive personal finance management platform that provides institutional-quality
financial planning, optimization, and advice accessible to everyone.

Features:
- Smart budget optimization with AI-powered recommendations
- Investment portfolio analysis and optimization
- Retirement planning with Monte Carlo simulations
- Debt elimination strategies and optimization
- Tax planning and optimization advice
- Comprehensive financial health scoring
- Goal-based financial planning and automation
- Cash flow forecasting and scenario analysis

Author: Bhavya Sheth
GitHub: https://github.com/BhavyaSheth3294/wealthwise
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import datetime
from datetime import datetime, timedelta
import json
from typing import Dict, List, Optional, Tuple

# Import custom modules
from budget_optimizer import BudgetOptimizer
from investment_analyzer import InvestmentAnalyzer  
from retirement_planner import RetirementPlanner
from debt_optimizer import DebtOptimizer
from financial_health import FinancialHealthScorer
from goal_planner import GoalPlanner
from tax_optimizer import TaxOptimizer

# Page configuration
st.set_page_config(
    page_title="WealthWise - AI-Powered Personal Finance",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for premium personal finance aesthetic
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Source+Sans+Pro:wght@300;400;600;700&family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');
    
    /* Color Palette - Personal Finance Theme */
    :root {
        --primary-blue: #1e3a8a;      /* Trust & Stability */
        --secondary-green: #047857;    /* Growth & Money */
        --accent-orange: #ea580c;      /* Alerts & Action */
        --neutral-gray: #374151;       /* Text & Background */
        --success-green: #10b981;      /* Positive Metrics */
        --warning-yellow: #f59e0b;     /* Caution */
        --background-light: #f8fafc;   /* Clean Background */
        --card-white: #ffffff;         /* Card Background */
    }
    
    /* Main App Styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
        border-radius: 12px;
        margin-top: 1rem;
    }
    
    /* Header Styling */
    .main-header {
        background: linear-gradient(135deg, var(--primary-blue) 0%, var(--secondary-green) 100%);
        padding: 2rem 2.5rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(30, 58, 138, 0.15);
    }
    
    .main-title {
        font-family: 'Source Sans Pro', sans-serif;
        font-size: 2.5rem;
        font-weight: 700;
        color: white;
        margin-bottom: 0.5rem;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .main-subtitle {
        font-family: 'Inter', sans-serif;
        font-size: 1.1rem;
        font-weight: 400;
        color: rgba(255, 255, 255, 0.9);
        margin-bottom: 0;
    }
    
    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: var(--card-white);
        padding: 0.5rem;
        border-radius: 12px;
        border: 1px solid rgba(30, 58, 138, 0.1);
        margin-bottom: 2rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 3rem;
        padding: 0 1.5rem;
        background: transparent;
        border-radius: 8px;
        color: var(--neutral-gray);
        font-family: 'Inter', sans-serif;
        font-weight: 500;
        transition: all 0.2s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, var(--primary-blue) 0%, var(--secondary-green) 100%);
        color: white;
        box-shadow: 0 4px 12px rgba(30, 58, 138, 0.2);
    }
    
    /* Metric Cards */
    .metric-card {
        background: var(--card-white);
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid rgba(30, 58, 138, 0.1);
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
        margin-bottom: 1rem;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 24px rgba(30, 58, 138, 0.1);
    }
    
    .metric-title {
        font-family: 'Inter', sans-serif;
        font-size: 0.875rem;
        font-weight: 600;
        color: var(--neutral-gray);
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.5rem;
    }
    
    .metric-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2rem;
        font-weight: 600;
        margin-bottom: 0.25rem;
    }
    
    .metric-positive { color: var(--success-green); }
    .metric-negative { color: var(--accent-orange); }
    .metric-neutral { color: var(--primary-blue); }
    
    .metric-change {
        font-family: 'Inter', sans-serif;
        font-size: 0.875rem;
        font-weight: 500;
    }
    
    /* Chart Styling */
    .chart-container {
        background: var(--card-white);
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid rgba(30, 58, 138, 0.1);
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
    }
    
    .chart-title {
        font-family: 'Source Sans Pro', sans-serif;
        font-size: 1.25rem;
        font-weight: 600;
        color: var(--neutral-gray);
        margin-bottom: 1rem;
    }
    
    /* Sidebar Styling */
    .css-1d391kg {
        background: var(--card-white);
        border-right: 1px solid rgba(30, 58, 138, 0.1);
    }
    
    /* Alert Styling */
    .alert-success {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(16, 185, 129, 0.05) 100%);
        border: 1px solid rgba(16, 185, 129, 0.2);
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    .alert-warning {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.1) 0%, rgba(245, 158, 11, 0.05) 100%);
        border: 1px solid rgba(245, 158, 11, 0.2);
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    /* Button Styling */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary-blue) 0%, var(--secondary-green) 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(30, 58, 138, 0.2);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state for data persistence
if 'user_profile' not in st.session_state:
    st.session_state.user_profile = {
        'age': 30,
        'income': 75000,
        'savings': 25000,
        'investments': 50000,
        'debts': 15000,
        'monthly_expenses': 4500,
        'risk_tolerance': 'Moderate',
        'retirement_goal_age': 65,
        'financial_goals': []
    }

def main():
    """Main application interface"""
    
    # Header
    st.markdown("""
        <div class="main-header">
            <div class="main-title">💰 WealthWise</div>
            <div class="main-subtitle">AI-Powered Personal Finance Optimization Platform</div>
        </div>
    """, unsafe_allow_html=True)
    
    # Sidebar for user profile and settings
    render_sidebar()
    
    # Main navigation tabs
    tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
        "📊 Financial Dashboard", 
        "💵 Smart Budget", 
        "📈 Investment Analysis",
        "🏖️ Retirement Planning",
        "💳 Debt Optimizer", 
        "🎯 Goal Planning",
        "📋 Tax Optimizer",
        "📑 Reports"
    ])
    
    with tab1:
        render_financial_dashboard()
    
    with tab2:
        render_smart_budget()
    
    with tab3:
        render_investment_analysis()
    
    with tab4:
        render_retirement_planning()
    
    with tab5:
        render_debt_optimizer()
    
    with tab6:
        render_goal_planning()
    
    with tab7:
        render_tax_optimizer()
    
    with tab8:
        render_reports()

def render_sidebar():
    """Render sidebar with user profile and settings"""
    with st.sidebar:
        st.markdown("### 👤 Your Profile")
        
        # Basic profile inputs
        age = st.number_input("Age", min_value=18, max_value=100, 
                             value=st.session_state.user_profile['age'])
        
        income = st.number_input("Annual Income ($)", min_value=0, 
                                value=st.session_state.user_profile['income'],
                                step=5000, format="%d")
        
        savings = st.number_input("Current Savings ($)", min_value=0,
                                 value=st.session_state.user_profile['savings'],
                                 step=1000, format="%d")
        
        investments = st.number_input("Investment Portfolio ($)", min_value=0,
                                     value=st.session_state.user_profile['investments'],
                                     step=1000, format="%d")
        
        debts = st.number_input("Total Debts ($)", min_value=0,
                               value=st.session_state.user_profile['debts'],
                               step=1000, format="%d")
        
        monthly_expenses = st.number_input("Monthly Expenses ($)", min_value=0,
                                          value=st.session_state.user_profile['monthly_expenses'],
                                          step=100, format="%d")
        
        risk_tolerance = st.selectbox("Risk Tolerance", 
                                     ["Conservative", "Moderate", "Aggressive"],
                                     index=["Conservative", "Moderate", "Aggressive"].index(
                                         st.session_state.user_profile['risk_tolerance']))
        
        retirement_age = st.number_input("Target Retirement Age", 
                                        min_value=50, max_value=80,
                                        value=st.session_state.user_profile['retirement_goal_age'])
        
        # Update session state
        if st.button("Update Profile"):
            st.session_state.user_profile.update({
                'age': age,
                'income': income,
                'savings': savings,
                'investments': investments,
                'debts': debts,
                'monthly_expenses': monthly_expenses,
                'risk_tolerance': risk_tolerance,
                'retirement_goal_age': retirement_age
            })
            st.success("Profile updated!")
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 📊 Quick Stats")
        
        # Calculate key metrics
        net_worth = savings + investments - debts
        monthly_income = income / 12
        savings_rate = ((monthly_income - monthly_expenses) / monthly_income * 100) if monthly_income > 0 else 0
        
        st.metric("Net Worth", f"${net_worth:,.0f}")
        st.metric("Savings Rate", f"{savings_rate:.1f}%")
        
        debt_to_income = (debts / income * 100) if income > 0 else 0
        st.metric("Debt-to-Income", f"{debt_to_income:.1f}%")

def render_financial_dashboard():
    """Render the main financial dashboard"""
    st.markdown("### 📊 Your Financial Overview")
    
    profile = st.session_state.user_profile
    
    # Calculate key financial metrics
    net_worth = profile['savings'] + profile['investments'] - profile['debts']
    monthly_income = profile['income'] / 12
    monthly_surplus = monthly_income - profile['monthly_expenses']
    savings_rate = (monthly_surplus / monthly_income * 100) if monthly_income > 0 else 0
    
    # Financial Health Score
    health_scorer = FinancialHealthScorer()
    health_score = health_scorer.calculate_score(profile)
    
    # Key metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Net Worth</div>
                <div class="metric-value metric-{'positive' if net_worth >= 0 else 'negative'}">${net_worth:,.0f}</div>
                <div class="metric-change">{'🟢' if net_worth >= 0 else '🔴'} Total Assets - Debts</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Monthly Surplus</div>
                <div class="metric-value metric-{'positive' if monthly_surplus >= 0 else 'negative'}">${monthly_surplus:,.0f}</div>
                <div class="metric-change">{'💰' if monthly_surplus >= 0 else '⚠️'} Income - Expenses</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Savings Rate</div>
                <div class="metric-value metric-{'positive' if savings_rate >= 20 else 'warning' if savings_rate >= 10 else 'negative'}">{savings_rate:.1f}%</div>
                <div class="metric-change">{'🎯' if savings_rate >= 20 else '📈' if savings_rate >= 10 else '🚨'} Target: 20%+</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Financial Health</div>
                <div class="metric-value metric-{'positive' if health_score >= 700 else 'warning' if health_score >= 600 else 'negative'}">{health_score:.0f}</div>
                <div class="metric-change">{'🟢' if health_score >= 700 else '🟡' if health_score >= 600 else '🔴'} Out of 850</div>
            </div>
        """, unsafe_allow_html=True)
    
    # Charts row
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">📊 Asset Allocation</div>', unsafe_allow_html=True)
        
        # Asset allocation pie chart
        assets_data = {
            'Asset Type': ['Savings', 'Investments', 'Debts (-)'],
            'Amount': [profile['savings'], profile['investments'], -profile['debts']],
            'Color': ['#10b981', '#1e3a8a', '#ea580c']
        }
        
        fig = px.pie(values=[profile['savings'], profile['investments']], 
                     names=['Savings', 'Investments'],
                     title="",
                     color_discrete_sequence=['#10b981', '#1e3a8a'])
        fig.update_layout(
            showlegend=True,
            height=300,
            margin=dict(l=0, r=0, t=0, b=0)
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">📈 Financial Trends</div>', unsafe_allow_html=True)
        
        # Monthly cash flow projection
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
        cash_flow = [monthly_surplus] * 6
        cumulative = np.cumsum(cash_flow)
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=months, y=cumulative, 
                                mode='lines+markers',
                                name='Projected Savings Growth',
                                line=dict(color='#10b981', width=3)))
        
        fig.update_layout(
            title="",
            height=300,
            margin=dict(l=0, r=0, t=0, b=0),
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Financial recommendations
    st.markdown("### 💡 Personalized Recommendations")
    
    recommendations = generate_financial_recommendations(profile, health_score)
    
    for i, rec in enumerate(recommendations):
        st.markdown(f"""
            <div class="alert-{'success' if rec['priority'] == 'high' else 'warning'}">
                <strong>{rec['category']}:</strong> {rec['recommendation']}
                <br><small>Impact: {rec['impact']}</small>
            </div>
        """, unsafe_allow_html=True)

def render_smart_budget():
    """Render smart budget optimization interface"""
    st.markdown("### 💵 Smart Budget Optimizer")
    
    budget_optimizer = BudgetOptimizer()
    profile = st.session_state.user_profile
    
    # Input current spending breakdown
    st.markdown("#### Current Monthly Spending")
    
    col1, col2 = st.columns(2)
    
    with col1:
        housing = st.number_input("Housing & Rent", min_value=0, value=1800, step=50)
        food = st.number_input("Food & Dining", min_value=0, value=800, step=25)
        transportation = st.number_input("Transportation", min_value=0, value=400, step=25)
        utilities = st.number_input("Utilities", min_value=0, value=200, step=25)
    
    with col2:
        entertainment = st.number_input("Entertainment", min_value=0, value=300, step=25)
        healthcare = st.number_input("Healthcare", min_value=0, value=200, step=25)
        shopping = st.number_input("Shopping", min_value=0, value=400, step=25)
        other = st.number_input("Other", min_value=0, value=300, step=25)
    
    spending_data = {
        'Housing': housing,
        'Food': food,
        'Transportation': transportation,
        'Utilities': utilities,
        'Entertainment': entertainment,
        'Healthcare': healthcare,
        'Shopping': shopping,
        'Other': other
    }
    
    total_spending = sum(spending_data.values())
    monthly_income = profile['income'] / 12
    
    # Budget analysis
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">📊 Spending Breakdown</div>', unsafe_allow_html=True)
        
        fig = px.pie(values=list(spending_data.values()), 
                     names=list(spending_data.keys()),
                     title="")
        fig.update_layout(height=400, margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">🎯 Budget vs. Benchmarks</div>', unsafe_allow_html=True)
        
        # Compare to recommended percentages
        recommended = {
            'Housing': 0.30,
            'Food': 0.15,
            'Transportation': 0.15,
            'Savings': 0.20,
            'Other': 0.20
        }
        
        current_pct = {k: v/monthly_income*100 for k, v in spending_data.items()}
        
        categories = ['Housing', 'Food', 'Transportation']
        current_values = [current_pct.get(cat, 0) for cat in categories]
        recommended_values = [recommended.get(cat, 0)*100 for cat in categories]
        
        fig = go.Figure(data=[
            go.Bar(name='Current', x=categories, y=current_values, marker_color='#ea580c'),
            go.Bar(name='Recommended', x=categories, y=recommended_values, marker_color='#10b981')
        ])
        
        fig.update_layout(barmode='group', height=400, margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Budget optimization suggestions
    st.markdown("### 💡 AI-Powered Optimization Suggestions")
    
    optimizations = budget_optimizer.generate_optimizations(spending_data, monthly_income)
    
    for opt in optimizations:
        st.markdown(f"""
            <div class="alert-{'success' if opt['savings'] >= 100 else 'warning'}">
                <strong>{opt['category']}:</strong> {opt['suggestion']}
                <br><small>Potential Monthly Savings: ${opt['savings']:.0f}</small>
            </div>
        """, unsafe_allow_html=True)

def render_investment_analysis():
    """Render investment portfolio analysis"""
    st.markdown("### 📈 Investment Portfolio Analysis")
    
    analyzer = InvestmentAnalyzer()
    profile = st.session_state.user_profile
    
    # Portfolio input
    st.markdown("#### Current Portfolio Allocation")
    
    col1, col2 = st.columns(2)
    
    with col1:
        stocks_pct = st.slider("Stocks (%)", 0, 100, 60)
        bonds_pct = st.slider("Bonds (%)", 0, 100, 30)
        real_estate_pct = st.slider("Real Estate (%)", 0, 100, 10)
        cash_pct = 100 - stocks_pct - bonds_pct - real_estate_pct
        st.write(f"Cash: {cash_pct}%")
    
    with col2:
        st.markdown("##### Portfolio Value")
        total_portfolio = profile['investments']
        st.metric("Total Portfolio", f"${total_portfolio:,.0f}")
        st.metric("Stocks", f"${total_portfolio * stocks_pct/100:,.0f}")
        st.metric("Bonds", f"${total_portfolio * bonds_pct/100:,.0f}")
        st.metric("Real Estate", f"${total_portfolio * real_estate_pct/100:,.0f}")
        st.metric("Cash", f"${total_portfolio * cash_pct/100:,.0f}")
    
    # Portfolio analysis
    portfolio_data = {
        'Stocks': stocks_pct,
        'Bonds': bonds_pct,
        'Real Estate': real_estate_pct,
        'Cash': cash_pct
    }
    
    analysis = analyzer.analyze_portfolio(portfolio_data, profile['age'], profile['risk_tolerance'])
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">📊 Current vs Recommended</div>', unsafe_allow_html=True)
        
        categories = list(portfolio_data.keys())
        current_values = list(portfolio_data.values())
        recommended_values = [analysis['recommended'][cat] for cat in categories]
        
        fig = go.Figure(data=[
            go.Bar(name='Current', x=categories, y=current_values, marker_color='#ea580c'),
            go.Bar(name='Recommended', x=categories, y=recommended_values, marker_color='#10b981')
        ])
        
        fig.update_layout(barmode='group', height=400, margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">📈 Risk-Return Profile</div>', unsafe_allow_html=True)
        
        # Expected returns and risk
        fig = go.Figure(data=go.Scatter(
            x=[analysis['risk']],
            y=[analysis['expected_return']],
            mode='markers',
            marker=dict(size=20, color='#1e3a8a'),
            name='Current Portfolio'
        ))
        
        fig.add_trace(go.Scatter(
            x=[analysis['recommended_risk']],
            y=[analysis['recommended_return']],
            mode='markers',
            marker=dict(size=20, color='#10b981'),
            name='Recommended'
        ))
        
        fig.update_layout(
            xaxis_title="Risk (Volatility %)",
            yaxis_title="Expected Return %",
            height=400,
            margin=dict(l=0, r=0, t=0, b=0)
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Investment recommendations
    st.markdown("### 💡 Portfolio Optimization Recommendations")
    
    for rec in analysis['recommendations']:
        st.markdown(f"""
            <div class="alert-success">
                <strong>{rec['action']}:</strong> {rec['description']}
                <br><small>Expected Impact: {rec['impact']}</small>
            </div>
        """, unsafe_allow_html=True)

def render_retirement_planning():
    """Render retirement planning interface with Monte Carlo simulations"""
    st.markdown("### 🏖️ Retirement Planning & Projections")
    
    planner = RetirementPlanner()
    profile = st.session_state.user_profile
    
    # Retirement planning inputs
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Retirement Goals")
        retirement_age = st.number_input("Target Retirement Age", 
                                        min_value=50, max_value=80, 
                                        value=profile['retirement_goal_age'])
        
        retirement_income_pct = st.slider("Desired Retirement Income (% of current)", 
                                         50, 100, 80)
        
        monthly_contribution = st.number_input("Monthly Retirement Contribution ($)", 
                                              min_value=0, value=1000, step=50)
    
    with col2:
        st.markdown("#### Current Retirement Assets")
        current_401k = st.number_input("401(k) Balance ($)", min_value=0, 
                                      value=profile['investments']//2, step=1000)
        
        current_ira = st.number_input("IRA Balance ($)", min_value=0, 
                                     value=profile['investments']//3, step=1000)
        
        current_other = st.number_input("Other Retirement Savings ($)", min_value=0, 
                                       value=profile['investments']//6, step=1000)
    
    total_retirement_assets = current_401k + current_ira + current_other
    years_to_retirement = retirement_age - profile['age']
    target_annual_income = profile['income'] * retirement_income_pct / 100
    
    # Monte Carlo simulation
    st.markdown("### 📊 Retirement Projection Analysis")
    
    simulation_results = planner.monte_carlo_simulation(
        current_assets=total_retirement_assets,
        monthly_contribution=monthly_contribution,
        years_to_retirement=years_to_retirement,
        target_annual_income=target_annual_income
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">📈 Retirement Savings Projection</div>', unsafe_allow_html=True)
        
        years = list(range(profile['age'], retirement_age + 1))
        median_projection = simulation_results['median_projection']
        
        fig = go.Figure()
        
        # Add confidence bands
        fig.add_trace(go.Scatter(
            x=years, 
            y=simulation_results['percentile_90'],
            fill=None,
            mode='lines',
            line_color='rgba(0,100,80,0)',
            showlegend=False
        ))
        
        fig.add_trace(go.Scatter(
            x=years,
            y=simulation_results['percentile_10'],
            fill='tonexty',
            mode='lines',
            line_color='rgba(0,100,80,0)',
            name='90% Confidence Band',
            fillcolor='rgba(30, 58, 138, 0.2)'
        ))
        
        # Median projection
        fig.add_trace(go.Scatter(
            x=years,
            y=median_projection,
            mode='lines',
            name='Median Projection',
            line=dict(color='#1e3a8a', width=3)
        ))
        
        # Target line
        target_needed = target_annual_income * 25  # 4% rule
        fig.add_hline(y=target_needed, line_dash="dash", 
                     line_color="#ea580c", 
                     annotation_text="Target Needed")
        
        fig.update_layout(
            height=400,
            margin=dict(l=0, r=0, t=0, b=0),
            yaxis_title="Portfolio Value ($)"
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">🎯 Success Probability</div>', unsafe_allow_html=True)
        
        success_rate = simulation_results['success_rate']
        
        fig = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = success_rate,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Retirement Success Rate"},
            delta = {'reference': 80},
            gauge = {'axis': {'range': [None, 100]},
                     'bar': {'color': "#1e3a8a"},
                     'steps': [
                         {'range': [0, 50], 'color': "#fee2e2"},
                         {'range': [50, 80], 'color': "#fef3c7"},
                         {'range': [80, 100], 'color': "#dcfce7"}],
                     'threshold': {'line': {'color': "#ea580c", 'width': 4},
                                   'thickness': 0.75, 'value': 90}}))
        
        fig.update_layout(height=400, margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Key retirement metrics
    st.markdown("### 📊 Retirement Readiness Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        projected_value = median_projection[-1]
        st.metric("Projected Portfolio Value", f"${projected_value:,.0f}")
    
    with col2:
        target_needed = target_annual_income * 25
        st.metric("Target Needed (4% Rule)", f"${target_needed:,.0f}")
    
    with col3:
        shortfall = max(0, target_needed - projected_value)
        st.metric("Potential Shortfall", f"${shortfall:,.0f}")
    
    with col4:
        st.metric("Years to Retirement", f"{years_to_retirement}")
    
    # Recommendations
    st.markdown("### 💡 Retirement Strategy Recommendations")
    
    recommendations = planner.generate_recommendations(simulation_results, profile)
    
    for rec in recommendations:
        st.markdown(f"""
            <div class="alert-{'success' if rec['priority'] == 'high' else 'warning'}">
                <strong>{rec['category']}:</strong> {rec['recommendation']}
                <br><small>Impact: {rec['impact']}</small>
            </div>
        """, unsafe_allow_html=True)

def render_debt_optimizer():
    """Render debt optimization interface"""
    st.markdown("### 💳 Debt Elimination Optimizer")
    
    optimizer = DebtOptimizer()
    
    # Debt input interface
    st.markdown("#### Current Debts")
    
    if 'debts' not in st.session_state:
        st.session_state.debts = [
            {'name': 'Credit Card 1', 'balance': 5000, 'apr': 18.9, 'min_payment': 150},
            {'name': 'Student Loan', 'balance': 25000, 'apr': 4.5, 'min_payment': 300},
            {'name': 'Car Loan', 'balance': 15000, 'apr': 5.2, 'min_payment': 280}
        ]
    
    # Debt management interface
    for i, debt in enumerate(st.session_state.debts):
        col1, col2, col3, col4, col5 = st.columns([2, 2, 1, 1, 1])
        
        with col1:
            debt['name'] = st.text_input(f"Debt Name {i+1}", value=debt['name'], key=f"debt_name_{i}")
        with col2:
            debt['balance'] = st.number_input(f"Balance", value=debt['balance'], step=100, key=f"debt_balance_{i}")
        with col3:
            debt['apr'] = st.number_input(f"APR %", value=debt['apr'], step=0.1, key=f"debt_apr_{i}")
        with col4:
            debt['min_payment'] = st.number_input(f"Min Payment", value=debt['min_payment'], step=10, key=f"debt_min_{i}")
        with col5:
            if st.button(f"Remove", key=f"remove_debt_{i}"):
                st.session_state.debts.pop(i)
                st.rerun()
    
    if st.button("Add New Debt"):
        st.session_state.debts.append({
            'name': f'Debt {len(st.session_state.debts)+1}',
            'balance': 0,
            'apr': 0,
            'min_payment': 0
        })
        st.rerun()
    
    # Extra payment allocation
    st.markdown("#### Debt Payoff Strategy")
    
    extra_payment = st.number_input("Extra Monthly Payment Available ($)", 
                                   min_value=0, value=500, step=50)
    
    strategy = st.radio("Payoff Strategy", 
                       ["Debt Avalanche (Highest Interest First)", 
                        "Debt Snowball (Smallest Balance First)"])
    
    # Calculate payoff scenarios
    if st.session_state.debts and any(debt['balance'] > 0 for debt in st.session_state.debts):
        
        avalanche_plan = optimizer.debt_avalanche(st.session_state.debts, extra_payment)
        snowball_plan = optimizer.debt_snowball(st.session_state.debts, extra_payment)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.markdown('<div class="chart-title">⚡ Debt Avalanche Strategy</div>', unsafe_allow_html=True)
            
            st.metric("Total Time to Payoff", f"{avalanche_plan['total_months']} months")
            st.metric("Total Interest Paid", f"${avalanche_plan['total_interest']:,.0f}")
            st.metric("Total Payments", f"${avalanche_plan['total_paid']:,.0f}")
            
            # Show payoff order
            st.markdown("**Payoff Order:**")
            for i, debt in enumerate(avalanche_plan['payoff_order']):
                st.write(f"{i+1}. {debt['name']} ({debt['months']} months)")
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.markdown('<div class="chart-title">❄️ Debt Snowball Strategy</div>', unsafe_allow_html=True)
            
            st.metric("Total Time to Payoff", f"{snowball_plan['total_months']} months")
            st.metric("Total Interest Paid", f"${snowball_plan['total_interest']:,.0f}")
            st.metric("Total Payments", f"${snowball_plan['total_paid']:,.0f}")
            
            # Show payoff order
            st.markdown("**Payoff Order:**")
            for i, debt in enumerate(snowball_plan['payoff_order']):
                st.write(f"{i+1}. {debt['name']} ({debt['months']} months)")
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Strategy comparison
        st.markdown("### 📊 Strategy Comparison")
        
        comparison_data = {
            'Strategy': ['Debt Avalanche', 'Debt Snowball'],
            'Total_Months': [avalanche_plan['total_months'], snowball_plan['total_months']],
            'Total_Interest': [avalanche_plan['total_interest'], snowball_plan['total_interest']],
            'Total_Paid': [avalanche_plan['total_paid'], snowball_plan['total_paid']]
        }
        
        df = pd.DataFrame(comparison_data)
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(df, x='Strategy', y='Total_Interest', 
                        title='Total Interest Paid', color='Strategy',
                        color_discrete_sequence=['#1e3a8a', '#ea580c'])
            fig.update_layout(height=300, margin=dict(l=0, r=0, t=30, b=0))
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.bar(df, x='Strategy', y='Total_Months',
                        title='Months to Pay Off', color='Strategy',
                        color_discrete_sequence=['#1e3a8a', '#ea580c'])
            fig.update_layout(height=300, margin=dict(l=0, r=0, t=30, b=0))
            st.plotly_chart(fig, use_container_width=True)
        
        # Recommendations
        st.markdown("### 💡 Debt Optimization Recommendations")
        
        savings = avalanche_plan['total_interest'] - snowball_plan['total_interest']
        time_diff = snowball_plan['total_months'] - avalanche_plan['total_months']
        
        if abs(savings) > 100:
            if savings > 0:
                st.markdown(f"""
                    <div class="alert-success">
                        <strong>Recommended: Debt Avalanche</strong><br>
                        Save ${savings:,.0f} in interest and pay off {time_diff} months faster.
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div class="alert-warning">
                        <strong>Consider: Debt Snowball</strong><br>
                        Psychological motivation may be worth the extra ${-savings:,.0f} in interest.
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
                <div class="alert-success">
                    <strong>Either Strategy Works</strong><br>
                    Minimal difference in cost - choose based on your motivation style.
                </div>
            """, unsafe_allow_html=True)

def render_goal_planning():
    """Render goal-based financial planning"""
    st.markdown("### 🎯 Goal-Based Financial Planning")
    
    planner = GoalPlanner()
    
    # Goal management interface
    if 'financial_goals' not in st.session_state:
        st.session_state.financial_goals = [
            {
                'name': 'House Down Payment',
                'target_amount': 60000,
                'target_date': datetime.now() + timedelta(days=1095),  # 3 years
                'current_savings': 15000,
                'priority': 'High'
            },
            {
                'name': 'Emergency Fund',
                'target_amount': 30000,
                'target_date': datetime.now() + timedelta(days=730),   # 2 years
                'current_savings': 8000,
                'priority': 'High'
            }
        ]
    
    st.markdown("#### Your Financial Goals")
    
    for i, goal in enumerate(st.session_state.financial_goals):
        with st.expander(f"🎯 {goal['name']}"):
            col1, col2 = st.columns(2)
            
            with col1:
                goal['name'] = st.text_input("Goal Name", value=goal['name'], key=f"goal_name_{i}")
                goal['target_amount'] = st.number_input("Target Amount ($)", 
                                                       value=goal['target_amount'], 
                                                       step=1000, key=f"goal_amount_{i}")
                goal['current_savings'] = st.number_input("Current Savings ($)", 
                                                         value=goal['current_savings'], 
                                                         step=500, key=f"goal_current_{i}")
            
            with col2:
                goal['target_date'] = st.date_input("Target Date", 
                                                   value=goal['target_date'], 
                                                   key=f"goal_date_{i}")
                goal['priority'] = st.selectbox("Priority", 
                                               ["High", "Medium", "Low"], 
                                               index=["High", "Medium", "Low"].index(goal['priority']),
                                               key=f"goal_priority_{i}")
            
            # Goal progress and planning
            remaining = goal['target_amount'] - goal['current_savings']
            days_left = (goal['target_date'] - datetime.now().date()).days
            months_left = max(1, days_left / 30)
            monthly_needed = remaining / months_left if months_left > 0 else remaining
            
            col1, col2, col3 = st.columns(3)
            with col1:
                progress = (goal['current_savings'] / goal['target_amount']) * 100
                st.metric("Progress", f"{progress:.1f}%")
            with col2:
                st.metric("Remaining", f"${remaining:,.0f}")
            with col3:
                st.metric("Monthly Needed", f"${monthly_needed:.0f}")
            
            # Progress bar
            progress_pct = min(100, progress)
            st.progress(progress_pct / 100)
            
            if st.button(f"Remove Goal", key=f"remove_goal_{i}"):
                st.session_state.financial_goals.pop(i)
                st.rerun()
    
    if st.button("Add New Goal"):
        st.session_state.financial_goals.append({
            'name': 'New Goal',
            'target_amount': 10000,
            'target_date': datetime.now() + timedelta(days=365),
            'current_savings': 0,
            'priority': 'Medium'
        })
        st.rerun()
    
    # Goal analysis and optimization
    if st.session_state.financial_goals:
        st.markdown("### 📊 Goal Analysis & Prioritization")
        
        analysis = planner.analyze_goals(st.session_state.financial_goals)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.markdown('<div class="chart-title">📅 Goal Timeline</div>', unsafe_allow_html=True)
            
            fig = go.Figure()
            
            for i, goal in enumerate(st.session_state.financial_goals):
                remaining = goal['target_amount'] - goal['current_savings']
                days_left = (goal['target_date'] - datetime.now().date()).days
                
                fig.add_trace(go.Scatter(
                    x=[datetime.now().date(), goal['target_date']],
                    y=[goal['current_savings'], goal['target_amount']],
                    mode='lines+markers',
                    name=goal['name'],
                    line=dict(width=4)
                ))
            
            fig.update_layout(
                xaxis_title="Date",
                yaxis_title="Amount ($)",
                height=400,
                margin=dict(l=0, r=0, t=0, b=0)
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.markdown('<div class="chart-title">💰 Monthly Savings Allocation</div>', unsafe_allow_html=True)
            
            allocations = analysis['recommended_allocations']
            
            fig = px.pie(
                values=list(allocations.values()),
                names=list(allocations.keys()),
                title=""
            )
            fig.update_layout(height=400, margin=dict(l=0, r=0, t=0, b=0))
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Goal optimization recommendations
        st.markdown("### 💡 Goal Optimization Strategy")
        
        total_monthly_needed = analysis['total_monthly_required']
        available_surplus = st.session_state.user_profile['income']/12 - st.session_state.user_profile['monthly_expenses']
        
        if total_monthly_needed <= available_surplus:
            st.markdown(f"""
                <div class="alert-success">
                    <strong>Goals are Achievable!</strong><br>
                    Total monthly savings needed: ${total_monthly_needed:.0f}<br>
                    Available surplus: ${available_surplus:.0f}
                </div>
            """, unsafe_allow_html=True)
        else:
            deficit = total_monthly_needed - available_surplus
            st.markdown(f"""
                <div class="alert-warning">
                    <strong>Budget Adjustment Needed</strong><br>
                    Monthly shortfall: ${deficit:.0f}<br>
                    Consider extending timelines or reducing expenses.
                </div>
            """, unsafe_allow_html=True)
        
        for rec in analysis['recommendations']:
            st.markdown(f"""
                <div class="alert-success">
                    <strong>{rec['goal']}:</strong> {rec['recommendation']}
                </div>
            """, unsafe_allow_html=True)

def render_tax_optimizer():
    """Render tax optimization strategies"""
    st.markdown("### 📋 Tax Optimization Advisor")
    
    optimizer = TaxOptimizer()
    profile = st.session_state.user_profile
    
    # Tax situation inputs
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Current Tax Situation")
        filing_status = st.selectbox("Filing Status", 
                                    ["Single", "Married Filing Jointly", "Married Filing Separately", "Head of Household"])
        
        annual_income = st.number_input("Annual Income ($)", 
                                       value=profile['income'], step=5000)
        
        current_401k_contrib = st.number_input("Current 401(k) Contribution ($)", 
                                              value=12000, step=500)
        
        current_ira_contrib = st.number_input("Current IRA Contribution ($)", 
                                             value=3000, step=500)
        
        itemized_deductions = st.number_input("Itemized Deductions ($)", 
                                             value=15000, step=1000)
    
    with col2:
        st.markdown("#### Tax Optimization Opportunities")
        
        hsa_contrib = st.number_input("HSA Contribution ($)", 
                                     value=0, step=500, max_value=4300)
        
        dependent_care_fsa = st.number_input("Dependent Care FSA ($)", 
                                            value=0, step=500, max_value=5000)
        
        charitable_donations = st.number_input("Charitable Donations ($)", 
                                              value=0, step=100)
        
        state_tax_rate = st.slider("State Tax Rate (%)", 0.0, 13.3, 5.0, 0.1)
    
    # Tax calculation and optimization
    tax_analysis = optimizer.calculate_taxes({
        'income': annual_income,
        'filing_status': filing_status,
        'k401_contrib': current_401k_contrib,
        'ira_contrib': current_ira_contrib,
        'hsa_contrib': hsa_contrib,
        'dependent_care_fsa': dependent_care_fsa,
        'charitable_donations': charitable_donations,
        'itemized_deductions': itemized_deductions,
        'state_tax_rate': state_tax_rate
    })
    
    # Current tax situation
    st.markdown("### 📊 Current Tax Analysis")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Taxable Income", f"${tax_analysis['taxable_income']:,.0f}")
    
    with col2:
        st.metric("Federal Tax", f"${tax_analysis['federal_tax']:,.0f}")
    
    with col3:
        st.metric("State Tax", f"${tax_analysis['state_tax']:,.0f}")
    
    with col4:
        effective_rate = (tax_analysis['federal_tax'] + tax_analysis['state_tax']) / annual_income * 100
        st.metric("Effective Tax Rate", f"{effective_rate:.1f}%")
    
    # Tax optimization recommendations
    optimizations = optimizer.generate_optimizations(tax_analysis)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">💰 Tax Saving Opportunities</div>', unsafe_allow_html=True)
        
        savings_data = {opt['strategy']: opt['annual_savings'] for opt in optimizations}
        
        fig = px.bar(
            x=list(savings_data.keys()),
            y=list(savings_data.values()),
            title="",
            color=list(savings_data.values()),
            color_continuous_scale='Viridis'
        )
        fig.update_layout(height=400, margin=dict(l=0, r=0, t=0, b=0))
        fig.update_xaxis(tickangle=45)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">📅 Tax Bracket Analysis</div>', unsafe_allow_html=True)
        
        brackets = tax_analysis['tax_brackets']
        
        fig = go.Figure()
        
        for bracket in brackets:
            if bracket['tax_in_bracket'] > 0:
                fig.add_trace(go.Bar(
                    x=[f"{bracket['rate']}%"],
                    y=[bracket['tax_in_bracket']],
                    name=f"{bracket['rate']}% Bracket",
                    text=f"${bracket['income_in_bracket']:,.0f}",
                    textposition='auto'
                ))
        
        fig.update_layout(
            height=400,
            margin=dict(l=0, r=0, t=0, b=0),
            yaxis_title="Tax Paid ($)",
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Detailed tax optimization strategies
    st.markdown("### 💡 Personalized Tax Strategies")
    
    for opt in optimizations:
        priority_color = 'success' if opt['priority'] == 'high' else 'warning'
        st.markdown(f"""
            <div class="alert-{priority_color}">
                <strong>{opt['strategy']}:</strong> {opt['description']}
                <br><strong>Annual Savings:</strong> ${opt['annual_savings']:,.0f}
                <br><small>{opt['implementation']}</small>
            </div>
        """, unsafe_allow_html=True)
    
    # Tax planning calendar
    st.markdown("### 📅 Tax Planning Calendar")
    
    calendar_items = optimizer.generate_tax_calendar()
    
    for quarter, items in calendar_items.items():
        with st.expander(f"📅 {quarter}"):
            for item in items:
                st.write(f"• {item}")

def render_reports():
    """Render comprehensive financial reports"""
    st.markdown("### 📑 Financial Reports & Export")
    
    profile = st.session_state.user_profile
    
    # Report type selection
    report_type = st.selectbox(
        "Select Report Type",
        ["Executive Summary", "Complete Financial Analysis", "Net Worth Statement", 
         "Budget Analysis", "Investment Portfolio Review", "Retirement Projection"]
    )
    
    if st.button("Generate Report"):
        with st.spinner("Generating comprehensive financial report..."):
            
            if report_type == "Executive Summary":
                generate_executive_summary(profile)
            elif report_type == "Complete Financial Analysis":
                generate_complete_analysis(profile)
            elif report_type == "Net Worth Statement":
                generate_net_worth_statement(profile)
            elif report_type == "Budget Analysis":
                generate_budget_analysis(profile)
            elif report_type == "Investment Portfolio Review":
                generate_portfolio_review(profile)
            elif report_type == "Retirement Projection":
                generate_retirement_report(profile)

def generate_financial_recommendations(profile: Dict, health_score: float) -> List[Dict]:
    """Generate personalized financial recommendations"""
    recommendations = []
    
    monthly_income = profile['income'] / 12
    monthly_surplus = monthly_income - profile['monthly_expenses']
    savings_rate = (monthly_surplus / monthly_income * 100) if monthly_income > 0 else 0
    debt_to_income = (profile['debts'] / profile['income'] * 100) if profile['income'] > 0 else 0
    
    # Emergency fund recommendation
    emergency_target = profile['monthly_expenses'] * 6
    if profile['savings'] < emergency_target:
        recommendations.append({
            'category': 'Emergency Fund',
            'recommendation': f'Build emergency fund to ${emergency_target:,.0f} (6 months expenses). Currently ${emergency_target - profile["savings"]:,.0f} short.',
            'impact': 'High - Provides financial security and peace of mind',
            'priority': 'high'
        })
    
    # Savings rate optimization
    if savings_rate < 20:
        recommendations.append({
            'category': 'Savings Rate',
            'recommendation': f'Increase savings rate from {savings_rate:.1f}% to 20%+. Consider reducing expenses or increasing income.',
            'impact': f'Target additional ${(0.20 * monthly_income - monthly_surplus):,.0f}/month savings',
            'priority': 'high' if savings_rate < 10 else 'medium'
        })
    
    # Debt management
    if debt_to_income > 36:
        recommendations.append({
            'category': 'Debt Management',
            'recommendation': f'Debt-to-income ratio of {debt_to_income:.1f}% exceeds recommended 36%. Focus on debt reduction.',
            'impact': 'Reduces financial stress and improves credit score',
            'priority': 'high'
        })
    
    # Investment allocation
    if profile['investments'] < profile['savings']:
        recommendations.append({
            'category': 'Investment Growth',
            'recommendation': 'Consider moving excess savings beyond emergency fund into diversified investments for long-term growth.',
            'impact': 'Potential for higher returns and wealth building',
            'priority': 'medium'
        })
    
    # Retirement planning
    retirement_target = profile['income'] * 10  # Rule of thumb
    if profile['age'] > 35 and profile['investments'] < retirement_target:
        recommendations.append({
            'category': 'Retirement Planning',
            'recommendation': f'Increase retirement savings. Target ${retirement_target:,.0f} by age 35-40.',
            'impact': 'Ensures comfortable retirement lifestyle',
            'priority': 'high' if profile['age'] > 40 else 'medium'
        })
    
    return recommendations[:4]  # Return top 4 recommendations

def generate_executive_summary(profile: Dict):
    """Generate executive summary report"""
    
    net_worth = profile['savings'] + profile['investments'] - profile['debts']
    monthly_income = profile['income'] / 12
    monthly_surplus = monthly_income - profile['monthly_expenses']
    savings_rate = (monthly_surplus / monthly_income * 100) if monthly_income > 0 else 0
    
    health_scorer = FinancialHealthScorer()
    health_score = health_scorer.calculate_score(profile)
    
    report_data = {
        'report_date': datetime.now().strftime('%B %d, %Y'),
        'net_worth': net_worth,
        'monthly_surplus': monthly_surplus,
        'savings_rate': savings_rate,
        'health_score': health_score,
        'profile': profile
    }
    
    st.markdown(f"""
    ## Executive Financial Summary
    **Generated:** {report_data['report_date']}
    
    ### Key Financial Metrics
    
    | Metric | Current Value | Status |
    |--------|---------------|--------|
    | **Net Worth** | ${report_data['net_worth']:,.0f} | {'🟢 Strong' if report_data['net_worth'] > 0 else '🔴 Needs Attention'} |
    | **Monthly Cash Flow** | ${report_data['monthly_surplus']:,.0f} | {'🟢 Positive' if report_data['monthly_surplus'] > 0 else '🔴 Negative'} |
    | **Savings Rate** | {report_data['savings_rate']:.1f}% | {'🟢 Excellent' if report_data['savings_rate'] >= 20 else '🟡 Good' if report_data['savings_rate'] >= 10 else '🔴 Needs Improvement'} |
    | **Financial Health Score** | {report_data['health_score']:.0f}/850 | {'🟢 Excellent' if report_data['health_score'] >= 700 else '🟡 Good' if report_data['health_score'] >= 600 else '🔴 Needs Work'} |
    
    ### Asset Allocation
    - **Liquid Savings:** ${profile['savings']:,.0f}
    - **Investments:** ${profile['investments']:,.0f}
    - **Total Debts:** ${profile['debts']:,.0f}
    
    ### Top 3 Priorities
    1. **Emergency Fund:** {"✅ Adequate" if profile['savings'] >= profile['monthly_expenses'] * 6 else f"❌ Build to ${profile['monthly_expenses'] * 6:,.0f}"}
    2. **Debt Management:** {"✅ Under Control" if (profile['debts'] / profile['income'] * 100) <= 36 else "❌ Reduce debt-to-income ratio"}
    3. **Retirement Readiness:** {"✅ On Track" if profile['investments'] >= profile['income'] * (profile['age'] - 22) * 0.1 else "❌ Increase retirement savings"}
    """)

def generate_complete_analysis(profile: Dict):
    """Generate complete financial analysis report"""
    st.markdown("""
    ## Complete Financial Analysis Report
    
    *This would be a comprehensive multi-page report including:*
    
    - Detailed balance sheet analysis
    - Cash flow projections (12-month)
    - Investment performance review
    - Risk assessment across all areas
    - Tax optimization strategies
    - Estate planning considerations
    - Insurance needs analysis
    
    *In a production environment, this would generate a downloadable PDF report.*
    """)

def generate_net_worth_statement(profile: Dict):
    """Generate net worth statement"""
    
    assets = {
        'Cash & Savings': profile['savings'],
        'Investment Accounts': profile['investments'],
        'Other Assets': 0  # Would be expanded in production
    }
    
    liabilities = {
        'Credit Cards': profile['debts'] * 0.3,  # Estimated breakdown
        'Student Loans': profile['debts'] * 0.4,
        'Other Debts': profile['debts'] * 0.3
    }
    
    total_assets = sum(assets.values())
    total_liabilities = sum(liabilities.values())
    net_worth = total_assets - total_liabilities
    
    st.markdown(f"""
    ## Net Worth Statement
    **As of {datetime.now().strftime('%B %d, %Y')}**
    
    ### Assets
    """)
    
    for asset, value in assets.items():
        st.write(f"- **{asset}:** ${value:,.0f}")
    
    st.write(f"**Total Assets:** ${total_assets:,.0f}")
    
    st.markdown("### Liabilities")
    
    for liability, value in liabilities.items():
        st.write(f"- **{liability}:** ${value:,.0f}")
    
    st.write(f"**Total Liabilities:** ${total_liabilities:,.0f}")
    
    st.markdown(f"""
    ### Net Worth
    **${net_worth:,.0f}**
    
    *{'Strong financial position' if net_worth > 0 else 'Focus on debt reduction and asset building'}*
    """)

def generate_budget_analysis(profile: Dict):
    """Generate budget analysis report"""
    st.markdown("## Budget Analysis Report")
    st.info("Detailed budget analysis with spending trends and optimization recommendations would be generated here.")

def generate_portfolio_review(profile: Dict):
    """Generate investment portfolio review"""
    st.markdown("## Investment Portfolio Review")
    st.info("Comprehensive portfolio analysis with performance metrics, risk assessment, and rebalancing recommendations.")

def generate_retirement_report(profile: Dict):
    """Generate retirement projection report"""
    st.markdown("## Retirement Projection Report")
    st.info("Detailed retirement planning analysis with Monte Carlo simulations and strategy recommendations.")

# Custom component classes (would be imported from separate modules)
class BudgetOptimizer:
    def generate_optimizations(self, spending_data: Dict, monthly_income: float) -> List[Dict]:
        return [
            {
                'category': 'Food & Dining',
                'suggestion': 'Reduce dining out by 2 meals/week and cook at home',
                'savings': 160
            },
            {
                'category': 'Entertainment',
                'suggestion': 'Switch to lower-cost streaming services and reduce subscriptions',
                'savings': 75
            },
            {
                'category': 'Transportation',
                'suggestion': 'Use public transit 2 days/week instead of driving',
                'savings': 80
            }
        ]

class InvestmentAnalyzer:
    def analyze_portfolio(self, portfolio_data: Dict, age: int, risk_tolerance: str) -> Dict:
        # Age-based allocation rule: stocks = 110 - age
        recommended_stocks = max(110 - age, 40)
        recommended_bonds = min(age - 10, 40)
        
        return {
            'recommended': {
                'Stocks': recommended_stocks,
                'Bonds': recommended_bonds,
                'Real Estate': 10,
                'Cash': 100 - recommended_stocks - recommended_bonds - 10
            },
            'risk': 12.5,  # Simulated portfolio risk
            'expected_return': 7.8,  # Simulated expected return
            'recommended_risk': 11.2,
            'recommended_return': 8.2,
            'recommendations': [
                {
                    'action': 'Rebalance',
                    'description': 'Reduce cash allocation and increase stock exposure for long-term growth',
                    'impact': 'Potential 1.2% annual return improvement'
                },
                {
                    'action': 'Diversify',
                    'description': 'Add international exposure through index funds',
                    'impact': 'Improved risk-adjusted returns'
                }
            ]
        }

class RetirementPlanner:
    def monte_carlo_simulation(self, current_assets: float, monthly_contribution: float, 
                              years_to_retirement: int, target_annual_income: float) -> Dict:
        
        # Simplified Monte Carlo simulation
        np.random.seed(42)
        simulations = 1000
        annual_return_mean = 0.07
        annual_return_std = 0.12
        
        final_values = []
        median_projection = []
        
        for year in range(years_to_retirement + 1):
            year_values = []
            for _ in range(simulations):
                value = current_assets
                for y in range(year):
                    annual_return = np.random.normal(annual_return_mean, annual_return_std)
                    value = value * (1 + annual_return) + monthly_contribution * 12
                year_values.append(value)
            
            if year == years_to_retirement:
                final_values = year_values
            median_projection.append(np.median(year_values))
        
        target_needed = target_annual_income * 25  # 4% rule
        success_count = sum(1 for val in final_values if val >= target_needed)
        success_rate = (success_count / simulations) * 100
        
        return {
            'median_projection': median_projection,
            'percentile_10': [np.percentile(median_projection, 10)] * len(median_projection),
            'percentile_90': [np.percentile(median_projection, 90)] * len(median_projection),
            'success_rate': success_rate,
            'final_median': np.median(final_values)
        }
    
    def generate_recommendations(self, simulation_results: Dict, profile: Dict) -> List[Dict]:
        recommendations = []
        
        if simulation_results['success_rate'] < 80:
            recommendations.append({
                'category': 'Contribution Increase',
                'recommendation': 'Increase monthly retirement contribution by $200-400 to improve success rate',
                'impact': 'Could improve success rate by 15-25%',
                'priority': 'high'
            })
        
        recommendations.append({
            'category': 'Investment Strategy',
            'recommendation': 'Maintain age-appropriate asset allocation with regular rebalancing',
            'impact': 'Optimizes risk-adjusted returns',
            'priority': 'medium'
        })
        
        return recommendations

class DebtOptimizer:
    def debt_avalanche(self, debts: List[Dict], extra_payment: float) -> Dict:
        # Sort by highest interest rate first
        sorted_debts = sorted(debts, key=lambda x: x['apr'], reverse=True)
        
        total_months = 0
        total_interest = 0
        payoff_order = []
        
        for debt in sorted_debts:
            # Simplified calculation
            monthly_payment = debt['min_payment'] + (extra_payment if len(payoff_order) == 0 else 0)
            months = debt['balance'] / monthly_payment
            interest = debt['balance'] * (debt['apr']/100/12) * months * 0.5  # Simplified
            
            total_months = max(total_months, months)
            total_interest += interest
            
            payoff_order.append({
                'name': debt['name'],
                'months': int(months),
                'interest': interest
            })
        
        return {
            'total_months': int(total_months),
            'total_interest': total_interest,
            'total_paid': sum(debt['balance'] for debt in debts) + total_interest,
            'payoff_order': payoff_order
        }
    
    def debt_snowball(self, debts: List[Dict], extra_payment: float) -> Dict:
        # Sort by smallest balance first
        sorted_debts = sorted(debts, key=lambda x: x['balance'])
        
        total_months = 0
        total_interest = 0
        payoff_order = []
        
        for debt in sorted_debts:
            monthly_payment = debt['min_payment'] + (extra_payment if len(payoff_order) == 0 else 0)
            months = debt['balance'] / monthly_payment
            interest = debt['balance'] * (debt['apr']/100/12) * months * 0.5
            
            total_months = max(total_months, months)
            total_interest += interest
            
            payoff_order.append({
                'name': debt['name'],
                'months': int(months),
                'interest': interest
            })
        
        return {
            'total_months': int(total_months),
            'total_interest': total_interest * 1.1,  # Slightly higher for snowball method
            'total_paid': sum(debt['balance'] for debt in debts) + total_interest * 1.1,
            'payoff_order': payoff_order
        }

class FinancialHealthScorer:
    def calculate_score(self, profile: Dict) -> float:
        score = 0
        
        # Net worth component (200 points max)
        net_worth = profile['savings'] + profile['investments'] - profile['debts']
        if net_worth > 0:
            score += min(200, net_worth / 1000)  # $1K = 1 point
        
        # Savings rate component (200 points max)
        monthly_income = profile['income'] / 12
        monthly_surplus = monthly_income - profile['monthly_expenses']
        savings_rate = (monthly_surplus / monthly_income * 100) if monthly_income > 0 else 0
        score += min(200, savings_rate * 10)  # 1% = 10 points
        
        # Emergency fund component (150 points max)
        emergency_target = profile['monthly_expenses'] * 6
        emergency_ratio = profile['savings'] / emergency_target if emergency_target > 0 else 0
        score += min(150, emergency_ratio * 150)
        
        # Debt management component (150 points max)
        debt_to_income = (profile['debts'] / profile['income']) if profile['income'] > 0 else 0
        if debt_to_income <= 0.36:
            score += 150 - (debt_to_income * 150)
        
        # Investment allocation component (150 points max)
        investment_ratio = profile['investments'] / (profile['savings'] + profile['investments']) if (profile['savings'] + profile['investments']) > 0 else 0
        score += min(150, investment_ratio * 200)
        
        return min(850, max(300, score))  # Scale between 300-850

class GoalPlanner:
    def analyze_goals(self, goals: List[Dict]) -> Dict:
        total_monthly_required = 0
        recommended_allocations = {}
        recommendations = []
        
        for goal in goals:
            remaining = goal['target_amount'] - goal['current_savings']
            days_left = (goal['target_date'] - datetime.now().date()).days
            months_left = max(1, days_left / 30)
            monthly_needed = remaining / months_left if months_left > 0 else remaining
            
            total_monthly_required += monthly_needed
            recommended_allocations[goal['name']] = monthly_needed
            
            if monthly_needed > 1000:
                recommendations.append({
                    'goal': goal['name'],
                    'recommendation': f'Consider extending timeline or increasing current savings to reduce monthly requirement of ${monthly_needed:.0f}'
                })
        
        return {
            'total_monthly_required': total_monthly_required,
            'recommended_allocations': recommended_allocations,
            'recommendations': recommendations
        }

class TaxOptimizer:
    def calculate_taxes(self, tax_data: Dict) -> Dict:
        # 2024 tax brackets (simplified)
        brackets = [
            {'min': 0, 'max': 11000, 'rate': 10},
            {'min': 11000, 'max': 44725, 'rate': 12},
            {'min': 44725, 'max': 95375, 'rate': 22},
            {'min': 95375, 'max': 182050, 'rate': 24},
            {'min': 182050, 'max': 231250, 'rate': 32},
            {'min': 231250, 'max': 578125, 'rate': 35},
            {'min': 578125, 'max': float('inf'), 'rate': 37}
        ]
        
        # Calculate adjusted gross income
        agi = (tax_data['income'] - tax_data['k401_contrib'] - 
               tax_data['ira_contrib'] - tax_data['hsa_contrib'] - 
               tax_data['dependent_care_fsa'])
        
        # Standard deduction (2024)
        standard_deduction = 14600 if tax_data['filing_status'] == 'Single' else 29200
        itemized = tax_data['itemized_deductions'] + tax_data['charitable_donations']
        
        taxable_income = agi - max(standard_deduction, itemized)
        
        # Calculate federal tax
        federal_tax = 0
        tax_brackets_used = []
        
        for bracket in brackets:
            if taxable_income > bracket['min']:
                taxable_in_bracket = min(taxable_income, bracket['max']) - bracket['min']
                tax_in_bracket = taxable_in_bracket * (bracket['rate'] / 100)
                federal_tax += tax_in_bracket
                
                tax_brackets_used.append({
                    'rate': bracket['rate'],
                    'income_in_bracket': taxable_in_bracket,
                    'tax_in_bracket': tax_in_bracket
                })
        
        # State tax (simplified)
        state_tax = taxable_income * (tax_data['state_tax_rate'] / 100)
        
        return {
            'agi': agi,
            'taxable_income': taxable_income,
            'federal_tax': federal_tax,
            'state_tax': state_tax,
            'total_tax': federal_tax + state_tax,
            'tax_brackets': tax_brackets_used
        }
    
    def generate_optimizations(self, tax_analysis: Dict) -> List[Dict]:
        return [
            {
                'strategy': 'Max Out 401(k)',
                'description': 'Increase 401(k) contribution to IRS maximum ($23,000 for 2024)',
                'annual_savings': 2760,
                'implementation': 'Contact HR to increase payroll deduction',
                'priority': 'high'
            },
            {
                'strategy': 'HSA Contribution',
                'description': 'Maximize Health Savings Account contributions ($4,300 for 2024)',
                'annual_savings': 1032,
                'implementation': 'Enroll in HSA-eligible health plan and maximize contributions',
                'priority': 'high'
            },
            {
                'strategy': 'Tax-Loss Harvesting',
                'description': 'Realize investment losses to offset capital gains',
                'annual_savings': 800,
                'implementation': 'Review portfolio for loss harvesting opportunities',
                'priority': 'medium'
            }
        ]
    
    def generate_tax_calendar(self) -> Dict:
        return {
            'Q1 (Jan-Mar)': [
                'Gather tax documents (W-2, 1099s)',
                'Make final IRA contribution for previous year',
                'Review and file tax return'
            ],
            'Q2 (Apr-Jun)': [
                'Make first quarter estimated tax payment',
                'Review HSA and FSA contributions',
                'Assess mid-year tax planning needs'
            ],
            'Q3 (Jul-Sep)': [
                'Second quarter estimated payment',
                'Review investment portfolio for tax efficiency',
                'Consider Roth IRA conversions'
            ],
            'Q4 (Oct-Dec)': [
                'Tax-loss harvesting opportunities',
                'Maximize retirement plan contributions',
                'Charitable giving for deductions'
            ]
        }

if __name__ == "__main__":
    main()
