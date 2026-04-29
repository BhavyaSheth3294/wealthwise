#!/usr/bin/env python3
"""
Tax Optimizer Module - WealthWise Personal Finance Platform

Comprehensive tax optimization strategies, year-round tax planning,
and advanced tax-efficient investment and retirement strategies.

Features:
- Multi-strategy tax optimization analysis
- Year-round tax planning calendar
- Tax-loss harvesting opportunities
- Retirement account optimization (Traditional vs Roth)
- Tax-efficient asset location strategies
- Advanced tax planning scenarios and projections

Author: Bhavya Sheth
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import json
from enum import Enum
import calendar

class TaxStrategy(Enum):
    """Tax optimization strategies"""
    CONTRIBUTION_MAXIMIZATION = "Contribution Maximization"
    TAX_LOSS_HARVESTING = "Tax Loss Harvesting"
    ASSET_LOCATION = "Asset Location"
    ROTH_CONVERSION = "Roth Conversion"
    CHARITABLE_GIVING = "Charitable Giving"
    RETIREMENT_TIMING = "Retirement Timing"
    BUSINESS_DEDUCTIONS = "Business Deductions"
    EDUCATION_CREDITS = "Education Credits"

class FilingStatus(Enum):
    """Tax filing status options"""
    SINGLE = "Single"
    MARRIED_JOINTLY = "Married Filing Jointly"
    MARRIED_SEPARATELY = "Married Filing Separately"
    HEAD_OF_HOUSEHOLD = "Head of Household"

class AccountType(Enum):
    """Account types for tax planning"""
    TRADITIONAL_401K = "Traditional 401(k)"
    ROTH_401K = "Roth 401(k)"
    TRADITIONAL_IRA = "Traditional IRA"
    ROTH_IRA = "Roth IRA"
    TAXABLE = "Taxable Account"
    HSA = "Health Savings Account"
    BACKDOOR_ROTH = "Backdoor Roth IRA"

@dataclass
class TaxBracket:
    """Individual tax bracket information"""
    min_income: float
    max_income: float
    rate: float
    marginal_tax: float

@dataclass
class TaxOptimization:
    """Tax optimization recommendation"""
    strategy: TaxStrategy
    description: str
    annual_savings: float
    implementation_steps: List[str]
    requirements: List[str]
    priority: str
    deadline: Optional[datetime]
    complexity: str

@dataclass
class TaxProjection:
    """Tax projection results"""
    filing_status: FilingStatus
    gross_income: float
    adjusted_gross_income: float
    taxable_income: float
    federal_tax: float
    state_tax: float
    total_tax: float
    effective_tax_rate: float
    marginal_tax_rate: float

class TaxOptimizer:
    """
    Comprehensive tax optimization and planning engine
    """
    
    def __init__(self, tax_year: int = 2024):
        """Initialize tax optimizer with current year tax data"""
        
        self.tax_year = tax_year
        
        # 2024 Federal Tax Brackets
        self.federal_brackets = {
            FilingStatus.SINGLE: [
                TaxBracket(0, 11000, 0.10, 0),
                TaxBracket(11000, 44725, 0.12, 1100),
                TaxBracket(44725, 95375, 0.22, 5147),
                TaxBracket(95375, 182050, 0.24, 16290),
                TaxBracket(182050, 231250, 0.32, 37104),
                TaxBracket(231250, 578125, 0.35, 52832),
                TaxBracket(578125, float('inf'), 0.37, 174238.25)
            ],
            FilingStatus.MARRIED_JOINTLY: [
                TaxBracket(0, 22000, 0.10, 0),
                TaxBracket(22000, 89450, 0.12, 2200),
                TaxBracket(89450, 190750, 0.22, 10294),
                TaxBracket(190750, 364200, 0.24, 32580),
                TaxBracket(364200, 462500, 0.32, 74208),
                TaxBracket(462500, 693750, 0.35, 105664),
                TaxBracket(693750, float('inf'), 0.37, 186601.50)
            ]
        }
        
        # Standard deductions for 2024
        self.standard_deductions = {
            FilingStatus.SINGLE: 14600,
            FilingStatus.MARRIED_JOINTLY: 29200,
            FilingStatus.MARRIED_SEPARATELY: 14600,
            FilingStatus.HEAD_OF_HOUSEHOLD: 21900
        }
        
        # 2024 Retirement contribution limits
        self.contribution_limits = {
            "401k": 23000,
            "401k_catchup": 7500,  # Age 50+
            "ira": 7000,
            "ira_catchup": 1000,   # Age 50+
            "hsa": 4300,           # Self-only coverage
            "hsa_family": 8550,    # Family coverage
            "hsa_catchup": 1000    # Age 55+
        }
        
        # IRA income phase-out limits for 2024
        self.ira_phase_outs = {
            FilingStatus.SINGLE: {
                "traditional_deduct": (73000, 83000),
                "roth": (138000, 153000)
            },
            FilingStatus.MARRIED_JOINTLY: {
                "traditional_deduct": (116000, 136000),
                "roth": (218000, 228000)
            }
        }
        
        # Capital gains brackets for 2024
        self.capital_gains_brackets = {
            FilingStatus.SINGLE: [
                (0, 44625, 0.00),
                (44625, 492300, 0.15),
                (492300, float('inf'), 0.20)
            ],
            FilingStatus.MARRIED_JOINTLY: [
                (0, 89250, 0.00),
                (89250, 553850, 0.15),
                (553850, float('inf'), 0.20)
            ]
        }
        
        # Tax optimization strategies database
        self.optimization_strategies = {
            TaxStrategy.CONTRIBUTION_MAXIMIZATION: {
                "max_savings": 8000,
                "complexity": "Low",
                "requirements": ["Earned income", "Access to retirement accounts"],
                "implementation_time": "Immediate"
            },
            TaxStrategy.TAX_LOSS_HARVESTING: {
                "max_savings": 3000,
                "complexity": "Medium",
                "requirements": ["Taxable investment accounts", "Capital losses available"],
                "implementation_time": "End of year"
            },
            TaxStrategy.ROTH_CONVERSION: {
                "max_savings": 5000,
                "complexity": "High",
                "requirements": ["Traditional retirement accounts", "Available cash for taxes"],
                "implementation_time": "Year-round"
            },
            TaxStrategy.CHARITABLE_GIVING: {
                "max_savings": 2000,
                "complexity": "Medium",
                "requirements": ["Charitable intent", "Appreciated assets or cash"],
                "implementation_time": "Year-round"
            }
        }
    
    def calculate_comprehensive_tax_analysis(self, tax_profile: Dict[str, any]) -> Dict[str, any]:
        """
        Comprehensive tax analysis with optimization recommendations
        
        Args:
            tax_profile: Complete tax and financial profile
            
        Returns:
            Detailed tax analysis with optimization strategies
        """
        
        # Calculate current tax situation
        current_projection = self.calculate_tax_projection(tax_profile)
        
        # Generate optimization strategies
        optimizations = self.generate_optimization_strategies(tax_profile, current_projection)
        
        # Calculate optimized scenarios
        optimized_scenarios = self._calculate_optimized_scenarios(tax_profile, optimizations)
        
        # Asset location analysis
        asset_location = self.analyze_asset_location(tax_profile)
        
        # Retirement account optimization
        retirement_optimization = self.optimize_retirement_contributions(tax_profile)
        
        # Tax planning calendar
        planning_calendar = self.generate_tax_planning_calendar(tax_profile)
        
        return {
            "current_tax_situation": current_projection,
            "optimization_strategies": optimizations,
            "optimized_scenarios": optimized_scenarios,
            "asset_location_analysis": asset_location,
            "retirement_optimization": retirement_optimization,
            "planning_calendar": planning_calendar,
            "annual_savings_potential": sum(opt.annual_savings for opt in optimizations),
            "recommendations": self._generate_priority_recommendations(optimizations)
        }
    
    def calculate_tax_projection(self, profile: Dict[str, any]) -> TaxProjection:
        """
        Calculate detailed tax projection for current situation
        
        Args:
            profile: Tax and income profile
            
        Returns:
            Complete tax projection
        """
        
        filing_status = FilingStatus(profile.get("filing_status", "Single"))
        gross_income = profile.get("income", 75000)
        
        # Calculate adjustments to income
        traditional_401k = profile.get("traditional_401k_contrib", 0)
        traditional_ira = profile.get("traditional_ira_contrib", 0)
        hsa_contrib = profile.get("hsa_contrib", 0)
        other_adjustments = profile.get("other_adjustments", 0)
        
        # Adjusted Gross Income
        agi = gross_income - traditional_401k - traditional_ira - hsa_contrib - other_adjustments
        
        # Deductions
        standard_deduction = self.standard_deductions[filing_status]
        itemized_deductions = profile.get("itemized_deductions", 0)
        total_deductions = max(standard_deduction, itemized_deductions)
        
        # Taxable income
        taxable_income = max(0, agi - total_deductions)
        
        # Calculate federal tax
        federal_tax, marginal_rate = self._calculate_federal_tax(taxable_income, filing_status)
        
        # Calculate state tax (simplified)
        state_tax_rate = profile.get("state_tax_rate", 5.0) / 100
        state_tax = taxable_income * state_tax_rate
        
        total_tax = federal_tax + state_tax
        effective_rate = total_tax / gross_income if gross_income > 0 else 0
        
        return TaxProjection(
            filing_status=filing_status,
            gross_income=gross_income,
            adjusted_gross_income=agi,
            taxable_income=taxable_income,
            federal_tax=federal_tax,
            state_tax=state_tax,
            total_tax=total_tax,
            effective_tax_rate=effective_rate,
            marginal_tax_rate=marginal_rate
        )
    
    def generate_optimization_strategies(self, profile: Dict[str, any],
                                       current_projection: TaxProjection) -> List[TaxOptimization]:
        """
        Generate prioritized tax optimization strategies
        
        Args:
            profile: Tax and financial profile
            current_projection: Current tax situation
            
        Returns:
            List of prioritized tax optimization strategies
        """
        
        optimizations = []
        age = profile.get("age", 35)
        income = profile.get("income", 75000)
        current_401k = profile.get("traditional_401k_contrib", 0)
        current_ira = profile.get("traditional_ira_contrib", 0)
        
        # 401(k) Maximization
        max_401k = self.contribution_limits["401k"]
        if age >= 50:
            max_401k += self.contribution_limits["401k_catchup"]
        
        if current_401k < max_401k:
            additional_contrib = min(max_401k - current_401k, income * 0.2)  # Max 20% of income
            tax_savings = additional_contrib * current_projection.marginal_tax_rate
            
            optimizations.append(TaxOptimization(
                strategy=TaxStrategy.CONTRIBUTION_MAXIMIZATION,
                description=f"Increase 401(k) contribution by ${additional_contrib:,.0f}",
                annual_savings=tax_savings,
                implementation_steps=[
                    "Contact HR or plan administrator",
                    f"Increase contribution to ${current_401k + additional_contrib:,.0f} annually",
                    "Ensure employer match is maximized"
                ],
                requirements=["Employer-sponsored 401(k) plan", "Sufficient cash flow"],
                priority="High",
                deadline=datetime(self.tax_year, 12, 31),
                complexity="Low"
            ))
        
        # HSA Maximization
        if profile.get("eligible_for_hsa", False):
            current_hsa = profile.get("hsa_contrib", 0)
            max_hsa = self.contribution_limits["hsa"]
            if age >= 55:
                max_hsa += self.contribution_limits["hsa_catchup"]
            
            if current_hsa < max_hsa:
                additional_hsa = max_hsa - current_hsa
                # HSA is triple tax advantaged
                tax_savings = additional_hsa * (current_projection.marginal_tax_rate + 0.0765)  # Include FICA
                
                optimizations.append(TaxOptimization(
                    strategy=TaxStrategy.CONTRIBUTION_MAXIMIZATION,
                    description=f"Maximize HSA contribution (${additional_hsa:,.0f})",
                    annual_savings=tax_savings,
                    implementation_steps=[
                        "Verify HSA eligibility",
                        "Open HSA account if needed",
                        f"Contribute additional ${additional_hsa:,.0f}"
                    ],
                    requirements=["High-deductible health plan", "HSA account"],
                    priority="High",
                    deadline=datetime(self.tax_year, 12, 31),
                    complexity="Low"
                ))
        
        # Tax-Loss Harvesting
        if profile.get("has_taxable_investments", False):
            estimated_losses = profile.get("unrealized_losses", 5000)
            harvestable_losses = min(estimated_losses, 3000)  # IRS limit
            tax_savings = harvestable_losses * current_projection.marginal_tax_rate
            
            optimizations.append(TaxOptimization(
                strategy=TaxStrategy.TAX_LOSS_HARVESTING,
                description=f"Harvest ${harvestable_losses:,.0f} in tax losses",
                annual_savings=tax_savings,
                implementation_steps=[
                    "Review portfolio for losses",
                    "Sell losing positions",
                    "Reinvest in similar but not identical assets",
                    "Avoid wash sale rules (30-day period)"
                ],
                requirements=["Taxable investment accounts", "Unrealized losses"],
                priority="Medium",
                deadline=datetime(self.tax_year, 12, 31),
                complexity="Medium"
            ))
        
        # Charitable Giving Optimization
        if profile.get("charitable_giving_intent", False):
            donation_amount = profile.get("planned_donations", 2000)
            appreciated_assets = profile.get("appreciated_assets", 10000)
            
            if appreciated_assets > donation_amount:
                # Donate appreciated assets instead of cash
                capital_gains_avoided = donation_amount * 0.15  # Assume 15% rate
                deduction_value = donation_amount * current_projection.marginal_tax_rate
                total_savings = capital_gains_avoided + deduction_value - donation_amount
                
                optimizations.append(TaxOptimization(
                    strategy=TaxStrategy.CHARITABLE_GIVING,
                    description=f"Donate appreciated assets instead of cash",
                    annual_savings=capital_gains_avoided,
                    implementation_steps=[
                        "Identify appreciated securities",
                        "Transfer assets directly to charity",
                        "Take full fair market value deduction",
                        "Use saved cash for new investments"
                    ],
                    requirements=["Appreciated securities", "Charitable intent"],
                    priority="Medium",
                    deadline=datetime(self.tax_year, 12, 31),
                    complexity="Medium"
                ))
        
        # Roth Conversion Opportunity
        if profile.get("has_traditional_ira", False) and income < 150000:
            conversion_amount = min(50000, profile.get("traditional_ira_balance", 0))
            # Calculate if beneficial based on current vs future tax rates
            current_rate = current_projection.marginal_tax_rate
            expected_future_rate = current_rate + 0.02  # Assume rates increase
            
            if expected_future_rate > current_rate:
                annual_benefit = conversion_amount * (expected_future_rate - current_rate) / 20  # Amortize over 20 years
                
                optimizations.append(TaxOptimization(
                    strategy=TaxStrategy.ROTH_CONVERSION,
                    description=f"Convert ${conversion_amount:,.0f} to Roth IRA",
                    annual_savings=annual_benefit,
                    implementation_steps=[
                        "Calculate current year tax impact",
                        "Execute partial Roth conversion",
                        "Pay taxes from separate account",
                        "Consider multi-year conversion strategy"
                    ],
                    requirements=["Traditional IRA/401(k) balance", "Cash for taxes"],
                    priority="Medium",
                    deadline=datetime(self.tax_year, 12, 31),
                    complexity="High"
                ))
        
        # Sort by annual savings potential
        optimizations.sort(key=lambda x: x.annual_savings, reverse=True)
        
        return optimizations[:6]  # Return top 6 strategies
    
    def analyze_asset_location(self, profile: Dict[str, any]) -> Dict[str, any]:
        """
        Analyze optimal asset location across account types
        
        Args:
            profile: Investment and tax profile
            
        Returns:
            Asset location optimization recommendations
        """
        
        # Account balances
        traditional_401k = profile.get("traditional_401k_balance", 0)
        roth_401k = profile.get("roth_401k_balance", 0)
        traditional_ira = profile.get("traditional_ira_balance", 0)
        roth_ira = profile.get("roth_ira_balance", 0)
        taxable = profile.get("taxable_account_balance", 0)
        hsa = profile.get("hsa_balance", 0)
        
        total_portfolio = traditional_401k + roth_401k + traditional_ira + roth_ira + taxable + hsa
        
        if total_portfolio == 0:
            return {"error": "No investment accounts to optimize"}
        
        # Asset allocation recommendations by account type
        recommendations = {
            "tax_deferred": {
                "accounts": ["Traditional 401(k)", "Traditional IRA"],
                "recommended_assets": [
                    "REITs and real estate (high dividends)",
                    "Bonds and fixed income (ordinary income)",
                    "High-dividend stocks",
                    "Actively managed funds (high turnover)"
                ],
                "reason": "Tax-inefficient income converted to tax-deferred growth"
            },
            "tax_free": {
                "accounts": ["Roth 401(k)", "Roth IRA", "HSA"],
                "recommended_assets": [
                    "High-growth stocks (long-term appreciation)",
                    "Small-cap and emerging markets",
                    "Individual stocks with high potential",
                    "Most tax-inefficient investments"
                ],
                "reason": "Highest growth potential with no future taxes"
            },
            "taxable": {
                "accounts": ["Taxable brokerage"],
                "recommended_assets": [
                    "Broad market index funds (low turnover)",
                    "Tax-efficient ETFs",
                    "Individual stocks (control timing of gains)",
                    "Municipal bonds (if high tax bracket)"
                ],
                "reason": "Tax-efficient investments and tax-loss harvesting opportunities"
            }
        }
        
        # Calculate current allocation efficiency
        current_efficiency = self._calculate_allocation_efficiency(profile)
        
        # Generate specific recommendations
        specific_recommendations = []
        
        if traditional_401k > 0:
            specific_recommendations.append(
                "Move high-dividend assets and bonds to Traditional 401(k)"
            )
        
        if roth_ira > 0 or roth_401k > 0:
            specific_recommendations.append(
                "Place highest growth potential assets in Roth accounts"
            )
        
        if taxable > total_portfolio * 0.3:  # Significant taxable allocation
            specific_recommendations.append(
                "Focus on tax-efficient index funds in taxable accounts"
            )
        
        return {
            "account_recommendations": recommendations,
            "current_efficiency_score": current_efficiency,
            "specific_recommendations": specific_recommendations,
            "annual_tax_savings_potential": self._estimate_asset_location_savings(profile)
        }
    
    def optimize_retirement_contributions(self, profile: Dict[str, any]) -> Dict[str, any]:
        """
        Optimize retirement account contribution strategy
        
        Args:
            profile: Financial and tax profile
            
        Returns:
            Retirement contribution optimization plan
        """
        
        age = profile.get("age", 35)
        income = profile.get("income", 75000)
        current_tax_rate = profile.get("marginal_tax_rate", 0.22)
        
        # Calculate available contribution room
        available_401k = self.contribution_limits["401k"]
        available_ira = self.contribution_limits["ira"]
        
        if age >= 50:
            available_401k += self.contribution_limits["401k_catchup"]
            available_ira += self.contribution_limits["ira_catchup"]
        
        # Current contributions
        current_401k = profile.get("traditional_401k_contrib", 0)
        current_ira = profile.get("traditional_ira_contrib", 0)
        current_roth_ira = profile.get("roth_ira_contrib", 0)
        
        remaining_401k = available_401k - current_401k
        remaining_ira = available_ira - current_ira - current_roth_ira
        
        # Optimization strategy
        strategy = {}
        
        # 401(k) employer match (always prioritize)
        employer_match = profile.get("employer_match_percentage", 3) / 100
        max_match = min(income * employer_match, available_401k)
        
        if current_401k < max_match:
            strategy["401k_for_match"] = max_match - current_401k
        
        # Determine Traditional vs Roth based on current vs expected retirement tax rates
        expected_retirement_rate = self._estimate_retirement_tax_rate(profile)
        
        if current_tax_rate > expected_retirement_rate:
            # Traditional contributions preferred
            strategy["traditional_401k"] = remaining_401k
            strategy["traditional_ira"] = remaining_ira
            strategy["reason"] = "Current tax rate higher than expected retirement rate"
        else:
            # Roth contributions preferred
            strategy["roth_401k"] = min(remaining_401k, income * 0.15)  # Limit to 15% of income
            strategy["roth_ira"] = remaining_ira
            strategy["reason"] = "Expected retirement rate higher than current rate"
        
        # HSA optimization (if eligible)
        if profile.get("eligible_for_hsa", False):
            current_hsa = profile.get("hsa_contrib", 0)
            max_hsa = self.contribution_limits["hsa"]
            if age >= 55:
                max_hsa += self.contribution_limits["hsa_catchup"]
            
            strategy["hsa"] = max_hsa - current_hsa
            strategy["hsa_priority"] = "Highest priority - triple tax advantage"
        
        # Calculate total tax savings
        traditional_savings = 0
        if "traditional_401k" in strategy:
            traditional_savings += strategy["traditional_401k"] * current_tax_rate
        if "traditional_ira" in strategy:
            traditional_savings += strategy["traditional_ira"] * current_tax_rate
        if "hsa" in strategy:
            traditional_savings += strategy["hsa"] * (current_tax_rate + 0.0765)  # Include FICA
        
        return {
            "optimization_strategy": strategy,
            "annual_tax_savings": traditional_savings,
            "contribution_priority": [
                "1. HSA (if eligible) - Triple tax advantage",
                "2. 401(k) to employer match - Free money",
                "3. Additional 401(k) or IRA based on tax rates",
                "4. Taxable accounts for remaining savings"
            ],
            "traditional_vs_roth_analysis": {
                "current_tax_rate": current_tax_rate,
                "expected_retirement_rate": expected_retirement_rate,
                "recommendation": "Traditional" if current_tax_rate > expected_retirement_rate else "Roth"
            }
        }
    
    def generate_tax_planning_calendar(self, profile: Dict[str, any]) -> Dict[str, List[str]]:
        """
        Generate year-round tax planning calendar
        
        Args:
            profile: Tax and financial profile
            
        Returns:
            Month-by-month tax planning calendar
        """
        
        calendar_items = {
            "January": [
                "Gather tax documents (W-2s, 1099s)",
                "Make final prior-year IRA contribution",
                "Organize receipts and deduction documentation",
                "Review and file prior year tax return"
            ],
            
            "February": [
                "File tax return or submit to preparer",
                "Set up quarterly estimated payment plan if needed",
                "Review prior year tax situation for planning insights"
            ],
            
            "March": [
                "File tax return (deadline March 15 for prior year)",
                "Make first quarter estimated tax payment",
                "Review investment portfolio for tax efficiency"
            ],
            
            "April": [
                "Final tax filing deadline (April 15)",
                "Make first quarter estimated payment",
                "Begin current year tax planning",
                "Review withholding amounts"
            ],
            
            "May": [
                "Review year-to-date tax situation",
                "Adjust withholdings if necessary",
                "Consider Roth IRA conversion opportunities"
            ],
            
            "June": [
                "Second quarter estimated tax payment",
                "Mid-year financial review and tax planning",
                "Assess retirement contribution strategies"
            ],
            
            "July": [
                "Review investment portfolio performance",
                "Consider rebalancing for tax efficiency",
                "Plan for any major financial changes"
            ],
            
            "August": [
                "Back-to-school: review education credits and deductions",
                "Assess dependent care FSA usage",
                "Consider charitable giving strategies"
            ],
            
            "September": [
                "Third quarter estimated tax payment",
                "Review and adjust year-end tax strategies",
                "Consider accelerating or deferring income"
            ],
            
            "October": [
                "Review investment gains and losses",
                "Plan tax-loss harvesting strategy",
                "Assess year-end Roth conversion opportunities"
            ],
            
            "November": [
                "Execute tax-loss harvesting",
                "Maximize retirement plan contributions",
                "Plan charitable giving for year-end"
            ],
            
            "December": [
                "Final retirement plan contributions",
                "Complete tax-loss harvesting (watch wash rules)",
                "Make charitable donations",
                "Prepay state taxes if beneficial",
                "Review and document all tax-related activities"
            ]
        }
        
        # Customize based on profile
        if profile.get("self_employed", False):
            calendar_items["January"].append("Calculate and pay Q4 self-employment taxes")
            calendar_items["March"].append("Make SEP-IRA or Solo 401(k) contributions")
            calendar_items["September"].append("Review business expense deductions")
        
        if profile.get("has_rental_property", False):
            calendar_items["January"].append("Gather rental property documentation")
            calendar_items["December"].append("Consider rental property improvements for deductions")
        
        return calendar_items
    
    def calculate_taxes(self, tax_data: Dict[str, any]) -> Dict[str, any]:
        """
        Calculate comprehensive tax analysis (for backward compatibility)
        
        Args:
            tax_data: Tax calculation inputs
            
        Returns:
            Tax calculation results
        """
        
        filing_status = FilingStatus(tax_data.get("filing_status", "Single"))
        income = tax_data.get("income", 75000)
        
        # Calculate AGI
        k401_contrib = tax_data.get("k401_contrib", 0)
        ira_contrib = tax_data.get("ira_contrib", 0)
        hsa_contrib = tax_data.get("hsa_contrib", 0)
        dependent_care_fsa = tax_data.get("dependent_care_fsa", 0)
        
        agi = income - k401_contrib - ira_contrib - hsa_contrib - dependent_care_fsa
        
        # Deductions
        standard_deduction = self.standard_deductions[filing_status]
        itemized_deductions = tax_data.get("itemized_deductions", 0)
        charitable_donations = tax_data.get("charitable_donations", 0)
        total_itemized = itemized_deductions + charitable_donations
        
        taxable_income = agi - max(standard_deduction, total_itemized)
        
        # Calculate federal tax
        federal_tax, marginal_rate = self._calculate_federal_tax(taxable_income, filing_status)
        
        # Calculate state tax
        state_tax_rate = tax_data.get("state_tax_rate", 5.0) / 100
        state_tax = taxable_income * state_tax_rate
        
        # Tax bracket analysis
        tax_brackets = []
        brackets = self.federal_brackets[filing_status]
        
        for bracket in brackets:
            if taxable_income > bracket.min_income:
                income_in_bracket = min(taxable_income, bracket.max_income) - bracket.min_income
                tax_in_bracket = income_in_bracket * bracket.rate
                
                if income_in_bracket > 0:
                    tax_brackets.append({
                        "rate": bracket.rate * 100,
                        "income_in_bracket": income_in_bracket,
                        "tax_in_bracket": tax_in_bracket
                    })
        
        return {
            "agi": agi,
            "taxable_income": taxable_income,
            "federal_tax": federal_tax,
            "state_tax": state_tax,
            "total_tax": federal_tax + state_tax,
            "marginal_rate": marginal_rate,
            "tax_brackets": tax_brackets
        }
    
    def _calculate_federal_tax(self, taxable_income: float, 
                              filing_status: FilingStatus) -> Tuple[float, float]:
        """Calculate federal tax and marginal rate"""
        
        brackets = self.federal_brackets[filing_status]
        total_tax = 0
        marginal_rate = 0
        
        for bracket in brackets:
            if taxable_income > bracket.min_income:
                income_in_bracket = min(taxable_income, bracket.max_income) - bracket.min_income
                tax_in_bracket = income_in_bracket * bracket.rate
                total_tax += tax_in_bracket
                marginal_rate = bracket.rate  # Last applicable rate is marginal
                
                if taxable_income <= bracket.max_income:
                    break
        
        return total_tax, marginal_rate
    
    def _calculate_optimized_scenarios(self, profile: Dict[str, any],
                                     optimizations: List[TaxOptimization]) -> List[Dict[str, any]]:
        """Calculate tax scenarios with optimizations applied"""
        
        scenarios = []
        
        # Base scenario (current)
        base_projection = self.calculate_tax_projection(profile)
        scenarios.append({
            "name": "Current Situation",
            "projection": base_projection,
            "total_savings": 0
        })
        
        # Single optimization scenarios
        for opt in optimizations[:3]:  # Top 3 optimizations
            modified_profile = profile.copy()
            
            # Apply optimization (simplified)
            if opt.strategy == TaxStrategy.CONTRIBUTION_MAXIMIZATION:
                if "401(k)" in opt.description:
                    current_401k = modified_profile.get("traditional_401k_contrib", 0)
                    additional = opt.annual_savings / base_projection.marginal_tax_rate
                    modified_profile["traditional_401k_contrib"] = current_401k + additional
            
            optimized_projection = self.calculate_tax_projection(modified_profile)
            scenarios.append({
                "name": opt.description,
                "projection": optimized_projection,
                "total_savings": opt.annual_savings
            })
        
        # Combined scenario (all optimizations)
        combined_profile = profile.copy()
        combined_savings = 0
        
        for opt in optimizations:
            combined_savings += opt.annual_savings
            # Apply all optimizations (simplified)
        
        combined_projection = self.calculate_tax_projection(combined_profile)
        scenarios.append({
            "name": "All Optimizations Combined",
            "projection": combined_projection,
            "total_savings": combined_savings
        })
        
        return scenarios
    
    def _calculate_allocation_efficiency(self, profile: Dict[str, any]) -> float:
        """Calculate current asset allocation efficiency score"""
        
        # Simplified efficiency calculation
        # In practice, would analyze actual holdings
        
        has_traditional = profile.get("traditional_401k_balance", 0) > 0
        has_roth = profile.get("roth_ira_balance", 0) > 0
        has_taxable = profile.get("taxable_account_balance", 0) > 0
        
        efficiency_score = 0
        
        if has_traditional:
            efficiency_score += 30  # Points for tax-deferred accounts
        if has_roth:
            efficiency_score += 30  # Points for tax-free accounts
        if has_taxable:
            efficiency_score += 25  # Points for tax-efficient flexibility
        
        # Bonus for diversification
        account_types = sum([has_traditional, has_roth, has_taxable])
        efficiency_score += account_types * 5
        
        return min(100, efficiency_score)
    
    def _estimate_asset_location_savings(self, profile: Dict[str, any]) -> float:
        """Estimate annual tax savings from optimal asset location"""
        
        total_portfolio = (profile.get("traditional_401k_balance", 0) + 
                          profile.get("roth_ira_balance", 0) + 
                          profile.get("taxable_account_balance", 0))
        
        if total_portfolio == 0:
            return 0
        
        # Estimate 0.5-1.5% annual savings from optimal location
        return total_portfolio * 0.01  # 1% savings estimate
    
    def _estimate_retirement_tax_rate(self, profile: Dict[str, any]) -> float:
        """Estimate tax rate in retirement"""
        
        current_income = profile.get("income", 75000)
        
        # Assume 70-80% income replacement in retirement
        retirement_income = current_income * 0.75
        
        # Simple estimation based on retirement income
        if retirement_income < 50000:
            return 0.12  # 12% bracket
        elif retirement_income < 100000:
            return 0.22  # 22% bracket
        else:
            return 0.24  # 24% bracket
    
    def _generate_priority_recommendations(self, optimizations: List[TaxOptimization]) -> List[str]:
        """Generate priority tax recommendations"""
        
        recommendations = []
        
        # Sort by savings potential and priority
        high_value = [opt for opt in optimizations if opt.annual_savings > 2000]
        
        for opt in high_value[:3]:
            recommendations.append(f"{opt.description} - Save ${opt.annual_savings:,.0f} annually")
        
        # Add general recommendations
        if len(optimizations) > 3:
            total_additional_savings = sum(opt.annual_savings for opt in optimizations[3:])
            recommendations.append(f"Additional strategies could save ${total_additional_savings:,.0f}")
        
        return recommendations

# Example usage and testing
if __name__ == "__main__":
    # Example usage
    optimizer = TaxOptimizer(tax_year=2024)
    
    # Sample tax profile
    sample_profile = {
        "filing_status": "Single",
        "age": 35,
        "income": 85000,
        "traditional_401k_contrib": 10000,
        "traditional_ira_contrib": 0,
        "hsa_contrib": 2000,
        "itemized_deductions": 8000,
        "state_tax_rate": 5.0,
        "has_taxable_investments": True,
        "eligible_for_hsa": True,
        "charitable_giving_intent": True,
        "planned_donations": 3000
    }
    
    # Calculate comprehensive analysis
    analysis = optimizer.calculate_comprehensive_tax_analysis(sample_profile)
    
    print("Tax Optimization Analysis:")
    print(f"Current Tax: ${analysis['current_tax_situation'].total_tax:,.0f}")
    print(f"Total Optimization Potential: ${analysis['annual_savings_potential']:,.0f}")
    
    print("\nTop Optimization Strategies:")
    for i, opt in enumerate(analysis['optimization_strategies'][:3], 1):
        print(f"{i}. {opt.description} - Save ${opt.annual_savings:,.0f}")
