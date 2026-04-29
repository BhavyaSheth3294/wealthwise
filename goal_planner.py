#!/usr/bin/env python3
"""
Goal Planner Module - WealthWise Personal Finance Platform

Intelligent goal-based financial planning with optimization algorithms,
timeline management, and automated savings strategies.

Features:
- Multi-goal prioritization and optimization
- Timeline-based savings calculations  
- Goal conflict resolution and trade-off analysis
- Automated allocation recommendations
- Progress tracking and milestone management
- Risk-adjusted goal planning with scenario analysis

Author: Bhavya Sheth
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import json
from enum import Enum
import math

class GoalType(Enum):
    """Types of financial goals"""
    EMERGENCY_FUND = "Emergency Fund"
    HOME_PURCHASE = "Home Purchase"
    EDUCATION = "Education"
    VACATION = "Vacation"
    RETIREMENT = "Retirement"
    DEBT_PAYOFF = "Debt Payoff"
    BUSINESS_INVESTMENT = "Business Investment"
    CAR_PURCHASE = "Car Purchase"
    WEDDING = "Wedding"
    OTHER = "Other"

class GoalPriority(Enum):
    """Goal priority levels"""
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class GoalStatus(Enum):
    """Goal achievement status"""
    NOT_STARTED = "Not Started"
    IN_PROGRESS = "In Progress"
    ON_TRACK = "On Track"
    BEHIND = "Behind"
    AHEAD = "Ahead"
    COMPLETED = "Completed"

@dataclass
class FinancialGoal:
    """Comprehensive financial goal data structure"""
    id: str
    name: str
    goal_type: GoalType
    target_amount: float
    current_savings: float
    target_date: datetime
    priority: GoalPriority
    is_flexible: bool = True
    minimum_amount: Optional[float] = None
    inflation_adjust: bool = True
    risk_tolerance: str = "Medium"
    notes: str = ""

@dataclass
class GoalAnalysis:
    """Analysis results for a financial goal"""
    goal: FinancialGoal
    monthly_required: float
    probability_of_success: float
    shortfall_risk: float
    recommended_allocation: float
    milestones: List[Dict[str, any]]
    status: GoalStatus
    time_to_completion: int  # months
    alternative_timelines: List[Dict[str, any]]

@dataclass
class GoalOptimizationResult:
    """Result of goal portfolio optimization"""
    total_monthly_required: float
    allocations: Dict[str, float]
    conflicts: List[Dict[str, any]]
    recommendations: List[str]
    success_probability: float
    alternative_scenarios: List[Dict[str, any]]

class GoalPlanner:
    """
    Advanced goal-based financial planning engine
    """
    
    def __init__(self):
        """Initialize goal planner with optimization parameters"""
        
        # Goal type characteristics for planning
        self.goal_characteristics = {
            GoalType.EMERGENCY_FUND: {
                "typical_timeline_months": 12,
                "flexibility": 0.2,
                "inflation_sensitive": True,
                "risk_tolerance": "Low",
                "priority_weight": 1.0
            },
            GoalType.HOME_PURCHASE: {
                "typical_timeline_months": 36,
                "flexibility": 0.4,
                "inflation_sensitive": True,
                "risk_tolerance": "Medium",
                "priority_weight": 0.9
            },
            GoalType.EDUCATION: {
                "typical_timeline_months": 48,
                "flexibility": 0.3,
                "inflation_sensitive": True,
                "risk_tolerance": "Medium",
                "priority_weight": 0.8
            },
            GoalType.VACATION: {
                "typical_timeline_months": 12,
                "flexibility": 0.7,
                "inflation_sensitive": False,
                "risk_tolerance": "High",
                "priority_weight": 0.3
            },
            GoalType.RETIREMENT: {
                "typical_timeline_months": 360,
                "flexibility": 0.5,
                "inflation_sensitive": True,
                "risk_tolerance": "Medium",
                "priority_weight": 1.0
            },
            GoalType.DEBT_PAYOFF: {
                "typical_timeline_months": 24,
                "flexibility": 0.2,
                "inflation_sensitive": False,
                "risk_tolerance": "Low",
                "priority_weight": 1.0
            }
        }
        
        # Priority weights for optimization
        self.priority_weights = {
            GoalPriority.CRITICAL: 1.0,
            GoalPriority.HIGH: 0.8,
            GoalPriority.MEDIUM: 0.6,
            GoalPriority.LOW: 0.4
        }
        
        # Risk-adjusted return expectations
        self.return_expectations = {
            "Low": 0.02,      # Conservative/Cash
            "Medium": 0.06,   # Balanced portfolio
            "High": 0.08      # Aggressive growth
        }
        
        # Inflation assumptions
        self.inflation_rate = 0.025  # 2.5% annual inflation
        
        # Success probability thresholds
        self.success_thresholds = {
            "high": 0.85,
            "medium": 0.70,
            "low": 0.55
        }
    
    def analyze_goal(self, goal: FinancialGoal, monthly_income: float,
                    current_monthly_savings: float = 0) -> GoalAnalysis:
        """
        Comprehensive analysis of a single financial goal
        
        Args:
            goal: Financial goal to analyze
            monthly_income: Current monthly income
            current_monthly_savings: Current monthly savings rate
            
        Returns:
            Detailed goal analysis with recommendations
        """
        
        # Calculate time components
        months_remaining = max(1, (goal.target_date - datetime.now()).days / 30)
        years_remaining = months_remaining / 12
        
        # Adjust target for inflation if needed
        if goal.inflation_adjust:
            inflation_factor = (1 + self.inflation_rate) ** years_remaining
            adjusted_target = goal.target_amount * inflation_factor
        else:
            adjusted_target = goal.target_amount
        
        # Calculate remaining amount needed
        remaining_needed = adjusted_target - goal.current_savings
        
        # Get expected return based on risk tolerance and timeline
        expected_return = self._get_expected_return(goal.risk_tolerance, years_remaining)
        
        # Calculate required monthly savings using future value formula
        if remaining_needed <= 0:
            monthly_required = 0
            probability_of_success = 1.0
        else:
            monthly_required = self._calculate_monthly_payment(
                remaining_needed, expected_return / 12, months_remaining
            )
            
            # Assess probability of success
            probability_of_success = self._calculate_success_probability(
                monthly_required, monthly_income, current_monthly_savings
            )
        
        # Calculate shortfall risk
        shortfall_risk = 1 - probability_of_success
        
        # Determine status
        status = self._determine_goal_status(goal, monthly_required, monthly_income)
        
        # Generate milestones
        milestones = self._generate_milestones(goal, adjusted_target, years_remaining)
        
        # Calculate recommended allocation percentage
        recommended_allocation = min(0.3, monthly_required / monthly_income) if monthly_income > 0 else 0
        
        # Generate alternative timelines
        alternative_timelines = self._generate_alternative_timelines(
            goal, remaining_needed, monthly_income
        )
        
        return GoalAnalysis(
            goal=goal,
            monthly_required=monthly_required,
            probability_of_success=probability_of_success,
            shortfall_risk=shortfall_risk,
            recommended_allocation=recommended_allocation,
            milestones=milestones,
            status=status,
            time_to_completion=int(months_remaining),
            alternative_timelines=alternative_timelines
        )
    
    def analyze_goals(self, goals: List[FinancialGoal]) -> Dict[str, any]:
        """
        Analyze multiple goals and generate optimized allocation plan
        
        Args:
            goals: List of financial goals
            
        Returns:
            Analysis with optimized allocations and recommendations
        """
        
        if not goals:
            return {"error": "No goals provided"}
        
        total_monthly_required = 0
        goal_analyses = {}
        
        # Analyze each goal individually
        for goal in goals:
            analysis = self.analyze_goal(goal, 6000)  # Default income for analysis
            goal_analyses[goal.id] = analysis
            total_monthly_required += analysis.monthly_required
        
        # Calculate recommended allocations based on priority
        allocations = self._optimize_goal_allocations(goals, goal_analyses)
        
        # Identify conflicts and trade-offs
        conflicts = self._identify_goal_conflicts(goals, goal_analyses)
        
        # Generate recommendations
        recommendations = self._generate_portfolio_recommendations(
            goals, goal_analyses, total_monthly_required
        )
        
        return {
            "total_monthly_required": total_monthly_required,
            "goal_analyses": goal_analyses,
            "recommended_allocations": allocations,
            "conflicts": conflicts,
            "recommendations": recommendations,
            "summary": self._generate_portfolio_summary(goals, goal_analyses)
        }
    
    def optimize_goal_timeline(self, goal: FinancialGoal, available_monthly: float,
                             constraints: Dict[str, any] = None) -> Dict[str, any]:
        """
        Optimize goal timeline given budget constraints
        
        Args:
            goal: Financial goal to optimize
            available_monthly: Available monthly savings
            constraints: Additional constraints (min/max timeline, etc.)
            
        Returns:
            Optimized timeline and strategies
        """
        
        constraints = constraints or {}
        min_months = constraints.get("min_timeline_months", 6)
        max_months = constraints.get("max_timeline_months", 120)
        
        # Calculate different timeline scenarios
        scenarios = []
        
        for months in range(min_months, max_months + 1, 6):  # Test every 6 months
            years = months / 12
            expected_return = self._get_expected_return(goal.risk_tolerance, years)
            
            # Calculate future value with available monthly payment
            if expected_return > 0:
                monthly_rate = expected_return / 12
                future_value = (available_monthly * 
                               ((1 + monthly_rate) ** months - 1) / monthly_rate)
            else:
                future_value = available_monthly * months
            
            future_value += goal.current_savings * ((1 + expected_return) ** years)
            
            # Adjust target for inflation
            if goal.inflation_adjust:
                adjusted_target = goal.target_amount * ((1 + self.inflation_rate) ** years)
            else:
                adjusted_target = goal.target_amount
            
            scenario = {
                "timeline_months": months,
                "target_date": datetime.now() + timedelta(days=months * 30),
                "adjusted_target": adjusted_target,
                "projected_value": future_value,
                "shortfall": max(0, adjusted_target - future_value),
                "success_probability": min(1.0, future_value / adjusted_target),
                "monthly_savings": available_monthly
            }
            
            scenarios.append(scenario)
        
        # Find optimal scenario (highest success probability)
        optimal_scenario = max(scenarios, key=lambda x: x["success_probability"])
        
        # Generate recommendations based on optimal scenario
        recommendations = []
        
        if optimal_scenario["success_probability"] < 0.8:
            recommendations.append("Consider increasing monthly savings or extending timeline")
        
        if optimal_scenario["shortfall"] > goal.target_amount * 0.1:
            recommendations.append("Significant shortfall projected - review goal or increase savings")
        
        return {
            "optimal_scenario": optimal_scenario,
            "all_scenarios": scenarios[:5],  # Return top 5 scenarios
            "recommendations": recommendations,
            "feasibility_score": optimal_scenario["success_probability"]
        }
    
    def generate_savings_strategy(self, goals: List[FinancialGoal], 
                                total_budget: float) -> Dict[str, any]:
        """
        Generate comprehensive savings strategy for multiple goals
        
        Args:
            goals: List of financial goals
            total_budget: Total monthly savings budget
            
        Returns:
            Detailed savings strategy with allocations
        """
        
        if total_budget <= 0:
            return {"error": "No savings budget available"}
        
        # Sort goals by priority and urgency
        sorted_goals = self._prioritize_goals(goals)
        
        # Calculate required savings for each goal
        goal_requirements = {}
        total_required = 0
        
        for goal in sorted_goals:
            analysis = self.analyze_goal(goal, total_budget * 12)  # Annualize for analysis
            goal_requirements[goal.id] = {
                "goal": goal,
                "analysis": analysis,
                "monthly_required": analysis.monthly_required
            }
            total_required += analysis.monthly_required
        
        # Strategy based on budget vs requirements
        if total_required <= total_budget:
            # Budget sufficient for all goals
            strategy = self._generate_sufficient_budget_strategy(
                goal_requirements, total_budget
            )
        else:
            # Budget insufficient - need optimization
            strategy = self._generate_constrained_budget_strategy(
                goal_requirements, total_budget
            )
        
        return strategy
    
    def track_goal_progress(self, goal: FinancialGoal, 
                          progress_history: List[Dict[str, any]]) -> Dict[str, any]:
        """
        Track and analyze goal progress over time
        
        Args:
            goal: Financial goal being tracked
            progress_history: Historical progress data
            
        Returns:
            Progress analysis with projections
        """
        
        if not progress_history:
            return {"error": "No progress history provided"}
        
        # Sort history by date
        sorted_history = sorted(progress_history, key=lambda x: x["date"])
        
        # Calculate progress metrics
        current_amount = sorted_history[-1]["amount"]
        progress_percentage = (current_amount / goal.target_amount) * 100
        
        # Calculate velocity (rate of progress)
        if len(sorted_history) >= 2:
            time_diff = (sorted_history[-1]["date"] - sorted_history[0]["date"]).days / 30
            amount_diff = sorted_history[-1]["amount"] - sorted_history[0]["amount"]
            monthly_velocity = amount_diff / time_diff if time_diff > 0 else 0
        else:
            monthly_velocity = 0
        
        # Project completion date based on current velocity
        if monthly_velocity > 0:
            remaining_amount = goal.target_amount - current_amount
            months_to_completion = remaining_amount / monthly_velocity
            projected_completion = datetime.now() + timedelta(days=months_to_completion * 30)
        else:
            projected_completion = None
        
        # Calculate if on track
        days_remaining = (goal.target_date - datetime.now()).days
        months_remaining = days_remaining / 30
        required_monthly = (goal.target_amount - current_amount) / months_remaining if months_remaining > 0 else 0
        
        on_track = monthly_velocity >= required_monthly * 0.9  # 90% threshold
        
        # Generate insights
        insights = []
        
        if on_track:
            insights.append("Goal is on track for completion by target date")
        else:
            shortfall = required_monthly - monthly_velocity
            insights.append(f"Need to increase monthly savings by ${shortfall:.0f} to stay on track")
        
        if monthly_velocity > required_monthly * 1.1:
            excess = monthly_velocity - required_monthly
            insights.append(f"Ahead of schedule - could reduce monthly savings by ${excess:.0f}")
        
        return {
            "current_amount": current_amount,
            "target_amount": goal.target_amount,
            "progress_percentage": progress_percentage,
            "monthly_velocity": monthly_velocity,
            "required_monthly": required_monthly,
            "projected_completion": projected_completion,
            "on_track": on_track,
            "days_remaining": days_remaining,
            "insights": insights,
            "recommendation": self._generate_progress_recommendation(
                goal, monthly_velocity, required_monthly
            )
        }
    
    def _get_expected_return(self, risk_tolerance: str, years: float) -> float:
        """Get expected return based on risk tolerance and timeline"""
        
        base_return = self.return_expectations.get(risk_tolerance, 0.06)
        
        # Adjust for timeline (longer timeline = potentially higher returns)
        if years < 1:
            # Short timeline - use conservative approach
            return min(base_return, 0.03)
        elif years < 3:
            # Medium timeline - moderate adjustment
            return base_return * 0.8
        else:
            # Long timeline - full return potential
            return base_return
    
    def _calculate_monthly_payment(self, pv: float, rate: float, nper: int) -> float:
        """Calculate required monthly payment for future value goal"""
        
        if rate == 0:
            return pv / nper if nper > 0 else pv
        
        if nper <= 0:
            return pv
        
        # PMT formula for future value
        return pv / (((1 + rate) ** nper - 1) / rate)
    
    def _calculate_success_probability(self, monthly_required: float, 
                                     monthly_income: float, 
                                     current_savings: float) -> float:
        """Calculate probability of successfully achieving goal"""
        
        if monthly_income <= 0:
            return 0.0
        
        # Calculate affordability ratio
        affordability = monthly_required / monthly_income
        
        # Adjust based on current savings rate
        current_rate = current_savings / monthly_income if monthly_income > 0 else 0
        
        # Base probability on affordability
        if affordability <= 0.1:  # 10% of income
            base_prob = 0.9
        elif affordability <= 0.2:  # 20% of income
            base_prob = 0.7
        elif affordability <= 0.3:  # 30% of income
            base_prob = 0.5
        else:
            base_prob = 0.2
        
        # Adjust based on current savings habits
        if current_rate >= affordability:
            base_prob = min(1.0, base_prob + 0.1)
        
        return base_prob
    
    def _determine_goal_status(self, goal: FinancialGoal, monthly_required: float,
                              monthly_income: float) -> GoalStatus:
        """Determine current status of goal"""
        
        progress_ratio = goal.current_savings / goal.target_amount
        days_remaining = (goal.target_date - datetime.now()).days
        
        if progress_ratio >= 1.0:
            return GoalStatus.COMPLETED
        elif days_remaining <= 0:
            return GoalStatus.BEHIND
        elif progress_ratio <= 0.01:
            return GoalStatus.NOT_STARTED
        
        # Check if on track based on time elapsed vs progress
        total_days = (goal.target_date - (goal.target_date - timedelta(days=365))).days  # Assume 1 year planning
        days_elapsed = total_days - days_remaining
        expected_progress = days_elapsed / total_days if total_days > 0 else 0
        
        if progress_ratio >= expected_progress * 1.1:
            return GoalStatus.AHEAD
        elif progress_ratio >= expected_progress * 0.9:
            return GoalStatus.ON_TRACK
        else:
            return GoalStatus.BEHIND
    
    def _generate_milestones(self, goal: FinancialGoal, target_amount: float,
                           years_remaining: float) -> List[Dict[str, any]]:
        """Generate milestone checkpoints for goal"""
        
        milestones = []
        
        # Generate quarterly milestones
        quarters = max(1, int(years_remaining * 4))
        
        for quarter in range(1, min(quarters + 1, 13)):  # Max 3 years of milestones
            milestone_date = datetime.now() + timedelta(days=quarter * 90)
            progress_expected = quarter / quarters
            target_amount_milestone = goal.current_savings + (target_amount - goal.current_savings) * progress_expected
            
            milestones.append({
                "quarter": quarter,
                "date": milestone_date,
                "target_amount": target_amount_milestone,
                "progress_percentage": progress_expected * 100,
                "description": f"Q{quarter} checkpoint: ${target_amount_milestone:,.0f}"
            })
        
        return milestones[:8]  # Return first 8 milestones
    
    def _generate_alternative_timelines(self, goal: FinancialGoal, remaining_needed: float,
                                      monthly_income: float) -> List[Dict[str, any]]:
        """Generate alternative timeline scenarios"""
        
        alternatives = []
        
        # Current timeline
        original_months = (goal.target_date - datetime.now()).days / 30
        
        # Generate 3 alternative timelines
        timeline_multipliers = [0.75, 1.25, 1.5]
        
        for multiplier in timeline_multipliers:
            new_months = int(original_months * multiplier)
            new_target_date = datetime.now() + timedelta(days=new_months * 30)
            
            # Calculate required monthly savings for this timeline
            years = new_months / 12
            expected_return = self._get_expected_return(goal.risk_tolerance, years)
            
            if expected_return > 0:
                monthly_required = self._calculate_monthly_payment(
                    remaining_needed, expected_return / 12, new_months
                )
            else:
                monthly_required = remaining_needed / new_months if new_months > 0 else remaining_needed
            
            # Calculate affordability
            affordability = monthly_required / monthly_income if monthly_income > 0 else 1
            
            alternatives.append({
                "timeline_months": new_months,
                "target_date": new_target_date,
                "monthly_required": monthly_required,
                "affordability_ratio": affordability,
                "description": f"{'Accelerated' if multiplier < 1 else 'Extended'} timeline"
            })
        
        return alternatives
    
    def _optimize_goal_allocations(self, goals: List[FinancialGoal],
                                 analyses: Dict[str, GoalAnalysis]) -> Dict[str, float]:
        """Optimize budget allocation across multiple goals"""
        
        total_required = sum(analysis.monthly_required for analysis in analyses.values())
        
        if total_required == 0:
            return {goal.id: 0 for goal in goals}
        
        allocations = {}
        
        # Weight by priority and urgency
        for goal in goals:
            analysis = analyses[goal.id]
            priority_weight = self.priority_weights[goal.priority]
            
            # Calculate urgency weight (closer deadline = higher weight)
            days_remaining = (goal.target_date - datetime.now()).days
            urgency_weight = 1 / max(30, days_remaining) * 365  # Normalize to year
            
            # Combined weight
            combined_weight = priority_weight * 0.7 + urgency_weight * 0.3
            
            # Allocation as percentage
            base_allocation = analysis.monthly_required / total_required
            weighted_allocation = base_allocation * combined_weight
            
            allocations[goal.id] = weighted_allocation
        
        # Normalize to sum to 1.0
        total_weight = sum(allocations.values())
        if total_weight > 0:
            allocations = {goal_id: weight / total_weight 
                          for goal_id, weight in allocations.items()}
        
        return allocations
    
    def _identify_goal_conflicts(self, goals: List[FinancialGoal],
                                analyses: Dict[str, GoalAnalysis]) -> List[Dict[str, any]]:
        """Identify conflicts between goals"""
        
        conflicts = []
        
        # Check for timeline conflicts (multiple urgent goals)
        urgent_goals = [goal for goal in goals 
                       if (goal.target_date - datetime.now()).days < 365]
        
        if len(urgent_goals) > 1:
            total_urgent_required = sum(analyses[goal.id].monthly_required 
                                       for goal in urgent_goals)
            conflicts.append({
                "type": "Timeline Conflict",
                "description": f"{len(urgent_goals)} goals due within 1 year requiring ${total_urgent_required:,.0f}/month",
                "affected_goals": [goal.name for goal in urgent_goals],
                "severity": "High" if total_urgent_required > 3000 else "Medium"
            })
        
        # Check for budget conflicts (total > reasonable percentage)
        total_required = sum(analysis.monthly_required for analysis in analyses.values())
        if total_required > 2500:  # Arbitrary threshold for example
            conflicts.append({
                "type": "Budget Conflict",
                "description": f"Total required savings (${total_required:,.0f}) may exceed reasonable budget",
                "affected_goals": [goal.name for goal in goals],
                "severity": "High"
            })
        
        return conflicts
    
    def _generate_portfolio_recommendations(self, goals: List[FinancialGoal],
                                          analyses: Dict[str, GoalAnalysis],
                                          total_monthly: float) -> List[str]:
        """Generate recommendations for goal portfolio"""
        
        recommendations = []
        
        # High-level strategy recommendations
        if total_monthly > 2000:
            recommendations.append("Consider spreading goals across longer timeframes to reduce monthly burden")
        
        urgent_goals = [goal for goal in goals if (goal.target_date - datetime.now()).days < 365]
        if len(urgent_goals) > 2:
            recommendations.append("Prioritize 1-2 most critical urgent goals and extend timelines for others")
        
        # Specific goal recommendations
        for goal in goals:
            analysis = analyses[goal.id]
            if analysis.probability_of_success < 0.6:
                recommendations.append(f"Increase timeline or reduce target for {goal.name} to improve feasibility")
        
        return recommendations[:5]  # Top 5 recommendations
    
    def _generate_portfolio_summary(self, goals: List[FinancialGoal],
                                  analyses: Dict[str, GoalAnalysis]) -> Dict[str, any]:
        """Generate summary of goal portfolio"""
        
        total_target = sum(goal.target_amount for goal in goals)
        total_current = sum(goal.current_savings for goal in goals)
        total_monthly = sum(analysis.monthly_required for analysis in analyses.values())
        avg_probability = np.mean([analysis.probability_of_success for analysis in analyses.values()])
        
        return {
            "total_goals": len(goals),
            "total_target_amount": total_target,
            "total_current_savings": total_current,
            "total_monthly_required": total_monthly,
            "average_success_probability": avg_probability,
            "completion_status": {
                "completed": len([g for g in goals if g.current_savings >= g.target_amount]),
                "on_track": len([g for g in goals if analyses[g.id].probability_of_success > 0.7]),
                "at_risk": len([g for g in goals if analyses[g.id].probability_of_success < 0.5])
            }
        }
    
    def _prioritize_goals(self, goals: List[FinancialGoal]) -> List[FinancialGoal]:
        """Sort goals by priority and urgency"""
        
        def goal_score(goal):
            priority_score = self.priority_weights[goal.priority]
            days_remaining = (goal.target_date - datetime.now()).days
            urgency_score = 1 / max(30, days_remaining) * 1000  # Urgency factor
            
            return priority_score + urgency_score
        
        return sorted(goals, key=goal_score, reverse=True)
    
    def _generate_sufficient_budget_strategy(self, goal_requirements: Dict,
                                           total_budget: float) -> Dict[str, any]:
        """Generate strategy when budget is sufficient for all goals"""
        
        allocations = {}
        remaining_budget = total_budget
        
        # Allocate required amounts to each goal
        for goal_id, req in goal_requirements.items():
            allocations[goal_id] = req["monthly_required"]
            remaining_budget -= req["monthly_required"]
        
        # Distribute excess budget based on priority
        if remaining_budget > 0:
            high_priority_goals = [goal_id for goal_id, req in goal_requirements.items()
                                 if req["goal"].priority in [GoalPriority.CRITICAL, GoalPriority.HIGH]]
            
            if high_priority_goals:
                excess_per_goal = remaining_budget / len(high_priority_goals)
                for goal_id in high_priority_goals:
                    allocations[goal_id] += excess_per_goal
        
        return {
            "strategy": "Sufficient Budget",
            "allocations": allocations,
            "excess_budget": max(0, remaining_budget),
            "recommendations": ["All goals can be achieved within timeline", 
                             "Consider accelerating high-priority goals with excess budget"]
        }
    
    def _generate_constrained_budget_strategy(self, goal_requirements: Dict,
                                            total_budget: float) -> Dict[str, any]:
        """Generate strategy when budget is insufficient"""
        
        # Sort by priority
        sorted_requirements = sorted(goal_requirements.items(),
                                   key=lambda x: self.priority_weights[x[1]["goal"].priority],
                                   reverse=True)
        
        allocations = {}
        remaining_budget = total_budget
        
        # Allocate to highest priority goals first
        for goal_id, req in sorted_requirements:
            required = req["monthly_required"]
            
            if remaining_budget >= required:
                allocations[goal_id] = required
                remaining_budget -= required
            elif remaining_budget > 0:
                # Partial allocation
                allocations[goal_id] = remaining_budget
                remaining_budget = 0
            else:
                allocations[goal_id] = 0
        
        recommendations = [
            "Budget insufficient for all goals - prioritization required",
            "Consider extending timelines for lower priority goals",
            "Look for opportunities to increase income or reduce expenses"
        ]
        
        return {
            "strategy": "Constrained Budget",
            "allocations": allocations,
            "shortfall": sum(req["monthly_required"] for req in goal_requirements.values()) - total_budget,
            "recommendations": recommendations
        }
    
    def _generate_progress_recommendation(self, goal: FinancialGoal,
                                        current_velocity: float,
                                        required_velocity: float) -> str:
        """Generate recommendation based on progress tracking"""
        
        if current_velocity >= required_velocity * 1.1:
            return "Excellent progress! Consider if goal can be achieved earlier or target increased"
        elif current_velocity >= required_velocity * 0.9:
            return "Good progress. Stay on current trajectory to meet goal"
        elif current_velocity >= required_velocity * 0.7:
            return f"Slightly behind. Increase monthly savings by ${required_velocity - current_velocity:.0f}"
        else:
            return f"Significantly behind. Consider extending timeline or increasing savings by ${required_velocity - current_velocity:.0f}"

# Example usage and testing
if __name__ == "__main__":
    # Example usage
    planner = GoalPlanner()
    
    # Sample goals
    goals = [
        FinancialGoal(
            id="house_down",
            name="House Down Payment",
            goal_type=GoalType.HOME_PURCHASE,
            target_amount=60000,
            current_savings=15000,
            target_date=datetime.now() + timedelta(days=1095),  # 3 years
            priority=GoalPriority.HIGH
        ),
        FinancialGoal(
            id="emergency",
            name="Emergency Fund",
            goal_type=GoalType.EMERGENCY_FUND,
            target_amount=30000,
            current_savings=8000,
            target_date=datetime.now() + timedelta(days=730),   # 2 years
            priority=GoalPriority.CRITICAL
        )
    ]
    
    # Analyze goals
    analysis = planner.analyze_goals(goals)
    
    print("Goal Portfolio Analysis:")
    print(f"Total Monthly Required: ${analysis['total_monthly_required']:,.0f}")
    print(f"Number of Conflicts: {len(analysis['conflicts'])}")
    
    for goal_id, goal_analysis in analysis['goal_analyses'].items():
        goal = goal_analysis.goal
        print(f"\n{goal.name}:")
        print(f"  Monthly Required: ${goal_analysis.monthly_required:,.0f}")
        print(f"  Success Probability: {goal_analysis.probability_of_success:.1%}")
        print(f"  Status: {goal_analysis.status.value}")
