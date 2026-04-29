#!/usr/bin/env python3
"""
Budget Optimizer Module - WealthWise Personal Finance Platform

Intelligent budget analysis, spending optimization, and automated recommendations
for improving personal cash flow and savings rate.

Features:
- Smart spending categorization and analysis
- Industry benchmark comparisons
- AI-powered optimization recommendations
- Cash flow forecasting and scenario planning
- Automated savings opportunities identification

Author: Bhavya Sheth
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import json
from enum import Enum

class SpendingCategory(Enum):
    """Enumeration of spending categories for budget optimization"""
    HOUSING = "Housing"
    FOOD = "Food & Dining"
    TRANSPORTATION = "Transportation"
    UTILITIES = "Utilities"
    ENTERTAINMENT = "Entertainment"
    HEALTHCARE = "Healthcare"
    SHOPPING = "Shopping"
    DEBT_PAYMENTS = "Debt Payments"
    SAVINGS = "Savings"
    OTHER = "Other"

@dataclass
class BudgetRecommendation:
    """Data class for budget optimization recommendations"""
    category: str
    current_amount: float
    recommended_amount: float
    potential_savings: float
    priority: str  # high, medium, low
    difficulty: str  # easy, moderate, hard
    description: str
    implementation_steps: List[str]
    timeframe: str  # immediate, 1-month, 3-months

@dataclass
class SpendingInsight:
    """Data class for spending analysis insights"""
    category: str
    amount: float
    percentage_of_income: float
    benchmark_percentage: float
    variance_from_benchmark: float
    trend: str  # increasing, decreasing, stable
    risk_level: str  # low, medium, high

class BudgetOptimizer:
    """
    Advanced budget optimization engine with AI-powered recommendations
    """
    
    def __init__(self):
        """Initialize the budget optimizer with industry benchmarks and algorithms"""
        
        # Industry benchmark percentages for different spending categories
        self.spending_benchmarks = {
            SpendingCategory.HOUSING.value: {"ideal": 0.28, "max": 0.35, "min": 0.20},
            SpendingCategory.FOOD.value: {"ideal": 0.12, "max": 0.15, "min": 0.08},
            SpendingCategory.TRANSPORTATION.value: {"ideal": 0.12, "max": 0.18, "min": 0.08},
            SpendingCategory.UTILITIES.value: {"ideal": 0.05, "max": 0.08, "min": 0.03},
            SpendingCategory.ENTERTAINMENT.value: {"ideal": 0.05, "max": 0.10, "min": 0.02},
            SpendingCategory.HEALTHCARE.value: {"ideal": 0.05, "max": 0.10, "min": 0.03},
            SpendingCategory.SHOPPING.value: {"ideal": 0.05, "max": 0.10, "min": 0.02},
            SpendingCategory.SAVINGS.value: {"ideal": 0.20, "max": 0.30, "min": 0.10},
            SpendingCategory.OTHER.value: {"ideal": 0.08, "max": 0.15, "min": 0.05}
        }
        
        # Optimization strategies database
        self.optimization_strategies = {
            SpendingCategory.FOOD.value: [
                {
                    "strategy": "Meal Planning & Batch Cooking",
                    "savings_potential": 0.25,
                    "difficulty": "moderate",
                    "description": "Plan weekly meals and cook in batches to reduce food waste and dining out",
                    "implementation": ["Create weekly meal plans", "Batch cook on weekends", "Prep ingredients in advance"]
                },
                {
                    "strategy": "Reduce Dining Out",
                    "savings_potential": 0.40,
                    "difficulty": "moderate",
                    "description": "Limit restaurant visits and increase home cooking frequency",
                    "implementation": ["Set dining out budget limit", "Find new recipes to try", "Use meal delivery kits initially"]
                },
                {
                    "strategy": "Smart Grocery Shopping",
                    "savings_potential": 0.15,
                    "difficulty": "easy",
                    "description": "Use coupons, buy generic brands, and shop sales",
                    "implementation": ["Use grocery store apps", "Buy store brands", "Shop with a list", "Use cashback apps"]
                }
            ],
            
            SpendingCategory.TRANSPORTATION.value: [
                {
                    "strategy": "Public Transit Usage",
                    "savings_potential": 0.30,
                    "difficulty": "easy",
                    "description": "Use public transportation instead of driving when possible",
                    "implementation": ["Get transit passes", "Plan routes in advance", "Combine with walking/biking"]
                },
                {
                    "strategy": "Carpooling & Rideshare",
                    "savings_potential": 0.20,
                    "difficulty": "easy",
                    "description": "Share rides with coworkers or use rideshare for occasional trips",
                    "implementation": ["Find carpool partners", "Use rideshare apps strategically", "Coordinate schedules"]
                },
                {
                    "strategy": "Vehicle Optimization",
                    "savings_potential": 0.15,
                    "difficulty": "moderate",
                    "description": "Maintain vehicle efficiency and consider downsizing",
                    "implementation": ["Regular maintenance", "Combine errands", "Consider fuel-efficient vehicle"]
                }
            ],
            
            SpendingCategory.ENTERTAINMENT.value: [
                {
                    "strategy": "Subscription Audit",
                    "savings_potential": 0.35,
                    "difficulty": "easy",
                    "description": "Cancel unused subscriptions and consolidate streaming services",
                    "implementation": ["List all subscriptions", "Cancel unused services", "Use free alternatives"]
                },
                {
                    "strategy": "Free Entertainment Options",
                    "savings_potential": 0.40,
                    "difficulty": "easy",
                    "description": "Explore free community events, libraries, and outdoor activities",
                    "implementation": ["Research local events", "Use library resources", "Outdoor activities", "Game nights at home"]
                },
                {
                    "strategy": "Entertainment Budget",
                    "savings_potential": 0.25,
                    "difficulty": "moderate",
                    "description": "Set monthly entertainment budget and track spending",
                    "implementation": ["Set monthly limit", "Use envelope method", "Find budget-friendly alternatives"]
                }
            ],
            
            SpendingCategory.SHOPPING.value: [
                {
                    "strategy": "Impulse Purchase Prevention",
                    "savings_potential": 0.30,
                    "difficulty": "moderate",
                    "description": "Implement waiting periods for non-essential purchases",
                    "implementation": ["24-hour rule for purchases", "Remove stored payment info", "Use wish lists"]
                },
                {
                    "strategy": "Bulk Buying & Sales",
                    "savings_potential": 0.20,
                    "difficulty": "easy",
                    "description": "Buy in bulk for frequently used items and shop sales",
                    "implementation": ["Identify frequently used items", "Shop seasonal sales", "Use price tracking apps"]
                },
                {
                    "strategy": "Second-Hand & Alternatives",
                    "savings_potential": 0.40,
                    "difficulty": "easy",
                    "description": "Buy used items when possible and consider renting for occasional needs",
                    "implementation": ["Shop thrift stores", "Use consignment shops", "Rent instead of buy", "Buy-sell groups"]
                }
            ],
            
            SpendingCategory.UTILITIES.value: [
                {
                    "strategy": "Energy Efficiency",
                    "savings_potential": 0.20,
                    "difficulty": "easy",
                    "description": "Reduce energy consumption through efficient practices",
                    "implementation": ["LED bulbs", "Programmable thermostat", "Unplug devices", "Energy-efficient appliances"]
                },
                {
                    "strategy": "Plan Optimization",
                    "savings_potential": 0.15,
                    "difficulty": "moderate",
                    "description": "Review and optimize utility plans and providers",
                    "implementation": ["Compare providers", "Negotiate rates", "Bundle services", "Monitor usage"]
                }
            ]
        }
    
    def analyze_spending_patterns(self, spending_data: Dict[str, float], monthly_income: float) -> List[SpendingInsight]:
        """
        Analyze spending patterns against benchmarks and industry standards
        
        Args:
            spending_data: Dictionary of category -> amount
            monthly_income: Monthly gross income
            
        Returns:
            List of spending insights with analysis and recommendations
        """
        insights = []
        
        for category, amount in spending_data.items():
            if category in self.spending_benchmarks:
                benchmark = self.spending_benchmarks[category]
                
                percentage_of_income = (amount / monthly_income) * 100 if monthly_income > 0 else 0
                benchmark_percentage = benchmark["ideal"] * 100
                variance = percentage_of_income - benchmark_percentage
                
                # Determine risk level
                if percentage_of_income > benchmark["max"] * 100:
                    risk_level = "high"
                elif percentage_of_income < benchmark["min"] * 100:
                    risk_level = "low"
                else:
                    risk_level = "medium"
                
                # Simulate trend (in production, this would use historical data)
                trend = np.random.choice(["increasing", "decreasing", "stable"], p=[0.2, 0.3, 0.5])
                
                insight = SpendingInsight(
                    category=category,
                    amount=amount,
                    percentage_of_income=percentage_of_income,
                    benchmark_percentage=benchmark_percentage,
                    variance_from_benchmark=variance,
                    trend=trend,
                    risk_level=risk_level
                )
                
                insights.append(insight)
        
        return insights
    
    def generate_optimizations(self, spending_data: Dict[str, float], monthly_income: float) -> List[Dict[str, any]]:
        """
        Generate AI-powered budget optimization recommendations
        
        Args:
            spending_data: Current spending breakdown
            monthly_income: Monthly gross income
            
        Returns:
            List of optimization recommendations with savings potential
        """
        optimizations = []
        insights = self.analyze_spending_patterns(spending_data, monthly_income)
        
        # Focus on categories that are over benchmark
        high_priority_categories = [
            insight for insight in insights 
            if insight.risk_level == "high" or insight.variance_from_benchmark > 5
        ]
        
        for insight in high_priority_categories:
            category_strategies = self.optimization_strategies.get(insight.category, [])
            
            for strategy in category_strategies[:2]:  # Top 2 strategies per category
                potential_savings = insight.amount * strategy["savings_potential"]
                
                optimization = {
                    "category": insight.category,
                    "suggestion": strategy["description"],
                    "savings": potential_savings,
                    "difficulty": strategy["difficulty"],
                    "implementation": strategy["implementation"],
                    "priority": "high" if potential_savings > 100 else "medium"
                }
                
                optimizations.append(optimization)
        
        # Sort by savings potential
        optimizations.sort(key=lambda x: x["savings"], reverse=True)
        
        return optimizations[:6]  # Return top 6 recommendations
    
    def create_optimized_budget(self, current_spending: Dict[str, float], 
                              monthly_income: float, savings_goal: float = 0.20) -> Dict[str, any]:
        """
        Create an optimized budget plan based on current spending and goals
        
        Args:
            current_spending: Current spending breakdown
            monthly_income: Monthly gross income
            savings_goal: Target savings rate (default 20%)
            
        Returns:
            Optimized budget with recommendations
        """
        
        target_savings_amount = monthly_income * savings_goal
        current_total_spending = sum(current_spending.values())
        current_savings = monthly_income - current_total_spending
        
        savings_gap = target_savings_amount - current_savings
        
        optimized_budget = {}
        total_optimizations = 0
        
        # Start with current spending
        for category, amount in current_spending.items():
            optimized_budget[category] = amount
        
        # Apply optimizations to close savings gap
        if savings_gap > 0:
            optimizations = self.generate_optimizations(current_spending, monthly_income)
            
            for opt in optimizations:
                if total_optimizations < savings_gap:
                    category = opt["category"]
                    reduction = min(opt["savings"], savings_gap - total_optimizations)
                    optimized_budget[category] -= reduction
                    total_optimizations += reduction
        
        # Add savings category
        optimized_budget["Savings"] = current_savings + total_optimizations
        
        return {
            "optimized_budget": optimized_budget,
            "total_savings_increase": total_optimizations,
            "new_savings_rate": ((current_savings + total_optimizations) / monthly_income) * 100,
            "budget_recommendations": self.generate_budget_recommendations(
                current_spending, optimized_budget, monthly_income
            )
        }
    
    def generate_budget_recommendations(self, current_budget: Dict[str, float], 
                                      optimized_budget: Dict[str, float], 
                                      monthly_income: float) -> List[BudgetRecommendation]:
        """
        Generate detailed budget recommendations with implementation steps
        
        Args:
            current_budget: Current spending breakdown
            optimized_budget: Optimized spending targets
            monthly_income: Monthly gross income
            
        Returns:
            List of detailed budget recommendations
        """
        recommendations = []
        
        for category in current_budget.keys():
            if category in optimized_budget:
                current_amount = current_budget[category]
                optimized_amount = optimized_budget[category]
                savings_potential = current_amount - optimized_amount
                
                if savings_potential > 50:  # Only recommend if significant savings
                    
                    # Determine priority based on savings amount and percentage
                    if savings_potential > 200:
                        priority = "high"
                    elif savings_potential > 100:
                        priority = "medium"
                    else:
                        priority = "low"
                    
                    # Get implementation steps from strategies
                    implementation_steps = []
                    strategies = self.optimization_strategies.get(category, [])
                    if strategies:
                        implementation_steps = strategies[0]["implementation"]
                    
                    recommendation = BudgetRecommendation(
                        category=category,
                        current_amount=current_amount,
                        recommended_amount=optimized_amount,
                        potential_savings=savings_potential,
                        priority=priority,
                        difficulty="moderate",  # Default difficulty
                        description=f"Reduce {category} spending by ${savings_potential:.0f} per month",
                        implementation_steps=implementation_steps,
                        timeframe="1-month"
                    )
                    
                    recommendations.append(recommendation)
        
        return recommendations
    
    def forecast_cash_flow(self, monthly_income: float, monthly_expenses: float, 
                          months: int = 12, growth_rate: float = 0.03) -> Dict[str, List[float]]:
        """
        Forecast cash flow over specified time period
        
        Args:
            monthly_income: Current monthly income
            monthly_expenses: Current monthly expenses  
            months: Number of months to forecast
            growth_rate: Annual income growth rate
            
        Returns:
            Dictionary with forecasted values
        """
        
        monthly_growth = (1 + growth_rate) ** (1/12) - 1
        
        income_forecast = []
        expense_forecast = []
        cash_flow_forecast = []
        cumulative_savings = []
        
        current_income = monthly_income
        current_expenses = monthly_expenses
        running_total = 0
        
        for month in range(months):
            # Apply income growth
            if month > 0:
                current_income *= (1 + monthly_growth)
            
            # Assume expenses grow at inflation rate (2% annually)
            expense_growth = (1.02 ** (1/12)) - 1
            if month > 0:
                current_expenses *= (1 + expense_growth)
            
            monthly_cash_flow = current_income - current_expenses
            running_total += monthly_cash_flow
            
            income_forecast.append(current_income)
            expense_forecast.append(current_expenses)
            cash_flow_forecast.append(monthly_cash_flow)
            cumulative_savings.append(running_total)
        
        return {
            "months": list(range(1, months + 1)),
            "income_forecast": income_forecast,
            "expense_forecast": expense_forecast,
            "cash_flow_forecast": cash_flow_forecast,
            "cumulative_savings": cumulative_savings,
            "total_savings_year": running_total,
            "average_monthly_savings": running_total / months
        }
    
    def analyze_spending_categories(self, spending_data: Dict[str, float], 
                                  monthly_income: float) -> Dict[str, any]:
        """
        Comprehensive analysis of spending categories with insights
        
        Args:
            spending_data: Spending breakdown by category
            monthly_income: Monthly gross income
            
        Returns:
            Detailed analysis with insights and recommendations
        """
        
        total_spending = sum(spending_data.values())
        savings_rate = ((monthly_income - total_spending) / monthly_income) * 100 if monthly_income > 0 else 0
        
        category_analysis = {}
        
        for category, amount in spending_data.items():
            percentage = (amount / monthly_income) * 100 if monthly_income > 0 else 0
            benchmark = self.spending_benchmarks.get(category, {"ideal": 0.05})
            
            analysis = {
                "amount": amount,
                "percentage": percentage,
                "benchmark_percentage": benchmark["ideal"] * 100,
                "variance": percentage - (benchmark["ideal"] * 100),
                "status": self._get_spending_status(percentage, benchmark),
                "recommendations": self._get_category_recommendations(category, amount, percentage, benchmark)
            }
            
            category_analysis[category] = analysis
        
        return {
            "total_spending": total_spending,
            "savings_rate": savings_rate,
            "category_analysis": category_analysis,
            "overall_health": self._assess_budget_health(savings_rate, category_analysis),
            "top_priorities": self._identify_top_priorities(category_analysis)
        }
    
    def _get_spending_status(self, percentage: float, benchmark: Dict[str, float]) -> str:
        """Determine spending status for a category"""
        if percentage > benchmark["max"] * 100:
            return "overspending"
        elif percentage < benchmark["min"] * 100:
            return "underspending"
        else:
            return "healthy"
    
    def _get_category_recommendations(self, category: str, amount: float, 
                                    percentage: float, benchmark: Dict[str, float]) -> List[str]:
        """Generate specific recommendations for a spending category"""
        recommendations = []
        
        if percentage > benchmark["max"] * 100:
            overage = percentage - (benchmark["ideal"] * 100)
            recommendations.append(f"Reduce {category} spending by {overage:.1f}% of income")
            
            # Add specific strategies
            strategies = self.optimization_strategies.get(category, [])
            for strategy in strategies[:2]:
                recommendations.append(strategy["description"])
        
        elif percentage < benchmark["min"] * 100:
            recommendations.append(f"Consider if {category} allocation is adequate for your needs")
        
        return recommendations
    
    def _assess_budget_health(self, savings_rate: float, 
                            category_analysis: Dict[str, Dict]) -> str:
        """Assess overall budget health"""
        if savings_rate >= 20:
            return "excellent"
        elif savings_rate >= 15:
            return "good"
        elif savings_rate >= 10:
            return "fair"
        else:
            return "needs_improvement"
    
    def _identify_top_priorities(self, category_analysis: Dict[str, Dict]) -> List[Dict[str, any]]:
        """Identify top budget optimization priorities"""
        priorities = []
        
        for category, analysis in category_analysis.items():
            if analysis["status"] == "overspending" and analysis["variance"] > 5:
                priorities.append({
                    "category": category,
                    "variance": analysis["variance"],
                    "potential_savings": analysis["amount"] * 0.2,  # Assume 20% reduction possible
                    "urgency": "high" if analysis["variance"] > 10 else "medium"
                })
        
        # Sort by potential savings
        priorities.sort(key=lambda x: x["potential_savings"], reverse=True)
        
        return priorities[:3]  # Top 3 priorities
    
    def generate_budget_report(self, spending_data: Dict[str, float], 
                             monthly_income: float) -> str:
        """
        Generate a comprehensive budget analysis report
        
        Args:
            spending_data: Current spending breakdown
            monthly_income: Monthly gross income
            
        Returns:
            Formatted budget analysis report
        """
        
        analysis = self.analyze_spending_categories(spending_data, monthly_income)
        optimizations = self.generate_optimizations(spending_data, monthly_income)
        
        report = f"""
