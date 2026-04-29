#!/usr/bin/env python3
"""
Debt Optimizer Module - WealthWise Personal Finance Platform

Advanced debt elimination strategies, optimization algorithms, and 
comprehensive debt management planning.

Features:
- Debt avalanche vs debt snowball strategy analysis
- Custom debt elimination plan optimization
- Interest rate negotiation recommendations
- Debt consolidation analysis
- Credit score improvement strategies
- Payoff timeline projections with scenarios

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

class DebtType(Enum):
    """Types of debt for optimization strategies"""
    CREDIT_CARD = "Credit Card"
    STUDENT_LOAN = "Student Loan"
    AUTO_LOAN = "Auto Loan"
    MORTGAGE = "Mortgage"
    PERSONAL_LOAN = "Personal Loan"
    HELOC = "Home Equity Line of Credit"
    OTHER = "Other"

class PayoffStrategy(Enum):
    """Debt payoff strategies"""
    AVALANCHE = "Debt Avalanche"
    SNOWBALL = "Debt Snowball"
    HYBRID = "Hybrid Strategy"
    CUSTOM = "Custom Strategy"

@dataclass
class DebtAccount:
    """Data class representing a debt account"""
    name: str
    debt_type: DebtType
    balance: float
    apr: float
    minimum_payment: float
    credit_limit: Optional[float] = None
    is_secured: bool = False
    is_tax_deductible: bool = False

@dataclass
class PayoffPlan:
    """Data class for debt payoff plan results"""
    strategy: PayoffStrategy
    total_time_months: int
    total_interest_paid: float
    total_payments: float
    monthly_payment_schedule: List[Dict]
    payoff_order: List[Dict]
    savings_vs_minimum: float

@dataclass
class DebtOptimization:
    """Data class for debt optimization recommendations"""
    current_debt_load: float
    debt_to_income_ratio: float
    estimated_payoff_time: int
    recommended_strategy: PayoffStrategy
    potential_interest_savings: float
    credit_score_impact: str
    priority_actions: List[str]

class DebtOptimizer:
    """
    Advanced debt optimization engine with multiple elimination strategies
    """
    
    def __init__(self):
        """Initialize debt optimizer with strategies and benchmarks"""
        
        # Debt type characteristics for optimization
        self.debt_characteristics = {
            DebtType.CREDIT_CARD: {
                "typical_apr_range": (15.0, 25.0),
                "priority_score": 10,
                "negotiation_potential": 0.7,
                "consolidation_eligible": True
            },
            DebtType.STUDENT_LOAN: {
                "typical_apr_range": (3.0, 7.0),
                "priority_score": 3,
                "negotiation_potential": 0.2,
                "consolidation_eligible": False
            },
            DebtType.AUTO_LOAN: {
                "typical_apr_range": (3.0, 8.0),
                "priority_score": 5,
                "negotiation_potential": 0.3,
                "consolidation_eligible": True
            },
            DebtType.MORTGAGE: {
                "typical_apr_range": (3.0, 7.0),
                "priority_score": 1,
                "negotiation_potential": 0.4,
                "consolidation_eligible": False
            },
            DebtType.PERSONAL_LOAN: {
                "typical_apr_range": (6.0, 16.0),
                "priority_score": 7,
                "negotiation_potential": 0.5,
                "consolidation_eligible": True
            }
        }
        
        # Credit score impact factors
        self.credit_factors = {
            "payment_history": 0.35,
            "credit_utilization": 0.30,
            "length_of_history": 0.15,
            "credit_mix": 0.10,
            "new_credit": 0.10
        }
        
        # Debt-to-income ratio benchmarks
        self.dti_benchmarks = {
            "excellent": 0.20,
            "good": 0.28,
            "fair": 0.36,
            "poor": 0.50
        }
    
    def analyze_debt_portfolio(self, debts: List[DebtAccount], 
                             monthly_income: float) -> DebtOptimization:
        """
        Comprehensive analysis of debt portfolio
        
        Args:
            debts: List of debt accounts
            monthly_income: Monthly gross income
            
        Returns:
            Complete debt optimization analysis
        """
        
        total_debt = sum(debt.balance for debt in debts)
        total_minimum_payments = sum(debt.minimum_payment for debt in debts)
        dti_ratio = (total_minimum_payments / monthly_income) if monthly_income > 0 else 0
        
        # Calculate average APR weighted by balance
        if total_debt > 0:
            weighted_apr = sum(debt.balance * debt.apr for debt in debts) / total_debt
        else:
            weighted_apr = 0
        
        # Estimate payoff time with minimum payments only
        min_payoff_time = self._estimate_minimum_payoff_time(debts)
        
        # Determine recommended strategy
        recommended_strategy = self._determine_optimal_strategy(debts, monthly_income)
        
        # Calculate potential savings
        avalanche_plan = self.debt_avalanche(debts, 0)
        snowball_plan = self.debt_snowball(debts, 0)
        
        potential_savings = abs(avalanche_plan.total_interest_paid - snowball_plan.total_interest_paid)
        
        # Credit score impact assessment
        credit_impact = self._assess_credit_score_impact(debts, total_debt, monthly_income)
        
        # Priority actions
        priority_actions = self._generate_priority_actions(debts, dti_ratio, monthly_income)
        
        return DebtOptimization(
            current_debt_load=total_debt,
            debt_to_income_ratio=dti_ratio,
            estimated_payoff_time=min_payoff_time,
            recommended_strategy=recommended_strategy,
            potential_interest_savings=potential_savings,
            credit_score_impact=credit_impact,
            priority_actions=priority_actions
        )
    
    def debt_avalanche(self, debts: List[DebtAccount], 
                      extra_payment: float = 0) -> PayoffPlan:
        """
        Implement debt avalanche strategy (highest interest rate first)
        
        Args:
            debts: List of debt accounts
            extra_payment: Additional monthly payment available
            
        Returns:
            Complete avalanche payoff plan
        """
        
        # Sort debts by APR (highest first)
        sorted_debts = sorted(debts, key=lambda x: x.apr, reverse=True)
        
        return self._calculate_payoff_plan(sorted_debts, extra_payment, PayoffStrategy.AVALANCHE)
    
    def debt_snowball(self, debts: List[DebtAccount], 
                     extra_payment: float = 0) -> PayoffPlan:
        """
        Implement debt snowball strategy (smallest balance first)
        
        Args:
            debts: List of debt accounts
            extra_payment: Additional monthly payment available
            
        Returns:
            Complete snowball payoff plan
        """
        
        # Sort debts by balance (smallest first)
        sorted_debts = sorted(debts, key=lambda x: x.balance)
        
        return self._calculate_payoff_plan(sorted_debts, extra_payment, PayoffStrategy.SNOWBALL)
    
    def hybrid_strategy(self, debts: List[DebtAccount], 
                       extra_payment: float = 0) -> PayoffPlan:
        """
        Implement hybrid strategy (balance psychological and mathematical optimization)
        
        Args:
            debts: List of debt accounts
            extra_payment: Additional monthly payment available
            
        Returns:
            Hybrid strategy payoff plan
        """
        
        # Score debts based on both balance and interest rate
        scored_debts = []
        for debt in debts:
            # Normalize balance and APR to 0-1 scale
            max_balance = max(d.balance for d in debts)
            max_apr = max(d.apr for d in debts)
            
            balance_score = 1 - (debt.balance / max_balance)  # Lower balance = higher score
            apr_score = debt.apr / max_apr  # Higher APR = higher score
            
            # Weight: 40% psychological (balance), 60% mathematical (APR)
            hybrid_score = 0.4 * balance_score + 0.6 * apr_score
            
            scored_debts.append((debt, hybrid_score))
        
        # Sort by hybrid score (highest first)
        sorted_debts = [debt for debt, score in sorted(scored_debts, key=lambda x: x[1], reverse=True)]
        
        return self._calculate_payoff_plan(sorted_debts, extra_payment, PayoffStrategy.HYBRID)
    
    def analyze_consolidation_opportunities(self, debts: List[DebtAccount],
                                          credit_score: int = 700) -> Dict[str, any]:
        """
        Analyze debt consolidation opportunities and benefits
        
        Args:
            debts: List of debt accounts
            credit_score: Current credit score for rate estimation
            
        Returns:
            Consolidation analysis and recommendations
        """
        
        # Filter consolidation-eligible debts
        eligible_debts = [debt for debt in debts if self._is_consolidation_eligible(debt)]
        
        if not eligible_debts:
            return {"eligible": False, "reason": "No debts eligible for consolidation"}
        
        total_balance = sum(debt.balance for debt in eligible_debts)
        current_weighted_apr = sum(debt.balance * debt.apr for debt in eligible_debts) / total_balance
        current_total_payments = sum(debt.minimum_payment for debt in eligible_debts)
        
        # Estimate consolidated loan terms based on credit score
        estimated_apr = self._estimate_consolidation_rate(credit_score, total_balance)
        
        # Calculate new payment (assuming 5-year term)
        consolidation_term = 60  # months
        if estimated_apr > 0:
            monthly_rate = estimated_apr / 100 / 12
            consolidated_payment = total_balance * (monthly_rate * (1 + monthly_rate)**consolidation_term) / ((1 + monthly_rate)**consolidation_term - 1)
        else:
            consolidated_payment = total_balance / consolidation_term
        
        # Calculate savings
        current_total_interest = self._calculate_total_interest(eligible_debts)
        consolidated_total_interest = consolidated_payment * consolidation_term - total_balance
        
        interest_savings = current_total_interest - consolidated_total_interest
        payment_savings = current_total_payments - consolidated_payment
        
        return {
            "eligible": True,
            "eligible_debt_amount": total_balance,
            "current_weighted_apr": current_weighted_apr,
            "estimated_consolidation_apr": estimated_apr,
            "current_monthly_payments": current_total_payments,
            "consolidated_monthly_payment": consolidated_payment,
            "monthly_payment_savings": payment_savings,
            "total_interest_savings": interest_savings,
            "recommended": interest_savings > 1000 and payment_savings > 0,
            "pros": [
                "Simplified payments (one instead of multiple)",
                f"Potential interest savings of ${interest_savings:,.0f}",
                f"Monthly payment reduction of ${payment_savings:,.0f}"
            ],
            "cons": [
                "May require good credit for best rates",
                "Could extend repayment period",
                "Risk of accumulating new debt"
            ]
        }
    
    def optimize_payment_allocation(self, debts: List[DebtAccount], 
                                  total_budget: float) -> Dict[str, any]:
        """
        Optimize payment allocation across debts for maximum efficiency
        
        Args:
            debts: List of debt accounts
            total_budget: Total monthly payment budget
            
        Returns:
            Optimized payment allocation plan
        """
        
        total_minimums = sum(debt.minimum_payment for debt in debts)
        
        if total_budget < total_minimums:
            return {
                "feasible": False,
                "shortfall": total_minimums - total_budget,
                "recommendation": "Increase budget or consider debt restructuring"
            }
        
        extra_payment = total_budget - total_minimums
        
        # Test different strategies
        avalanche_plan = self.debt_avalanche(debts, extra_payment)
        snowball_plan = self.debt_snowball(debts, extra_payment)
        hybrid_plan = self.hybrid_strategy(debts, extra_payment)
        
        # Compare strategies
        strategies = {
            "Avalanche": avalanche_plan,
            "Snowball": snowball_plan,
            "Hybrid": hybrid_plan
        }
        
        # Find optimal strategy (lowest total interest)
        optimal_strategy = min(strategies.keys(), 
                             key=lambda x: strategies[x].total_interest_paid)
        
        # Calculate payment allocations for optimal strategy
        payment_allocations = self._calculate_payment_allocations(
            strategies[optimal_strategy], total_budget
        )
        
        return {
            "feasible": True,
            "total_budget": total_budget,
            "extra_payment_available": extra_payment,
            "optimal_strategy": optimal_strategy,
            "strategy_comparison": {
                name: {
                    "total_interest": plan.total_interest_paid,
                    "payoff_months": plan.total_time_months,
                    "total_payments": plan.total_payments
                }
                for name, plan in strategies.items()
            },
            "payment_allocations": payment_allocations,
            "projected_savings": strategies[optimal_strategy].savings_vs_minimum
        }
    
    def calculate_refinance_opportunities(self, debts: List[DebtAccount],
                                        credit_score: int) -> List[Dict[str, any]]:
        """
        Identify refinancing opportunities for each debt
        
        Args:
            debts: List of debt accounts
            credit_score: Current credit score
            
        Returns:
            List of refinancing opportunities
        """
        
        opportunities = []
        
        for debt in debts:
            # Estimate potential new rate based on debt type and credit score
            potential_rate = self._estimate_refinance_rate(debt.debt_type, credit_score)
            
            if potential_rate < debt.apr:
                # Calculate savings
                current_payment = debt.minimum_payment
                current_term = self._estimate_remaining_term(debt)
                
                # New payment with refinanced rate
                if potential_rate > 0:
                    monthly_rate = potential_rate / 100 / 12
                    new_payment = debt.balance * (monthly_rate * (1 + monthly_rate)**current_term) / ((1 + monthly_rate)**current_term - 1)
                else:
                    new_payment = debt.balance / current_term
                
                monthly_savings = current_payment - new_payment
                total_interest_current = current_payment * current_term - debt.balance
                total_interest_new = new_payment * current_term - debt.balance
                total_savings = total_interest_current - total_interest_new
                
                opportunities.append({
                    "debt_name": debt.name,
                    "current_apr": debt.apr,
                    "potential_apr": potential_rate,
                    "apr_reduction": debt.apr - potential_rate,
                    "monthly_savings": monthly_savings,
                    "total_interest_savings": total_savings,
                    "recommended": total_savings > 500,  # Recommend if savings > $500
                    "requirements": self._get_refinance_requirements(debt.debt_type, credit_score)
                })
        
        # Sort by total savings (highest first)
        opportunities.sort(key=lambda x: x["total_interest_savings"], reverse=True)
        
        return opportunities
    
    def generate_credit_improvement_plan(self, debts: List[DebtAccount],
                                       current_score: int = 650) -> Dict[str, any]:
        """
        Generate a plan to improve credit score through strategic debt management
        
        Args:
            debts: List of debt accounts
            current_score: Current credit score
            
        Returns:
            Credit improvement plan with specific actions
        """
        
        # Calculate current credit utilization
        credit_card_debts = [debt for debt in debts if debt.debt_type == DebtType.CREDIT_CARD]
        
        total_credit_used = sum(debt.balance for debt in credit_card_debts)
        total_credit_limit = sum(debt.credit_limit or debt.balance * 2 for debt in credit_card_debts)
        
        current_utilization = (total_credit_used / total_credit_limit) * 100 if total_credit_limit > 0 else 0
        
        improvement_actions = []
        estimated_score_impact = 0
        
        # Payment history improvements
        if any(debt.minimum_payment > 0 for debt in debts):
            improvement_actions.append({
                "category": "Payment History",
                "action": "Make all payments on time for the next 6 months",
                "impact": "15-30 point increase",
                "timeline": "6-12 months",
                "priority": "high"
            })
            estimated_score_impact += 20
        
        # Credit utilization improvements
        if current_utilization > 30:
            target_utilization = 10  # Optimal utilization
            required_paydown = total_credit_used - (total_credit_limit * 0.10)
            
            improvement_actions.append({
                "category": "Credit Utilization",
                "action": f"Pay down credit cards by ${required_paydown:,.0f} to reach 10% utilization",
                "impact": "30-50 point increase",
                "timeline": "1-3 months",
                "priority": "high"
            })
            estimated_score_impact += 40
        
        elif current_utilization > 10:
            improvement_actions.append({
                "category": "Credit Utilization",
                "action": "Further reduce credit card balances below 10% utilization",
                "impact": "10-20 point increase", 
                "timeline": "1-2 months",
                "priority": "medium"
            })
            estimated_score_impact += 15
        
        # Credit mix improvements
        debt_types = set(debt.debt_type for debt in debts)
        if len(debt_types) < 3:
            improvement_actions.append({
                "category": "Credit Mix",
                "action": "Consider diversifying credit types (installment + revolving)",
                "impact": "5-10 point increase",
                "timeline": "3-6 months", 
                "priority": "low"
            })
            estimated_score_impact += 7
        
        # Length of credit history
        improvement_actions.append({
            "category": "Credit History Length",
            "action": "Keep oldest credit accounts open and active",
            "impact": "Prevents score decrease",
            "timeline": "Ongoing",
            "priority": "medium"
        })
        
        projected_score = min(850, current_score + estimated_score_impact)
        
        return {
            "current_score": current_score,
            "current_utilization": current_utilization,
            "projected_score": projected_score,
            "improvement_potential": estimated_score_impact,
            "improvement_actions": improvement_actions,
            "timeline_to_good_credit": "6-12 months with consistent payments",
            "monitoring_recommendations": [
                "Check credit reports monthly for errors",
                "Set up payment reminders to avoid late payments",
                "Monitor credit utilization weekly",
                "Consider credit monitoring service"
            ]
        }
    
    def _calculate_payoff_plan(self, sorted_debts: List[DebtAccount], 
                              extra_payment: float, strategy: PayoffStrategy) -> PayoffPlan:
        """Calculate detailed payoff plan for given strategy"""
        
        # Create working copies of debts
        debts_remaining = [(debt.balance, debt.apr, debt.minimum_payment, debt.name) 
                          for debt in sorted_debts]
        
        total_interest = 0
        total_payments = 0
        months = 0
        payoff_order = []
        monthly_schedule = []
        
        while debts_remaining:
            months += 1
            monthly_payment_detail = {"month": months, "payments": []}
            monthly_interest = 0
            monthly_principal = 0
            
            # Calculate interest and minimum payments for all debts
            for i, (balance, apr, min_payment, name) in enumerate(debts_remaining):
                monthly_rate = apr / 100 / 12
                interest_payment = balance * monthly_rate
                principal_payment = min_payment - interest_payment
                
                monthly_interest += interest_payment
                monthly_principal += principal_payment
                total_interest += interest_payment
                total_payments += min_payment
                
                monthly_payment_detail["payments"].append({
                    "debt": name,
                    "interest": interest_payment,
                    "principal": principal_payment,
                    "balance_remaining": balance - principal_payment
                })
                
                # Update balance
                debts_remaining[i] = (
                    max(0, balance - principal_payment), 
                    apr, min_payment, name
                )
            
            # Apply extra payment to first debt
            if extra_payment > 0 and debts_remaining:
                first_debt_idx = 0
                balance, apr, min_payment, name = debts_remaining[first_debt_idx]
                
                extra_applied = min(extra_payment, balance)
                new_balance = balance - extra_applied
                
                monthly_principal += extra_applied
                total_payments += extra_applied
                
                # Update first debt
                debts_remaining[first_debt_idx] = (new_balance, apr, min_payment, name)
                
                # Update payment detail
                monthly_payment_detail["payments"][first_debt_idx]["principal"] += extra_applied
                monthly_payment_detail["payments"][first_debt_idx]["balance_remaining"] = new_balance
            
            monthly_schedule.append(monthly_payment_detail)
            
            # Remove paid off debts
            debts_to_remove = []
            for i, (balance, apr, min_payment, name) in enumerate(debts_remaining):
                if balance <= 0:
                    payoff_order.append({
                        "name": name,
                        "month": months,
                        "order": len(payoff_order) + 1
                    })
                    debts_to_remove.append(i)
                    
                    # Add freed up payment to extra payment
                    extra_payment += min_payment
            
            # Remove paid off debts (in reverse order to maintain indices)
            for i in reversed(debts_to_remove):
                debts_remaining.pop(i)
            
            # Safety check to prevent infinite loops
            if months > 600:  # 50 years max
                break
        
        # Calculate savings vs minimum payments only
        minimum_only_interest = self._calculate_minimum_only_interest(sorted_debts)
        savings_vs_minimum = minimum_only_interest - total_interest
        
        return PayoffPlan(
            strategy=strategy,
            total_time_months=months,
            total_interest_paid=total_interest,
            total_payments=total_payments,
            monthly_payment_schedule=monthly_schedule[:12],  # First year only
            payoff_order=payoff_order,
            savings_vs_minimum=savings_vs_minimum
        )
    
    def _estimate_minimum_payoff_time(self, debts: List[DebtAccount]) -> int:
        """Estimate payoff time with minimum payments only"""
        max_months = 0
        
        for debt in debts:
            if debt.minimum_payment <= 0:
                continue
                
            monthly_rate = debt.apr / 100 / 12
            if monthly_rate > 0:
                # Calculate months using amortization formula
                months = -np.log(1 - (debt.balance * monthly_rate / debt.minimum_payment)) / np.log(1 + monthly_rate)
                months = max(1, int(np.ceil(months)))
            else:
                months = int(np.ceil(debt.balance / debt.minimum_payment))
            
            max_months = max(max_months, months)
        
        return max_months
    
    def _determine_optimal_strategy(self, debts: List[DebtAccount], 
                                  monthly_income: float) -> PayoffStrategy:
        """Determine optimal strategy based on debt profile"""
        
        if len(debts) <= 2:
            return PayoffStrategy.AVALANCHE
        
        # Calculate debt characteristics
        total_debt = sum(debt.balance for debt in debts)
        avg_balance = total_debt / len(debts)
        balance_variance = np.var([debt.balance for debt in debts])
        
        # If balances are similar, use avalanche
        if balance_variance < (avg_balance * 0.5) ** 2:
            return PayoffStrategy.AVALANCHE
        
        # If there are many small debts, snowball might provide better motivation
        small_debts = sum(1 for debt in debts if debt.balance < avg_balance * 0.5)
        if small_debts >= len(debts) / 2:
            return PayoffStrategy.SNOWBALL
        
        # Default to hybrid for balanced approach
        return PayoffStrategy.HYBRID
    
    def _assess_credit_score_impact(self, debts: List[DebtAccount], 
                                   total_debt: float, monthly_income: float) -> str:
        """Assess impact of current debt on credit score"""
        
        # Credit utilization impact
        credit_cards = [debt for debt in debts if debt.debt_type == DebtType.CREDIT_CARD]
        
        if credit_cards:
            total_used = sum(debt.balance for debt in credit_cards)
            total_limit = sum(debt.credit_limit or debt.balance * 2 for debt in credit_cards)
            utilization = (total_used / total_limit) * 100 if total_limit > 0 else 0
            
            if utilization > 30:
                return "Negative - High credit utilization"
            elif utilization > 10:
                return "Neutral - Moderate credit utilization"
            else:
                return "Positive - Low credit utilization"
        
        return "Neutral - Limited credit card debt"
    
    def _generate_priority_actions(self, debts: List[DebtAccount], 
                                 dti_ratio: float, monthly_income: float) -> List[str]:
        """Generate priority actions for debt management"""
        
        actions = []
        
        # DTI ratio actions
        if dti_ratio > 0.36:
            actions.append("Reduce debt-to-income ratio below 36% (currently {:.1f}%)".format(dti_ratio * 100))
        
        # High interest rate actions
        high_rate_debts = [debt for debt in debts if debt.apr > 15]
        if high_rate_debts:
            actions.append(f"Focus on paying down {len(high_rate_debts)} high-interest debts (>15% APR)")
        
        # Credit utilization actions
        credit_cards = [debt for debt in debts if debt.debt_type == DebtType.CREDIT_CARD]
        if credit_cards:
            total_used = sum(debt.balance for debt in credit_cards)
            total_limit = sum(debt.credit_limit or debt.balance * 2 for debt in credit_cards)
            utilization = (total_used / total_limit) * 100 if total_limit > 0 else 0
            
            if utilization > 30:
                actions.append("Reduce credit card utilization below 30% (currently {:.1f}%)".format(utilization))
        
        # Emergency fund action
        actions.append("Build emergency fund before aggressive debt payoff")
        
        return actions[:5]  # Top 5 actions
    
    def _is_consolidation_eligible(self, debt: DebtAccount) -> bool:
        """Check if debt is eligible for consolidation"""
        return self.debt_characteristics.get(debt.debt_type, {}).get("consolidation_eligible", False)
    
    def _estimate_consolidation_rate(self, credit_score: int, balance: float) -> float:
        """Estimate consolidation loan rate based on credit score"""
        
        if credit_score >= 750:
            base_rate = 6.0
        elif credit_score >= 700:
            base_rate = 8.0
        elif credit_score >= 650:
            base_rate = 12.0
        else:
            base_rate = 16.0
        
        # Adjust for loan amount
        if balance > 50000:
            base_rate -= 1.0
        elif balance < 10000:
            base_rate += 2.0
        
        return max(5.0, base_rate)
    
    def _calculate_total_interest(self, debts: List[DebtAccount]) -> float:
        """Calculate total interest with minimum payments"""
        total_interest = 0
        
        for debt in debts:
            if debt.minimum_payment <= 0:
                continue
                
            monthly_rate = debt.apr / 100 / 12
            if monthly_rate > 0:
                months = -np.log(1 - (debt.balance * monthly_rate / debt.minimum_payment)) / np.log(1 + monthly_rate)
                months = max(1, int(np.ceil(months)))
                total_interest += debt.minimum_payment * months - debt.balance
            else:
                # No interest case
                pass
        
        return total_interest
    
    def _calculate_payment_allocations(self, plan: PayoffPlan, total_budget: float) -> Dict[str, float]:
        """Calculate payment allocations for optimal plan"""
        
        allocations = {}
        
        # This is simplified - in practice, would use the monthly schedule
        for debt_info in plan.payoff_order:
            allocations[debt_info["name"]] = total_budget / len(plan.payoff_order)
        
        return allocations
    
    def _estimate_refinance_rate(self, debt_type: DebtType, credit_score: int) -> float:
        """Estimate potential refinance rate"""
        
        typical_range = self.debt_characteristics.get(debt_type, {}).get("typical_apr_range", (5.0, 15.0))
        
        if credit_score >= 750:
            return typical_range[0]
        elif credit_score >= 700:
            return typical_range[0] + (typical_range[1] - typical_range[0]) * 0.3
        elif credit_score >= 650:
            return typical_range[0] + (typical_range[1] - typical_range[0]) * 0.6
        else:
            return typical_range[1]
    
    def _estimate_remaining_term(self, debt: DebtAccount) -> int:
        """Estimate remaining term for debt"""
        
        if debt.minimum_payment <= 0:
            return 60  # Default 5 years
        
        monthly_rate = debt.apr / 100 / 12
        if monthly_rate > 0:
            months = -np.log(1 - (debt.balance * monthly_rate / debt.minimum_payment)) / np.log(1 + monthly_rate)
            return max(12, int(np.ceil(months)))
        else:
            return int(np.ceil(debt.balance / debt.minimum_payment))
    
    def _get_refinance_requirements(self, debt_type: DebtType, credit_score: int) -> List[str]:
        """Get requirements for refinancing specific debt type"""
        
        requirements = ["Good credit score (650+)", "Stable income verification"]
        
        if debt_type == DebtType.AUTO_LOAN:
            requirements.extend(["Vehicle appraisal", "Current registration"])
        elif debt_type == DebtType.MORTGAGE:
            requirements.extend(["Home appraisal", "Property tax records", "Homeowner's insurance"])
        elif debt_type == DebtType.PERSONAL_LOAN:
            requirements.extend(["Debt-to-income ratio below 40%"])
        
        return requirements
    
    def _calculate_minimum_only_interest(self, debts: List[DebtAccount]) -> float:
        """Calculate total interest if only making minimum payments"""
        return sum(self._calculate_total_interest([debt]) for debt in debts)

# Example usage and testing
if __name__ == "__main__":
    # Example usage
    optimizer = DebtOptimizer()
    
    # Sample debt accounts
    sample_debts = [
        DebtAccount("Credit Card 1", DebtType.CREDIT_CARD, 8000, 18.9, 200, 10000),
        DebtAccount("Student Loan", DebtType.STUDENT_LOAN, 25000, 4.5, 300),
        DebtAccount("Auto Loan", DebtType.AUTO_LOAN, 15000, 5.2, 320)
    ]
    
    # Analyze debt portfolio
    analysis = optimizer.analyze_debt_portfolio(sample_debts, 6000)
    print(f"Total Debt: ${analysis.current_debt_load:,.0f}")
    print(f"DTI Ratio: {analysis.debt_to_income_ratio:.1%}")
    print(f"Recommended Strategy: {analysis.recommended_strategy.value}")
    
    # Compare strategies
    avalanche = optimizer.debt_avalanche(sample_debts, 500)
    snowball = optimizer.debt_snowball(sample_debts, 500)
    
    print(f"\nAvalanche: {avalanche.total_time_months} months, ${avalanche.total_interest_paid:,.0f} interest")
    print(f"Snowball: {snowball.total_time_months} months, ${snowball.total_interest_paid:,.0f} interest")
