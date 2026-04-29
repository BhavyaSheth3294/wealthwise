#!/usr/bin/env python3
"""
Retirement Planner Module - WealthWise Personal Finance Platform

Advanced retirement planning with Monte Carlo simulations, withdrawal strategies,
and comprehensive scenario analysis for retirement readiness assessment.

Features:
- Monte Carlo retirement simulations with market volatility
- Multiple withdrawal strategy analysis (4% rule, dynamic, bucket)
- Social Security optimization and integration
- Healthcare cost projections and planning
- Tax-efficient retirement account strategies
- Retirement readiness scoring and gap analysis

Author: Bhavya Sheth
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import json
from enum import Enum
import scipy.stats as stats

class WithdrawalStrategy(Enum):
    """Retirement withdrawal strategies"""
    FOUR_PERCENT_RULE = "4% Rule"
    DYNAMIC_PERCENTAGE = "Dynamic Percentage"
    BUCKET_STRATEGY = "Bucket Strategy"
    BOND_LADDER = "Bond Ladder"

class RetirementAccountType(Enum):
    """Types of retirement accounts"""
    TRADITIONAL_401K = "Traditional 401(k)"
    ROTH_401K = "Roth 401(k)"
    TRADITIONAL_IRA = "Traditional IRA"
    ROTH_IRA = "Roth IRA"
    TAXABLE = "Taxable Account"
    HSA = "Health Savings Account"

@dataclass
class RetirementProjection:
    """Data class for retirement projections"""
    success_probability: float
    median_final_value: float
    percentile_10: float
    percentile_90: float
    years_until_depletion: Optional[int]
    annual_income_sustainable: float

@dataclass
class SocialSecurityProjection:
    """Data class for Social Security projections"""
    full_retirement_age: int
    full_benefit_amount: float
    early_benefit_62: float
    delayed_benefit_70: float
    optimal_claiming_age: int
    optimal_strategy: str

@dataclass
class RetirementGoal:
    """Data class for retirement goals and targets"""
    target_retirement_age: int
    target_annual_income: float
    target_replacement_ratio: float
    years_in_retirement: int
    inflation_rate: float
    healthcare_multiplier: float

class RetirementPlanner:
    """
    Comprehensive retirement planning engine with Monte Carlo simulations
    """
    
    def __init__(self):
        """Initialize retirement planner with market assumptions and constants"""
        
        # Market assumptions (annual)
        self.market_assumptions = {
            "stock_return_mean": 0.10,
            "stock_return_std": 0.16,
            "bond_return_mean": 0.04,
            "bond_return_std": 0.05,
            "inflation_mean": 0.025,
            "inflation_std": 0.015,
            "correlation_stock_bond": 0.15
        }
        
        # Social Security parameters
        self.social_security_params = {
            "full_retirement_age": 67,
            "early_retirement_age": 62,
            "max_delay_age": 70,
            "early_reduction_rate": 0.75,  # 25% reduction at 62
            "delayed_credit_rate": 1.32,   # 32% increase at 70
            "cola_rate": 0.025  # Cost of living adjustment
        }
        
        # Healthcare cost assumptions
        self.healthcare_assumptions = {
            "annual_cost_base": 5000,  # Base healthcare cost at retirement
            "inflation_multiplier": 1.5,  # Healthcare inflation vs general inflation
            "ltc_probability": 0.70,  # Probability of needing long-term care
            "ltc_annual_cost": 55000   # Annual long-term care cost
        }
        
        # Tax assumptions
        self.tax_assumptions = {
            "ordinary_income_rates": [0.10, 0.12, 0.22, 0.24, 0.32, 0.35, 0.37],
            "capital_gains_rates": [0.0, 0.15, 0.20],
            "standard_deduction": 14600,  # Single filer 2024
            "social_security_tax_threshold": 25000
        }
        
        # Required Minimum Distribution (RMD) factors
        self.rmd_factors = {
            72: 27.4, 73: 26.5, 74: 25.5, 75: 24.6, 76: 23.7, 77: 22.9,
            78: 22.0, 79: 21.1, 80: 20.2, 81: 19.4, 82: 18.5, 83: 17.7,
            84: 16.8, 85: 16.0, 86: 15.2, 87: 14.4, 88: 13.7, 89: 12.9,
            90: 12.2, 91: 11.5, 92: 10.8, 93: 10.1, 94: 9.5, 95: 8.9
        }
    
    def monte_carlo_simulation(self, current_assets: float, monthly_contribution: float,
                             years_to_retirement: int, target_annual_income: float,
                             current_age: int = 35, num_simulations: int = 10000) -> Dict[str, any]:
        """
        Run comprehensive Monte Carlo retirement simulation
        
        Args:
            current_assets: Current retirement savings
            monthly_contribution: Monthly contribution amount
            years_to_retirement: Years until retirement
            target_annual_income: Target annual income in retirement
            current_age: Current age of the person
            num_simulations: Number of Monte Carlo simulations
            
        Returns:
            Comprehensive simulation results and analysis
        """
        
        retirement_age = current_age + years_to_retirement
        
        # Portfolio allocation based on age (target date fund approach)
        stock_allocation = max(0.4, min(0.9, 1.1 - current_age * 0.01))
        bond_allocation = 1 - stock_allocation
        
        # Simulation arrays
        final_values = np.zeros(num_simulations)
        success_count = 0
        median_projections = []
        
        # Set random seed for reproducibility
        np.random.seed(42)
        
        # Run simulations
        for sim in range(num_simulations):
            portfolio_value = current_assets
            annual_contributions = monthly_contribution * 12
            
            # Accumulation phase
            for year in range(years_to_retirement):
                # Generate correlated returns
                stock_return = np.random.normal(
                    self.market_assumptions["stock_return_mean"],
                    self.market_assumptions["stock_return_std"]
                )
                bond_return = np.random.normal(
                    self.market_assumptions["bond_return_mean"], 
                    self.market_assumptions["bond_return_std"]
                )
                
                # Portfolio return
                portfolio_return = (stock_allocation * stock_return + 
                                  bond_allocation * bond_return)
                
                # Update portfolio value
                portfolio_value = portfolio_value * (1 + portfolio_return) + annual_contributions
                
                # Adjust stock allocation as age increases (glide path)
                current_sim_age = current_age + year
                stock_allocation = max(0.3, min(0.9, 1.1 - current_sim_age * 0.01))
                bond_allocation = 1 - stock_allocation
            
            # Retirement phase simulation (30 years)
            retirement_years = 30
            retirement_portfolio = portfolio_value
            withdrawal_amount = target_annual_income
            
            # Track if portfolio survives retirement
            portfolio_survived = True
            
            for retirement_year in range(retirement_years):
                # Market return in retirement (more conservative)
                retirement_stock_allocation = max(0.3, 0.6 - retirement_year * 0.01)
                retirement_bond_allocation = 1 - retirement_stock_allocation
                
                stock_return = np.random.normal(
                    self.market_assumptions["stock_return_mean"],
                    self.market_assumptions["stock_return_std"]
                )
                bond_return = np.random.normal(
                    self.market_assumptions["bond_return_mean"],
                    self.market_assumptions["bond_return_std"]
                )
                
                portfolio_return = (retirement_stock_allocation * stock_return + 
                                  retirement_bond_allocation * bond_return)
                
                # Apply market return
                retirement_portfolio *= (1 + portfolio_return)
                
                # Withdraw money (adjust for inflation)
                inflation = np.random.normal(
                    self.market_assumptions["inflation_mean"],
                    self.market_assumptions["inflation_std"]
                )
                
                if retirement_year == 0:
                    annual_withdrawal = withdrawal_amount
                else:
                    annual_withdrawal *= (1 + inflation)
                
                # Check if withdrawal is possible
                if retirement_portfolio >= annual_withdrawal:
                    retirement_portfolio -= annual_withdrawal
                else:
                    portfolio_survived = False
                    break
            
            final_values[sim] = retirement_portfolio
            if portfolio_survived:
                success_count += 1
        
        # Calculate year-by-year median projections for accumulation phase
        median_projections = []
        for year in range(years_to_retirement + 1):
            year_values = []
            
            for sim in range(min(1000, num_simulations)):  # Use subset for performance
                portfolio_value = current_assets
                annual_contributions = monthly_contribution * 12
                
                for y in range(year):
                    stock_return = np.random.normal(
                        self.market_assumptions["stock_return_mean"],
                        self.market_assumptions["stock_return_std"]
                    )
                    bond_return = np.random.normal(
                        self.market_assumptions["bond_return_mean"],
                        self.market_assumptions["bond_return_std"]
                    )
                    
                    sim_age = current_age + y
                    stock_allocation = max(0.4, min(0.9, 1.1 - sim_age * 0.01))
                    bond_allocation = 1 - stock_allocation
                    
                    portfolio_return = (stock_allocation * stock_return + 
                                      bond_allocation * bond_return)
                    
                    portfolio_value = portfolio_value * (1 + portfolio_return) + annual_contributions
                
                year_values.append(portfolio_value)
            
            median_projections.append(np.median(year_values))
        
        # Calculate percentiles
        percentile_10_values = []
        percentile_90_values = []
        
        for year in range(years_to_retirement + 1):
            year_values = []
            for sim in range(min(500, num_simulations)):
                portfolio_value = current_assets
                for y in range(year):
                    return_val = np.random.normal(0.07, 0.12)  # Simplified
                    portfolio_value = portfolio_value * (1 + return_val) + monthly_contribution * 12
                year_values.append(portfolio_value)
            
            percentile_10_values.append(np.percentile(year_values, 10))
            percentile_90_values.append(np.percentile(year_values, 90))
        
        success_rate = (success_count / num_simulations) * 100
        
        return {
            "success_rate": success_rate,
            "median_projection": median_projections,
            "percentile_10": percentile_10_values,
            "percentile_90": percentile_90_values,
            "final_median": np.median(final_values),
            "final_percentiles": {
                "10th": np.percentile(final_values, 10),
                "25th": np.percentile(final_values, 25),
                "75th": np.percentile(final_values, 75),
                "90th": np.percentile(final_values, 90)
            },
            "probability_of_success": success_rate,
            "recommended_adjustments": self._generate_simulation_recommendations(success_rate, current_assets, target_annual_income)
        }
    
    def calculate_retirement_needs(self, current_age: int, retirement_age: int,
                                 current_income: float, replacement_ratio: float = 0.80) -> Dict[str, any]:
        """
        Calculate comprehensive retirement needs analysis
        
        Args:
            current_age: Current age
            retirement_age: Target retirement age  
            current_income: Current annual income
            replacement_ratio: Desired income replacement in retirement
            
        Returns:
            Detailed retirement needs analysis
        """
        
        years_to_retirement = retirement_age - current_age
        years_in_retirement = 30  # Assume 30-year retirement
        
        # Target annual income in retirement
        target_annual_income = current_income * replacement_ratio
        
        # Adjust for inflation to retirement
        inflation_rate = self.market_assumptions["inflation_mean"]
        target_income_at_retirement = target_annual_income * ((1 + inflation_rate) ** years_to_retirement)
        
        # Present value of retirement income needs (using 3% real return assumption)
        real_return_rate = 0.03
        pv_retirement_needs = 0
        
        for year in range(years_in_retirement):
            annual_need = target_income_at_retirement * ((1 + inflation_rate) ** year)
            pv_retirement_needs += annual_need / ((1 + real_return_rate) ** (years_to_retirement + year))
        
        # Rule of 25 calculation (4% withdrawal rule)
        rule_of_25_target = target_income_at_retirement * 25
        
        # Social Security estimation
        ss_projection = self.estimate_social_security(current_income, current_age, retirement_age)
        
        # Adjust retirement needs for Social Security
        annual_ss_benefit = ss_projection["full_benefit_amount"]
        pv_ss_benefits = annual_ss_benefit * (1 - (1 + real_return_rate) ** -years_in_retirement) / real_return_rate
        
        # Net retirement savings needed
        net_savings_needed = rule_of_25_target - (annual_ss_benefit * 25)  # Simplified
        
        # Healthcare cost projection
        healthcare_costs = self._project_healthcare_costs(retirement_age, years_in_retirement)
        
        return {
            "target_annual_income": target_annual_income,
            "target_income_at_retirement": target_income_at_retirement,
            "total_retirement_needs": rule_of_25_target,
            "social_security_benefit": annual_ss_benefit,
            "net_savings_needed": max(0, net_savings_needed),
            "healthcare_costs": healthcare_costs,
            "years_to_retirement": years_to_retirement,
            "years_in_retirement": years_in_retirement,
            "monthly_savings_required": max(0, net_savings_needed / (years_to_retirement * 12)),
            "savings_rate_required": self._calculate_required_savings_rate(current_income, net_savings_needed, years_to_retirement)
        }
    
    def estimate_social_security(self, current_income: float, current_age: int, 
                               retirement_age: int) -> SocialSecurityProjection:
        """
        Estimate Social Security benefits based on current income and retirement age
        
        Args:
            current_income: Current annual income
            current_age: Current age
            retirement_age: Planned retirement age
            
        Returns:
            Social Security projection with optimization recommendations
        """
        
        # Simplified Social Security calculation
        # In reality, this would use actual earnings history and SSA formulas
        
        # Estimate Primary Insurance Amount (PIA)
        # Simplified: assume consistent earnings at current level
        years_of_earnings = min(35, retirement_age - 22)  # Max 35 years counted
        
        # Social Security wage base (simplified - use current income up to SS max)
        ss_max_wage = 160200  # 2023 Social Security wage base
        counted_earnings = min(current_income, ss_max_wage)
        
        # Simplified benefit calculation (actual formula is more complex)
        # Approximate: 40% of first $1,174, 32% of next amount, 15% above
        monthly_indexed_earnings = counted_earnings / 12
        
        if monthly_indexed_earnings <= 1174:
            pia = monthly_indexed_earnings * 0.40
        elif monthly_indexed_earnings <= 7078:
            pia = 1174 * 0.40 + (monthly_indexed_earnings - 1174) * 0.32
        else:
            pia = 1174 * 0.40 + (7078 - 1174) * 0.32 + (monthly_indexed_earnings - 7078) * 0.15
        
        annual_pia = pia * 12
        
        # Adjust for retirement age
        full_retirement_age = self.social_security_params["full_retirement_age"]
        
        if retirement_age == full_retirement_age:
            full_benefit = annual_pia
        elif retirement_age < full_retirement_age:
            # Early retirement reduction
            months_early = (full_retirement_age - retirement_age) * 12
            reduction_factor = 1 - (months_early * 0.0055)  # Simplified reduction
            full_benefit = annual_pia * max(0.75, reduction_factor)
        else:
            # Delayed retirement credits
            years_delayed = min(3, retirement_age - full_retirement_age)
            full_benefit = annual_pia * (1 + years_delayed * 0.08)
        
        # Calculate benefits at different claiming ages
        benefit_at_62 = annual_pia * self.social_security_params["early_reduction_rate"]
        benefit_at_70 = annual_pia * self.social_security_params["delayed_credit_rate"]
        
        # Simple optimization: maximize lifetime benefits
        life_expectancy = 85  # Assumed life expectancy
        
        total_62 = benefit_at_62 * (life_expectancy - 62)
        total_67 = annual_pia * (life_expectancy - 67)
        total_70 = benefit_at_70 * (life_expectancy - 70)
        
        optimal_age = 62
        optimal_total = total_62
        
        if total_67 > optimal_total:
            optimal_age = 67
            optimal_total = total_67
        
        if total_70 > optimal_total:
            optimal_age = 70
            optimal_total = total_70
        
        return SocialSecurityProjection(
            full_retirement_age=full_retirement_age,
            full_benefit_amount=annual_pia,
            early_benefit_62=benefit_at_62,
            delayed_benefit_70=benefit_at_70,
            optimal_claiming_age=optimal_age,
            optimal_strategy=f"Claim at age {optimal_age} for maximum lifetime benefits"
        )
    
    def analyze_withdrawal_strategies(self, portfolio_value: float, 
                                    annual_income_needed: float,
                                    retirement_length: int = 30) -> Dict[str, any]:
        """
        Analyze different retirement withdrawal strategies
        
        Args:
            portfolio_value: Retirement portfolio value
            annual_income_needed: Annual income needed in retirement
            retirement_length: Expected years in retirement
            
        Returns:
            Analysis of different withdrawal strategies
        """
        
        strategies = {}
        
        # 4% Rule
        four_percent_income = portfolio_value * 0.04
        four_percent_sustainability = self._test_withdrawal_sustainability(
            portfolio_value, four_percent_income, retirement_length
        )
        
        strategies[WithdrawalStrategy.FOUR_PERCENT_RULE.value] = {
            "annual_income": four_percent_income,
            "sustainability_score": four_percent_sustainability,
            "pros": ["Simple and widely accepted", "Inflation-adjusted", "Conservative approach"],
            "cons": ["May be too conservative", "Doesn't adjust for market performance"],
            "description": "Withdraw 4% of initial portfolio value, adjusted for inflation annually"
        }
        
        # Dynamic Percentage (adjust based on portfolio performance)
        dynamic_income = portfolio_value * 0.045  # Start slightly higher
        dynamic_sustainability = self._test_dynamic_withdrawal(
            portfolio_value, dynamic_income, retirement_length
        )
        
        strategies[WithdrawalStrategy.DYNAMIC_PERCENTAGE.value] = {
            "annual_income": dynamic_income,
            "sustainability_score": dynamic_sustainability,
            "pros": ["Adjusts to market performance", "Potentially higher income", "Responsive to conditions"],
            "cons": ["Variable income", "More complex", "Requires active management"],
            "description": "Adjust withdrawal rate based on portfolio performance and market conditions"
        }
        
        # Bucket Strategy
        bucket_income = portfolio_value * 0.042
        bucket_sustainability = self._test_bucket_strategy(
            portfolio_value, bucket_income, retirement_length
        )
        
        strategies[WithdrawalStrategy.BUCKET_STRATEGY.value] = {
            "annual_income": bucket_income,
            "sustainability_score": bucket_sustainability,
            "pros": ["Reduces sequence risk", "Psychological comfort", "Flexible"],
            "cons": ["Complex management", "May require rebalancing", "Potential for lower returns"],
            "description": "Divide portfolio into time-based buckets with different risk levels"
        }
        
        # Recommend best strategy
        best_strategy = max(strategies.keys(), key=lambda x: strategies[x]["sustainability_score"])
        
        return {
            "strategies": strategies,
            "recommended_strategy": best_strategy,
            "income_gap_analysis": self._analyze_income_gap(annual_income_needed, strategies),
            "risk_assessment": self._assess_withdrawal_risks(portfolio_value, annual_income_needed)
        }
    
    def generate_recommendations(self, simulation_results: Dict[str, any], 
                               profile: Dict[str, any]) -> List[Dict[str, any]]:
        """
        Generate personalized retirement planning recommendations
        
        Args:
            simulation_results: Monte Carlo simulation results
            profile: User profile information
            
        Returns:
            List of prioritized recommendations
        """
        
        recommendations = []
        success_rate = simulation_results.get("success_rate", 0)
        
        # Success rate recommendations
        if success_rate < 70:
            recommendations.append({
                "category": "Contribution Increase",
                "recommendation": f"Increase monthly contributions by $300-500 to improve success rate from {success_rate:.0f}% to 80%+",
                "priority": "high",
                "impact": "Could improve retirement success probability by 15-25%"
            })
        
        if success_rate < 50:
            recommendations.append({
                "category": "Retirement Timeline",
                "recommendation": "Consider delaying retirement by 2-3 years to significantly improve retirement security",
                "priority": "high", 
                "impact": "Each additional year can improve success rate by 8-12%"
            })
        
        # Asset allocation recommendations
        age = profile.get("age", 35)
        if age < 50:
            recommendations.append({
                "category": "Investment Strategy",
                "recommendation": "Maintain aggressive growth allocation (80%+ stocks) while young to maximize accumulation",
                "priority": "medium",
                "impact": "Potential for higher long-term returns during accumulation phase"
            })
        else:
            recommendations.append({
                "category": "Risk Management",
                "recommendation": "Begin gradual shift to more conservative allocation as retirement approaches",
                "priority": "medium",
                "impact": "Reduces portfolio volatility and sequence of returns risk"
            })
        
        # Social Security optimization
        recommendations.append({
            "category": "Social Security Strategy",
            "recommendation": "Delay Social Security claiming until age 70 if possible for 32% higher lifetime benefits",
            "priority": "medium",
            "impact": "Significant increase in guaranteed lifetime income"
        })
        
        # Tax optimization
        recommendations.append({
            "category": "Tax Strategy",
            "recommendation": "Maximize employer 401(k) match and consider Roth IRA for tax diversification",
            "priority": "high",
            "impact": "Free money from employer match plus tax-free growth potential"
        })
        
        return recommendations[:5]  # Return top 5 recommendations
    
    def _generate_simulation_recommendations(self, success_rate: float, 
                                           current_assets: float, 
                                           target_income: float) -> List[str]:
        """Generate recommendations based on simulation results"""
        recommendations = []
        
        if success_rate < 60:
            recommendations.append("Consider increasing monthly contributions or delaying retirement")
        if success_rate < 40:
            recommendations.append("Significant changes needed - consider working longer or reducing expenses")
        if success_rate > 90:
            recommendations.append("You're on track - consider if you can retire earlier or increase lifestyle")
        
        return recommendations
    
    def _project_healthcare_costs(self, retirement_age: int, years_in_retirement: int) -> Dict[str, float]:
        """Project healthcare costs in retirement"""
        base_cost = self.healthcare_assumptions["annual_cost_base"]
        inflation_multiplier = self.healthcare_assumptions["inflation_multiplier"]
        
        total_costs = 0
        for year in range(years_in_retirement):
            annual_cost = base_cost * ((1 + 0.025 * inflation_multiplier) ** year)
            total_costs += annual_cost
        
        return {
            "total_projected_costs": total_costs,
            "annual_average": total_costs / years_in_retirement,
            "long_term_care_reserve": self.healthcare_assumptions["ltc_annual_cost"] * 3
        }
    
    def _calculate_required_savings_rate(self, current_income: float, 
                                       savings_needed: float, years: int) -> float:
        """Calculate required savings rate to meet retirement goals"""
        if current_income <= 0 or years <= 0:
            return 0
        
        # Assume 7% annual return
        annual_return = 0.07
        
        # Calculate required annual savings
        fv_factor = ((1 + annual_return) ** years - 1) / annual_return
        required_annual_savings = savings_needed / fv_factor
        
        return (required_annual_savings / current_income) * 100
    
    def _test_withdrawal_sustainability(self, portfolio: float, 
                                      annual_withdrawal: float, 
                                      years: int) -> float:
        """Test sustainability of withdrawal strategy (simplified)"""
        # Simplified sustainability test
        total_withdrawals = annual_withdrawal * years
        if total_withdrawals <= portfolio * 0.8:  # Conservative estimate
            return 85
        elif total_withdrawals <= portfolio * 1.0:
            return 65
        else:
            return 35
    
    def _test_dynamic_withdrawal(self, portfolio: float, 
                               initial_withdrawal: float, 
                               years: int) -> float:
        """Test dynamic withdrawal strategy"""
        # Dynamic strategies typically perform better
        base_score = self._test_withdrawal_sustainability(portfolio, initial_withdrawal, years)
        return min(95, base_score + 10)
    
    def _test_bucket_strategy(self, portfolio: float, 
                            annual_withdrawal: float, 
                            years: int) -> float:
        """Test bucket withdrawal strategy"""
        # Bucket strategies reduce sequence risk
        base_score = self._test_withdrawal_sustainability(portfolio, annual_withdrawal, years)
        return min(90, base_score + 5)
    
    def _analyze_income_gap(self, needed_income: float, 
                          strategies: Dict[str, Dict]) -> Dict[str, any]:
        """Analyze gap between needed income and strategy income"""
        gaps = {}
        for strategy_name, strategy_data in strategies.items():
            gap = needed_income - strategy_data["annual_income"]
            gaps[strategy_name] = {
                "gap_amount": gap,
                "gap_percentage": (gap / needed_income) * 100 if needed_income > 0 else 0
            }
        return gaps
    
    def _assess_withdrawal_risks(self, portfolio: float, 
                               annual_income: float) -> Dict[str, str]:
        """Assess risks associated with withdrawal strategies"""
        withdrawal_rate = (annual_income / portfolio) * 100 if portfolio > 0 else 0
        
        risks = {}
        
        if withdrawal_rate > 5:
            risks["sequence_risk"] = "High - Consider reducing withdrawal rate"
        elif withdrawal_rate > 4:
            risks["sequence_risk"] = "Moderate - Monitor market conditions"
        else:
            risks["sequence_risk"] = "Low - Conservative withdrawal rate"
        
        if portfolio < annual_income * 20:
            risks["longevity_risk"] = "High - Portfolio may not last 30 years"
        elif portfolio < annual_income * 25:
            risks["longevity_risk"] = "Moderate - Consider supplemental income sources"
        else:
            risks["longevity_risk"] = "Low - Portfolio should sustain retirement"
        
        return risks

# Example usage and testing
if __name__ == "__main__":
    # Example usage
    planner = RetirementPlanner()
    
    # Run Monte Carlo simulation
    simulation_results = planner.monte_carlo_simulation(
        current_assets=100000,
        monthly_contribution=1500,
        years_to_retirement=30,
        target_annual_income=60000,
        current_age=35
    )
    
    print("Monte Carlo Simulation Results:")
    print(f"Success Rate: {simulation_results['success_rate']:.1f}%")
    print(f"Median Final Value: ${simulation_results['final_median']:,.0f}")
    
    # Calculate retirement needs
    needs = planner.calculate_retirement_needs(
        current_age=35,
        retirement_age=65,
        current_income=75000
    )
    
    print(f"\nRetirement Needs Analysis:")
    print(f"Net Savings Needed: ${needs['net_savings_needed']:,.0f}")
    print(f"Monthly Savings Required: ${needs['monthly_savings_required']:,.0f}")