# Budget Analysis Report
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Summary
- **Monthly Income**: ${monthly_income:,.0f}
- **Total Spending**: ${analysis['total_spending']:,.0f}
- **Current Savings Rate**: {analysis['savings_rate']:.1f}%
- **Budget Health**: {analysis['overall_health'].title()}

## Category Analysis
"""
        
        for category, data in analysis['category_analysis'].items():
            status_emoji = "🟢" if data['status'] == "healthy" else "🟡" if data['status'] == "underspending" else "🔴"
            report += f"""
### {status_emoji} {category}
- **Amount**: ${data['amount']:,.0f} ({data['percentage']:.1f}% of income)
- **Benchmark**: {data['benchmark_percentage']:.1f}% of income
- **Status**: {data['status'].title()}
"""
        
        report += "\n## Top Optimization Opportunities\n"
        
        for opt in optimizations[:3]:
            report += f"""
### {opt['category']}
- **Strategy**: {opt['suggestion']}
- **Potential Monthly Savings**: ${opt['savings']:.0f}
- **Difficulty**: {opt['difficulty'].title()}
"""
        
        return report

# Example usage and testing
if __name__ == "__main__":
    # Example usage
    optimizer = BudgetOptimizer()
    
    # Sample spending data
    spending_data = {
        "Housing": 1800,
        "Food": 800,
        "Transportation": 400,
        "Utilities": 200,
        "Entertainment": 300,
        "Healthcare": 200,
        "Shopping": 400,
        "Other": 300
    }
    
    monthly_income = 6000
    
    # Generate analysis
    analysis = optimizer.analyze_spending_categories(spending_data, monthly_income)
    print(f"Budget Health: {analysis['overall_health']}")
    print(f"Savings Rate: {analysis['savings_rate']:.1f}%")
    
    # Generate optimizations
    optimizations = optimizer.generate_optimizations(spending_data, monthly_income)
    print(f"\nTop Optimization: {optimizations[0]['suggestion']}")
    print(f"Potential Savings: ${optimizations[0]['savings']:.0f}/month")
