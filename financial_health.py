#!/usr/bin/env python3
"""
Financial Health Scorer Module - WealthWise Personal Finance Platform

Comprehensive financial health assessment using multi-factor scoring methodology
similar to credit scoring but for overall financial wellness.

Features:
- 850-point scoring system across multiple financial dimensions
- Weighted factor analysis (net worth, cash flow, debt, emergency fund, etc.)
- Age-adjusted benchmarks and recommendations
- Trend analysis and improvement tracking
- Personalized action plans for score improvement
- Risk assessment and financial resilience scoring

Author: Bhavya Sheth
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import json
from enum import Enum

class FinancialHealthCategory(Enum):
    """Categories for financial health assessment"""
    NET_WORTH = "Net Worth"
    CASH_FLOW = "Cash Flow"
    EMERGENCY_FUND = "Emergency Fund"
    DEBT_MANAGEMENT = "Debt Management"
    INVESTMENT_ALLOCATION = "Investment Allocation"
    RETIREMENT_READINESS = "Retirement Readiness"
    INSURANCE_COVERAGE = "Insurance Coverage"
    FINANCIAL_HABITS = "Financial Habits"

class ScoreLevel(Enum):
    """Financial health score levels"""
    POOR = "Poor"
    FAIR = "Fair"
    GOOD = "Good"
    VERY_GOOD = "Very Good"
    EXCELLENT = "Excellent"

@dataclass
class FinancialHealthFactor:
    """Individual factor in financial health assessment"""
    category: FinancialHealthCategory
    current_score: float
    max_score: float
    weight: float
    description: str
    improvement_potential: float
    recommendations: List[str]

@dataclass
class FinancialHealthReport:
    """Comprehensive financial health report"""
    overall_score: float
    score_level: ScoreLevel
    factor_scores: List[FinancialHealthFactor]
    strengths: List[str]
    areas_for_improvement: List[str]
    action_plan: List[Dict[str, str]]
    peer_comparison: Dict[str, float]
    trend_analysis: Optional[Dict[str, List[float]]]

class FinancialHealthScorer:
    """
    Comprehensive financial health scoring engine using 850-point scale
    """
    
    def __init__(self):
        """Initialize financial health scorer with weights and benchmarks"""
        
        # Factor weights (total = 1.0)
        self.factor_weights = {
            FinancialHealthCategory.NET_WORTH: 0.25,
            FinancialHealthCategory.CASH_FLOW: 0.20,
            FinancialHealthCategory.EMERGENCY_FUND: 0.15,
            FinancialHealthCategory.DEBT_MANAGEMENT: 0.15,
            FinancialHealthCategory.INVESTMENT_ALLOCATION: 0.10,
            FinancialHealthCategory.RETIREMENT_READINESS: 0.10,
            FinancialHealthCategory.INSURANCE_COVERAGE: 0.03,
            FinancialHealthCategory.FINANCIAL_HABITS: 0.02
        }
        
        # Maximum points per category
        self.max_scores = {
            FinancialHealthCategory.NET_WORTH: 210,
            FinancialHealthCategory.CASH_FLOW: 170,
            FinancialHealthCategory.EMERGENCY_FUND: 130,
            FinancialHealthCategory.DEBT_MANAGEMENT: 130,
            FinancialHealthCategory.INVESTMENT_ALLOCATION: 85,
            FinancialHealthCategory.RETIREMENT_READINESS: 85,
            FinancialHealthCategory.INSURANCE_COVERAGE: 25,
            FinancialHealthCategory.FINANCIAL_HABITS: 15
        }
        
        # Age-based benchmarks for net worth (median by age group)
        self.net_worth_benchmarks = {
            25: 15000,   30: 50000,   35: 120000,  40: 250000,
            45: 400000,  50: 600000,  55: 900000,  60: 1200000,
            65: 1500000, 70: 1800000
        }
        
        # Emergency fund benchmarks (months of expenses)
        self.emergency_fund_benchmarks = {
            "minimal": 1,     # Poor
            "basic": 3,       # Fair  
            "good": 6,        # Good
            "excellent": 12   # Excellent
        }
        
        # Debt-to-income ratio benchmarks
        self.dti_benchmarks = {
            "excellent": 0.20,
            "good": 0.28,
            "fair": 0.36,
            "poor": 0.50
        }
        
        # Investment allocation benchmarks by age
        self.investment_benchmarks = {
            "young": {"stocks": 0.80, "bonds": 0.15, "other": 0.05},    # Under 35
            "middle": {"stocks": 0.70, "bonds": 0.25, "other": 0.05},   # 35-50
            "mature": {"stocks": 0.60, "bonds": 0.35, "other": 0.05}    # Over 50
        }
        
        # Score level thresholds
        self.score_thresholds = {
            ScoreLevel.POOR: (300, 550),
            ScoreLevel.FAIR: (550, 650),
            ScoreLevel.GOOD: (650, 750),
            ScoreLevel.VERY_GOOD: (750, 800),
            ScoreLevel.EXCELLENT: (800, 850)
        }
    
    def calculate_comprehensive_score(self, financial_profile: Dict[str, any]) -> FinancialHealthReport:
        """
        Calculate comprehensive financial health score
        
        Args:
            financial_profile: Complete financial profile data
            
        Returns:
            Comprehensive financial health report
        """
        
        factor_scores = []
        total_score = 0
        
        # Calculate each factor score
        factor_scores.append(self._score_net_worth(financial_profile))
        factor_scores.append(self._score_cash_flow(financial_profile))
        factor_scores.append(self._score_emergency_fund(financial_profile))
        factor_scores.append(self._score_debt_management(financial_profile))
        factor_scores.append(self._score_investment_allocation(financial_profile))
        factor_scores.append(self._score_retirement_readiness(financial_profile))
        factor_scores.append(self._score_insurance_coverage(financial_profile))
        factor_scores.append(self._score_financial_habits(financial_profile))
        
        # Calculate weighted total score
        for factor in factor_scores:
            weight = self.factor_weights[factor.category]
            total_score += factor.current_score * weight
        
        # Ensure score is within bounds
        overall_score = max(300, min(850, total_score))
        
        # Determine score level
        score_level = self._determine_score_level(overall_score)
        
        # Analyze strengths and weaknesses
        strengths = self._identify_strengths(factor_scores)
        areas_for_improvement = self._identify_improvements(factor_scores)
        
        # Generate action plan
        action_plan = self._generate_action_plan(factor_scores, financial_profile)
        
        # Peer comparison
        peer_comparison = self._calculate_peer_comparison(financial_profile, overall_score)
        
        return FinancialHealthReport(
            overall_score=overall_score,
            score_level=score_level,
            factor_scores=factor_scores,
            strengths=strengths,
            areas_for_improvement=areas_for_improvement,
            action_plan=action_plan,
            peer_comparison=peer_comparison,
            trend_analysis=None  # Would track over time
        )
    
    def calculate_score(self, profile: Dict[str, any]) -> float:
        """
        Calculate basic financial health score (backwards compatibility)
        
        Args:
            profile: Basic profile information
            
        Returns:
            Financial health score (300-850)
        """
        
        # Convert basic profile to comprehensive format
        financial_profile = {
            "age": profile.get("age", 35),
            "income": profile.get("income", 60000),
            "savings": profile.get("savings", 10000),
            "investments": profile.get("investments", 20000),
            "debts": profile.get("debts", 5000),
            "monthly_expenses": profile.get("monthly_expenses", 3500),
            "risk_tolerance": profile.get("risk_tolerance", "Moderate"),
            "has_emergency_fund": True,
            "has_retirement_plan": True,
            "has_insurance": True
        }
        
        report = self.calculate_comprehensive_score(financial_profile)
        return report.overall_score
    
    def _score_net_worth(self, profile: Dict[str, any]) -> FinancialHealthFactor:
        """Score net worth component"""
        
        age = profile.get("age", 35)
        savings = profile.get("savings", 0)
        investments = profile.get("investments", 0)
        debts = profile.get("debts", 0)
        
        net_worth = savings + investments - debts
        
        # Get age-appropriate benchmark
        benchmark = self._get_age_benchmark(age, self.net_worth_benchmarks)
        
        # Calculate score based on ratio to benchmark
        if net_worth <= 0:
            score = 50
        elif net_worth >= benchmark * 2:
            score = 210  # Maximum score
        elif net_worth >= benchmark:
            # Linear interpolation between benchmark and 2x benchmark
            excess_ratio = (net_worth - benchmark) / benchmark
            score = 150 + (excess_ratio * 60)
        else:
            # Below benchmark
            ratio = net_worth / benchmark if benchmark > 0 else 0
            score = 50 + (ratio * 100)
        
        score = max(50, min(210, score))
        
        # Generate recommendations
        recommendations = []
        if net_worth < benchmark * 0.5:
            recommendations.append("Focus on increasing savings rate to build net worth")
        if net_worth < 0:
            recommendations.append("Prioritize debt reduction to achieve positive net worth")
        if net_worth > benchmark:
            recommendations.append("Consider diversifying assets beyond cash and investments")
        
        return FinancialHealthFactor(
            category=FinancialHealthCategory.NET_WORTH,
            current_score=score,
            max_score=210,
            weight=self.factor_weights[FinancialHealthCategory.NET_WORTH],
            description=f"Net worth of ${net_worth:,.0f} vs. age benchmark of ${benchmark:,.0f}",
            improvement_potential=210 - score,
            recommendations=recommendations
        )
    
    def _score_cash_flow(self, profile: Dict[str, any]) -> FinancialHealthFactor:
        """Score cash flow management"""
        
        income = profile.get("income", 60000)
        monthly_expenses = profile.get("monthly_expenses", 3500)
        monthly_income = income / 12
        
        # Calculate savings rate
        monthly_surplus = monthly_income - monthly_expenses
        savings_rate = (monthly_surplus / monthly_income) * 100 if monthly_income > 0 else 0
        
        # Score based on savings rate
        if savings_rate >= 30:
            score = 170  # Excellent
        elif savings_rate >= 20:
            score = 140  # Very good
        elif savings_rate >= 10:
            score = 100  # Good
        elif savings_rate >= 5:
            score = 70   # Fair
        elif savings_rate >= 0:
            score = 50   # Poor but positive
        else:
            score = 25   # Negative cash flow
        
        # Generate recommendations
        recommendations = []
        if savings_rate < 10:
            recommendations.append("Increase savings rate to at least 10% of income")
        if savings_rate < 0:
            recommendations.append("Reduce expenses to achieve positive cash flow")
        if savings_rate > 25:
            recommendations.append("Excellent savings rate - consider increasing investments")
        
        return FinancialHealthFactor(
            category=FinancialHealthCategory.CASH_FLOW,
            current_score=score,
            max_score=170,
            weight=self.factor_weights[FinancialHealthCategory.CASH_FLOW],
            description=f"Savings rate of {savings_rate:.1f}% ({monthly_surplus:+.0f}/month)",
            improvement_potential=170 - score,
            recommendations=recommendations
        )
    
    def _score_emergency_fund(self, profile: Dict[str, any]) -> FinancialHealthFactor:
        """Score emergency fund adequacy"""
        
        savings = profile.get("savings", 0)
        monthly_expenses = profile.get("monthly_expenses", 3500)
        
        # Calculate months of expenses covered
        months_covered = savings / monthly_expenses if monthly_expenses > 0 else 0
        
        # Score based on emergency fund coverage
        if months_covered >= 12:
            score = 130  # Excellent - 12+ months
        elif months_covered >= 6:
            score = 110  # Very good - 6-12 months
        elif months_covered >= 3:
            score = 80   # Good - 3-6 months
        elif months_covered >= 1:
            score = 50   # Fair - 1-3 months
        else:
            score = 20   # Poor - Less than 1 month
        
        # Generate recommendations
        recommendations = []
        if months_covered < 3:
            recommendations.append("Build emergency fund to cover 3-6 months of expenses")
        elif months_covered < 6:
            recommendations.append("Increase emergency fund to 6 months of expenses")
        if months_covered > 12:
            recommendations.append("Consider investing excess emergency funds for growth")
        
        return FinancialHealthFactor(
            category=FinancialHealthCategory.EMERGENCY_FUND,
            current_score=score,
            max_score=130,
            weight=self.factor_weights[FinancialHealthCategory.EMERGENCY_FUND],
            description=f"Emergency fund covers {months_covered:.1f} months of expenses",
            improvement_potential=130 - score,
            recommendations=recommendations
        )
    
    def _score_debt_management(self, profile: Dict[str, any]) -> FinancialHealthFactor:
        """Score debt management effectiveness"""
        
        income = profile.get("income", 60000)
        debts = profile.get("debts", 0)
        monthly_income = income / 12
        
        # Estimate monthly debt payments (assume 3% of balance)
        estimated_monthly_payments = debts * 0.03
        debt_to_income_ratio = estimated_monthly_payments / monthly_income if monthly_income > 0 else 0
        
        # Score based on debt-to-income ratio
        if debt_to_income_ratio == 0:
            score = 130  # Debt-free
        elif debt_to_income_ratio <= 0.20:
            score = 110  # Excellent debt management
        elif debt_to_income_ratio <= 0.28:
            score = 90   # Good debt management
        elif debt_to_income_ratio <= 0.36:
            score = 70   # Fair debt management
        elif debt_to_income_ratio <= 0.50:
            score = 50   # Poor debt management
        else:
            score = 25   # Very poor debt management
        
        # Generate recommendations
        recommendations = []
        if debt_to_income_ratio > 0.36:
            recommendations.append("Reduce debt-to-income ratio below 36%")
        if debt_to_income_ratio > 0.20:
            recommendations.append("Focus on paying down high-interest debt first")
        if debts == 0:
            recommendations.append("Maintain debt-free status and avoid unnecessary borrowing")
        
        return FinancialHealthFactor(
            category=FinancialHealthCategory.DEBT_MANAGEMENT,
            current_score=score,
            max_score=130,
            weight=self.factor_weights[FinancialHealthCategory.DEBT_MANAGEMENT],
            description=f"Debt-to-income ratio of {debt_to_income_ratio:.1%}",
            improvement_potential=130 - score,
            recommendations=recommendations
        )
    
    def _score_investment_allocation(self, profile: Dict[str, any]) -> FinancialHealthFactor:
        """Score investment portfolio allocation"""
        
        age = profile.get("age", 35)
        investments = profile.get("investments", 0)
        savings = profile.get("savings", 0)
        risk_tolerance = profile.get("risk_tolerance", "Moderate")
        
        total_assets = investments + savings
        investment_ratio = investments / total_assets if total_assets > 0 else 0
        
        # Determine age category for benchmarks
        if age < 35:
            age_category = "young"
            target_investment_ratio = 0.80
        elif age < 50:
            age_category = "middle"
            target_investment_ratio = 0.70
        else:
            age_category = "mature"
            target_investment_ratio = 0.60
        
        # Adjust for risk tolerance
        if risk_tolerance == "Conservative":
            target_investment_ratio *= 0.8
        elif risk_tolerance == "Aggressive":
            target_investment_ratio *= 1.2
        
        target_investment_ratio = min(0.9, target_investment_ratio)
        
        # Score based on how close to optimal allocation
        if total_assets == 0:
            score = 20
        else:
            deviation = abs(investment_ratio - target_investment_ratio)
            if deviation <= 0.10:
                score = 85  # Within 10% of target
            elif deviation <= 0.20:
                score = 65  # Within 20% of target
            elif deviation <= 0.30:
                score = 45  # Within 30% of target
            else:
                score = 25  # More than 30% deviation
        
        # Generate recommendations
        recommendations = []
        if investment_ratio < target_investment_ratio - 0.10:
            recommendations.append(f"Increase investment allocation to ~{target_investment_ratio:.0%} for your age")
        elif investment_ratio > target_investment_ratio + 0.10:
            recommendations.append("Consider more conservative allocation as you approach retirement")
        if total_assets == 0:
            recommendations.append("Start building investment portfolio for long-term growth")
        
        return FinancialHealthFactor(
            category=FinancialHealthCategory.INVESTMENT_ALLOCATION,
            current_score=score,
            max_score=85,
            weight=self.factor_weights[FinancialHealthCategory.INVESTMENT_ALLOCATION],
            description=f"Investment allocation: {investment_ratio:.0%} (target: {target_investment_ratio:.0%})",
            improvement_potential=85 - score,
            recommendations=recommendations
        )
    
    def _score_retirement_readiness(self, profile: Dict[str, any]) -> FinancialHealthFactor:
        """Score retirement planning readiness"""
        
        age = profile.get("age", 35)
        income = profile.get("income", 60000)
        investments = profile.get("investments", 0)
        
        # Rule of thumb: should have 1x income saved by 30, 3x by 40, etc.
        years_working = max(1, age - 22)  # Assume started working at 22
        target_multiplier = max(1, (age - 22) / 10)  # Rough target
        target_retirement_savings = income * target_multiplier
        
        # Calculate score based on progress toward target
        if investments >= target_retirement_savings * 1.5:
            score = 85  # Ahead of target
        elif investments >= target_retirement_savings:
            score = 70  # On target
        elif investments >= target_retirement_savings * 0.75:
            score = 55  # Close to target
        elif investments >= target_retirement_savings * 0.5:
            score = 40  # Behind target
        else:
            score = 20  # Far behind target
        
        # Generate recommendations
        recommendations = []
        if investments < target_retirement_savings * 0.5:
            recommendations.append("Significantly increase retirement savings contributions")
        elif investments < target_retirement_savings:
            recommendations.append("Increase retirement contributions to catch up to target")
        if age > 50 and investments < income * 5:
            recommendations.append("Consider catch-up contributions if eligible")
        
        return FinancialHealthFactor(
            category=FinancialHealthCategory.RETIREMENT_READINESS,
            current_score=score,
            max_score=85,
            weight=self.factor_weights[FinancialHealthCategory.RETIREMENT_READINESS],
            description=f"Retirement savings: ${investments:,.0f} (target: ${target_retirement_savings:,.0f})",
            improvement_potential=85 - score,
            recommendations=recommendations
        )
    
    def _score_insurance_coverage(self, profile: Dict[str, any]) -> FinancialHealthFactor:
        """Score insurance coverage adequacy"""
        
        has_health = profile.get("has_health_insurance", True)
        has_disability = profile.get("has_disability_insurance", False)
        has_life = profile.get("has_life_insurance", False)
        age = profile.get("age", 35)
        income = profile.get("income", 60000)
        
        score = 0
        
        # Health insurance (most critical)
        if has_health:
            score += 15
        
        # Disability insurance (important for income earners)
        if has_disability:
            score += 5
        elif age < 65 and income > 30000:
            score += 0  # No points if missing and needed
        
        # Life insurance (important if dependents)
        if has_life:
            score += 5
        
        score = min(25, score)
        
        # Generate recommendations
        recommendations = []
        if not has_health:
            recommendations.append("Obtain health insurance immediately - critical protection")
        if not has_disability and age < 65:
            recommendations.append("Consider disability insurance to protect your income")
        if not has_life and age < 60:
            recommendations.append("Evaluate need for life insurance based on dependents")
        
        return FinancialHealthFactor(
            category=FinancialHealthCategory.INSURANCE_COVERAGE,
            current_score=score,
            max_score=25,
            weight=self.factor_weights[FinancialHealthCategory.INSURANCE_COVERAGE],
            description=f"Insurance coverage: Health({has_health}), Disability({has_disability}), Life({has_life})",
            improvement_potential=25 - score,
            recommendations=recommendations
        )
    
    def _score_financial_habits(self, profile: Dict[str, any]) -> FinancialHealthFactor:
        """Score financial habits and behaviors"""
        
        has_budget = profile.get("has_budget", False)
        tracks_expenses = profile.get("tracks_expenses", False)
        has_goals = profile.get("has_financial_goals", True)
        reviews_finances = profile.get("reviews_finances_regularly", False)
        
        score = 0
        
        if has_budget:
            score += 4
        if tracks_expenses:
            score += 4
        if has_goals:
            score += 4
        if reviews_finances:
            score += 3
        
        score = min(15, score)
        
        # Generate recommendations
        recommendations = []
        if not has_budget:
            recommendations.append("Create and maintain a monthly budget")
        if not tracks_expenses:
            recommendations.append("Track expenses to understand spending patterns")
        if not has_goals:
            recommendations.append("Set specific financial goals and timelines")
        if not reviews_finances:
            recommendations.append("Review finances monthly and adjust plans as needed")
        
        return FinancialHealthFactor(
            category=FinancialHealthCategory.FINANCIAL_HABITS,
            current_score=score,
            max_score=15,
            weight=self.factor_weights[FinancialHealthCategory.FINANCIAL_HABITS],
            description="Financial habits and planning behaviors",
            improvement_potential=15 - score,
            recommendations=recommendations
        )
    
    def _get_age_benchmark(self, age: int, benchmarks: Dict[int, float]) -> float:
        """Get age-appropriate benchmark through interpolation"""
        
        ages = sorted(benchmarks.keys())
        
        if age <= ages[0]:
            return benchmarks[ages[0]]
        elif age >= ages[-1]:
            return benchmarks[ages[-1]]
        else:
            # Find surrounding ages and interpolate
            for i in range(len(ages) - 1):
                if ages[i] <= age <= ages[i + 1]:
                    # Linear interpolation
                    weight = (age - ages[i]) / (ages[i + 1] - ages[i])
                    return benchmarks[ages[i]] + weight * (benchmarks[ages[i + 1]] - benchmarks[ages[i]])
        
        return benchmarks[35]  # Default fallback
    
    def _determine_score_level(self, score: float) -> ScoreLevel:
        """Determine score level from numerical score"""
        
        for level, (min_score, max_score) in self.score_thresholds.items():
            if min_score <= score <= max_score:
                return level
        
        return ScoreLevel.POOR  # Fallback
    
    def _identify_strengths(self, factor_scores: List[FinancialHealthFactor]) -> List[str]:
        """Identify top financial strengths"""
        
        strengths = []
        
        for factor in factor_scores:
            # Consider a strength if score is 80%+ of maximum
            if factor.current_score >= factor.max_score * 0.8:
                strengths.append(f"Strong {factor.category.value.lower()}")
        
        return strengths[:3]  # Top 3 strengths
    
    def _identify_improvements(self, factor_scores: List[FinancialHealthFactor]) -> List[str]:
        """Identify areas needing improvement"""
        
        # Sort by improvement potential
        sorted_factors = sorted(factor_scores, key=lambda x: x.improvement_potential, reverse=True)
        
        improvements = []
        for factor in sorted_factors[:3]:  # Top 3 improvement areas
            if factor.improvement_potential > factor.max_score * 0.2:  # 20%+ improvement possible
                improvements.append(factor.category.value)
        
        return improvements
    
    def _generate_action_plan(self, factor_scores: List[FinancialHealthFactor], 
                            profile: Dict[str, any]) -> List[Dict[str, str]]:
        """Generate prioritized action plan"""
        
        actions = []
        
        # Sort factors by improvement potential weighted by importance
        weighted_potential = []
        for factor in factor_scores:
            weight = self.factor_weights[factor.category]
            weighted_score = factor.improvement_potential * weight
            weighted_potential.append((factor, weighted_score))
        
        weighted_potential.sort(key=lambda x: x[1], reverse=True)
        
        # Generate top 5 actions
        for factor, potential in weighted_potential[:5]:
            if factor.recommendations:
                actions.append({
                    "category": factor.category.value,
                    "action": factor.recommendations[0],  # Primary recommendation
                    "priority": "High" if potential > 20 else "Medium" if potential > 10 else "Low",
                    "impact": f"Could improve score by up to {factor.improvement_potential:.0f} points"
                })
        
        return actions
    
    def _calculate_peer_comparison(self, profile: Dict[str, any], score: float) -> Dict[str, float]:
        """Calculate how score compares to peer groups"""
        
        age = profile.get("age", 35)
        income = profile.get("income", 60000)
        
        # Simplified peer comparison (would use real data in production)
        peer_percentile = min(95, max(5, (score - 300) / 550 * 100))
        
        return {
            "overall_percentile": peer_percentile,
            "age_group_percentile": peer_percentile + np.random.normal(0, 5),  # Simulate variation
            "income_group_percentile": peer_percentile + np.random.normal(0, 5),
            "score": score
        }

# Example usage and testing
if __name__ == "__main__":
    # Example usage
    scorer = FinancialHealthScorer()
    
    # Sample profile
    sample_profile = {
        "age": 35,
        "income": 75000,
        "savings": 25000,
        "investments": 50000,
        "debts": 15000,
        "monthly_expenses": 4500,
        "risk_tolerance": "Moderate",
        "has_health_insurance": True,
        "has_disability_insurance": True,
        "has_life_insurance": False,
        "has_budget": True,
        "tracks_expenses": True,
        "has_financial_goals": True,
        "reviews_finances_regularly": True
    }
    
    # Calculate comprehensive score
    report = scorer.calculate_comprehensive_score(sample_profile)
    
    print(f"Overall Financial Health Score: {report.overall_score:.0f}")
    print(f"Score Level: {report.score_level.value}")
    print(f"Peer Percentile: {report.peer_comparison['overall_percentile']:.0f}%")
    
    print("\nTop Strengths:")
    for strength in report.strengths:
        print(f"  • {strength}")
    
    print("\nAreas for Improvement:")
    for area in report.areas_for_improvement:
        print(f"  • {area}")
    
    print("\nAction Plan:")
    for action in report.action_plan[:3]:
        print(f"  • {action['action']} (Priority: {action['priority']})")
