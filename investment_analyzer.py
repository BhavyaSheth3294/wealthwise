#!/usr/bin/env python3
"""
Investment Analyzer Module - WealthWise Personal Finance Platform

Advanced portfolio analysis, optimization, and investment recommendations
using Modern Portfolio Theory and risk-adjusted return analysis.

Features:
- Portfolio allocation analysis and optimization
- Risk-return profiling and benchmarking
- Asset correlation and diversification analysis  
- Rebalancing recommendations
- Performance attribution and analysis
- Tax-efficient investment strategies

Author: Bhavya Sheth
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import json
from enum import Enum
import scipy.optimize as sco
from scipy.stats import norm

class AssetClass(Enum):
    """Enumeration of asset classes for portfolio analysis"""
    STOCKS = "Stocks"
    BONDS = "Bonds"
    REAL_ESTATE = "Real Estate"  
    CASH = "Cash"
    COMMODITIES = "Commodities"
    INTERNATIONAL = "International"
    EMERGING_MARKETS = "Emerging Markets"

class RiskTolerance(Enum):
    """Risk tolerance levels for investment recommendations"""
    CONSERVATIVE = "Conservative"
    MODERATE = "Moderate"
    AGGRESSIVE = "Aggressive"

@dataclass
class PortfolioMetrics:
    """Data class for portfolio performance metrics"""
    expected_return: float
    volatility: float
    sharpe_ratio: float
    max_drawdown: float
    value_at_risk: float
    diversification_ratio: float

@dataclass
class AssetClassData:
    """Data class for asset class characteristics"""
    expected_return: float
    volatility: float
    correlation_matrix: Dict[str, float]
    expense_ratio: float
    liquidity: str  # high, medium, low

@dataclass
class InvestmentRecommendation:
    """Data class for investment recommendations"""
    action: str  # buy, sell, rebalance, hold
    asset_class: str
    current_allocation: float
    target_allocation: float
    amount_to_adjust: float
    reason: str
    priority: str  # high, medium, low
    tax_implications: str

class InvestmentAnalyzer:
    """
    Advanced investment portfolio analyzer with Modern Portfolio Theory optimization
    """
    
    def __init__(self):
        """Initialize with asset class data and market assumptions"""
        
        # Historical asset class data (annualized returns and volatility)
        self.asset_class_data = {
            AssetClass.STOCKS.value: AssetClassData(
                expected_return=0.10,
                volatility=0.16,
                correlation_matrix={},
                expense_ratio=0.003,
                liquidity="high"
            ),
            AssetClass.BONDS.value: AssetClassData(
                expected_return=0.04,
                volatility=0.05,
                correlation_matrix={},
                expense_ratio=0.002,
                liquidity="high"
            ),
            AssetClass.REAL_ESTATE.value: AssetClassData(
                expected_return=0.08,
                volatility=0.12,
                correlation_matrix={},
                expense_ratio=0.008,
                liquidity="medium"
            ),
            AssetClass.CASH.value: AssetClassData(
                expected_return=0.02,
                volatility=0.01,
                correlation_matrix={},
                expense_ratio=0.000,
                liquidity="high"
            ),
            AssetClass.COMMODITIES.value: AssetClassData(
                expected_return=0.06,
                volatility=0.20,
                correlation_matrix={},
                expense_ratio=0.005,
                liquidity="medium"
            ),
            AssetClass.INTERNATIONAL.value: AssetClassData(
                expected_return=0.09,
                volatility=0.18,
                correlation_matrix={},
                expense_ratio=0.004,
                liquidity="high"
            )
        }
        
        # Correlation matrix between asset classes
        self.correlation_matrix = np.array([
            [1.00, 0.15, 0.65, 0.05, 0.45, 0.85],  # Stocks
            [0.15, 1.00, 0.25, 0.10, 0.10, 0.20],  # Bonds
            [0.65, 0.25, 1.00, 0.05, 0.55, 0.60],  # Real Estate
            [0.05, 0.10, 0.05, 1.00, 0.00, 0.05],  # Cash
            [0.45, 0.10, 0.55, 0.00, 1.00, 0.50],  # Commodities
            [0.85, 0.20, 0.60, 0.05, 0.50, 1.00]   # International
        ])
        
        # Risk tolerance based allocations
        self.risk_based_allocations = {
            RiskTolerance.CONSERVATIVE.value: {
                AssetClass.STOCKS.value: 0.30,
                AssetClass.BONDS.value: 0.50,
                AssetClass.REAL_ESTATE.value: 0.10,
                AssetClass.CASH.value: 0.10
            },
            RiskTolerance.MODERATE.value: {
                AssetClass.STOCKS.value: 0.60,
                AssetClass.BONDS.value: 0.25,
                AssetClass.REAL_ESTATE.value: 0.10,
                AssetClass.CASH.value: 0.05
            },
            RiskTolerance.AGGRESSIVE.value: {
                AssetClass.STOCKS.value: 0.80,
                AssetClass.BONDS.value: 0.10,
                AssetClass.REAL_ESTATE.value: 0.05,
                AssetClass.CASH.value: 0.05
            }
        }
        
        # Age-based allocation adjustments
        self.age_adjustments = {
            "young": {"stocks_boost": 0.10, "bonds_reduction": -0.10},  # Under 35
            "middle": {"stocks_boost": 0.00, "bonds_reduction": 0.00},   # 35-50
            "mature": {"stocks_boost": -0.15, "bonds_reduction": 0.15}   # Over 50
        }
    
    def analyze_portfolio(self, portfolio_allocation: Dict[str, float], 
                         age: int, risk_tolerance: str) -> Dict[str, any]:
        """
        Comprehensive portfolio analysis with optimization recommendations
        
        Args:
            portfolio_allocation: Current allocation percentages by asset class
            age: Investor age for age-appropriate recommendations
            risk_tolerance: Risk tolerance level (Conservative, Moderate, Aggressive)
            
        Returns:
            Complete portfolio analysis with recommendations
        """
        
        # Calculate current portfolio metrics
        current_metrics = self.calculate_portfolio_metrics(portfolio_allocation)
        
        # Get optimal allocation recommendation
        optimal_allocation = self.get_optimal_allocation(age, risk_tolerance)
        optimal_metrics = self.calculate_portfolio_metrics(optimal_allocation)
        
        # Generate rebalancing recommendations
        rebalancing_recs = self.generate_rebalancing_recommendations(
            portfolio_allocation, optimal_allocation
        )
        
        # Risk analysis
        risk_analysis = self.analyze_portfolio_risk(portfolio_allocation)
        
        # Performance projections
        projections = self.project_portfolio_performance(portfolio_allocation, years=10)
        
        return {
            "current_allocation": portfolio_allocation,
            "recommended_allocation": optimal_allocation,
            "current_metrics": current_metrics,
            "optimal_metrics": optimal_metrics,
            "rebalancing_recommendations": rebalancing_recs,
            "risk_analysis": risk_analysis,
            "performance_projections": projections,
            "diversification_score": self.calculate_diversification_score(portfolio_allocation),
            "recommendations": self.generate_investment_recommendations(
                portfolio_allocation, optimal_allocation, current_metrics, risk_tolerance
            )
        }
    
    def calculate_portfolio_metrics(self, allocation: Dict[str, float]) -> PortfolioMetrics:
        """
        Calculate key portfolio metrics including risk and return
        
        Args:
            allocation: Portfolio allocation by asset class
            
        Returns:
            PortfolioMetrics object with calculated values
        """
        
        # Get expected returns and volatilities
        asset_returns = []
        asset_vols = []
        weights = []
        
        for asset_class, weight in allocation.items():
            if asset_class in self.asset_class_data and weight > 0:
                asset_data = self.asset_class_data[asset_class]
                asset_returns.append(asset_data.expected_return)
                asset_vols.append(asset_data.volatility)
                weights.append(weight / 100.0)  # Convert percentage to decimal
        
        weights = np.array(weights)
        returns = np.array(asset_returns)
        vols = np.array(asset_vols)
        
        # Portfolio expected return
        portfolio_return = np.sum(weights * returns)
        
        # Portfolio volatility (using correlation matrix)
        portfolio_variance = 0
        for i, w1 in enumerate(weights):
            for j, w2 in enumerate(weights):
                if i < len(self.correlation_matrix) and j < len(self.correlation_matrix):
                    correlation = self.correlation_matrix[i][j]
                    portfolio_variance += w1 * w2 * vols[i] * vols[j] * correlation
        
        portfolio_volatility = np.sqrt(portfolio_variance)
        
        # Sharpe ratio (assuming 2% risk-free rate)
        risk_free_rate = 0.02
        sharpe_ratio = (portfolio_return - risk_free_rate) / portfolio_volatility if portfolio_volatility > 0 else 0
        
        # Value at Risk (95% confidence, 1-year horizon)
        var_95 = portfolio_return - 1.65 * portfolio_volatility
        
        # Max drawdown estimation (simplified)
        max_drawdown = portfolio_volatility * 2.5  # Rough approximation
        
        # Diversification ratio
        weighted_avg_vol = np.sum(weights * vols)
        diversification_ratio = weighted_avg_vol / portfolio_volatility if portfolio_volatility > 0 else 1
        
        return PortfolioMetrics(
            expected_return=portfolio_return,
            volatility=portfolio_volatility,
            sharpe_ratio=sharpe_ratio,
            max_drawdown=max_drawdown,
            value_at_risk=var_95,
            diversification_ratio=diversification_ratio
        )
    
    def get_optimal_allocation(self, age: int, risk_tolerance: str) -> Dict[str, float]:
        """
        Calculate optimal portfolio allocation based on age and risk tolerance
        
        Args:
            age: Investor age
            risk_tolerance: Risk tolerance level
            
        Returns:
            Optimal allocation dictionary
        """
        
        # Start with base allocation for risk tolerance
        base_allocation = self.risk_based_allocations.get(risk_tolerance, 
                                                         self.risk_based_allocations[RiskTolerance.MODERATE.value])
        
        # Apply age-based adjustments
        age_category = self._get_age_category(age)
        adjustments = self.age_adjustments[age_category]
        
        optimal_allocation = base_allocation.copy()
        
        # Apply adjustments
        if AssetClass.STOCKS.value in optimal_allocation:
            optimal_allocation[AssetClass.STOCKS.value] += adjustments["stocks_boost"]
        
        if AssetClass.BONDS.value in optimal_allocation:
            optimal_allocation[AssetClass.BONDS.value] += adjustments["bonds_reduction"]
        
        # Ensure allocations sum to 100% and are non-negative
        total = sum(optimal_allocation.values())
        for asset_class in optimal_allocation:
            optimal_allocation[asset_class] = max(0, optimal_allocation[asset_class] / total * 100)
        
        return optimal_allocation
    
    def generate_rebalancing_recommendations(self, current_allocation: Dict[str, float], 
                                           target_allocation: Dict[str, float]) -> List[InvestmentRecommendation]:
        """
        Generate specific rebalancing recommendations
        
        Args:
            current_allocation: Current portfolio allocation
            target_allocation: Target portfolio allocation
            
        Returns:
            List of investment recommendations
        """
        
        recommendations = []
        
        for asset_class in set(list(current_allocation.keys()) + list(target_allocation.keys())):
            current_pct = current_allocation.get(asset_class, 0)
            target_pct = target_allocation.get(asset_class, 0)
            difference = target_pct - current_pct
            
            if abs(difference) > 2:  # Only recommend if difference > 2%
                
                if difference > 0:
                    action = "Increase"
                    reason = f"Underweight by {difference:.1f}% - increase allocation"
                else:
                    action = "Decrease"
                    reason = f"Overweight by {abs(difference):.1f}% - reduce allocation"
                
                # Determine priority based on magnitude of difference
                if abs(difference) > 10:
                    priority = "high"
                elif abs(difference) > 5:
                    priority = "medium"
                else:
                    priority = "low"
                
                recommendation = InvestmentRecommendation(
                    action=action,
                    asset_class=asset_class,
                    current_allocation=current_pct,
                    target_allocation=target_pct,
                    amount_to_adjust=difference,
                    reason=reason,
                    priority=priority,
                    tax_implications="Consider tax-advantaged accounts for rebalancing"
                )
                
                recommendations.append(recommendation)
        
        # Sort by priority and magnitude
        priority_order = {"high": 3, "medium": 2, "low": 1}
        recommendations.sort(key=lambda x: (priority_order[x.priority], abs(x.amount_to_adjust)), reverse=True)
        
        return recommendations
    
    def analyze_portfolio_risk(self, allocation: Dict[str, float]) -> Dict[str, any]:
        """
        Comprehensive portfolio risk analysis
        
        Args:
            allocation: Portfolio allocation by asset class
            
        Returns:
            Risk analysis results
        """
        
        metrics = self.calculate_portfolio_metrics(allocation)
        
        # Risk categorization
        if metrics.volatility < 0.08:
            risk_level = "Conservative"
        elif metrics.volatility < 0.15:
            risk_level = "Moderate"
        else:
            risk_level = "Aggressive"
        
        # Concentration risk analysis
        max_allocation = max(allocation.values()) if allocation else 0
        concentration_risk = "High" if max_allocation > 70 else "Medium" if max_allocation > 50 else "Low"
        
        # Correlation risk
        correlation_risk = self._assess_correlation_risk(allocation)
        
        # Liquidity analysis
        liquidity_score = self._calculate_liquidity_score(allocation)
        
        return {
            "overall_risk_level": risk_level,
            "volatility": metrics.volatility,
            "value_at_risk": metrics.value_at_risk,
            "max_drawdown": metrics.max_drawdown,
            "concentration_risk": concentration_risk,
            "correlation_risk": correlation_risk,
            "liquidity_score": liquidity_score,
            "diversification_benefits": metrics.diversification_ratio > 1.1,
            "risk_recommendations": self._generate_risk_recommendations(metrics, allocation)
        }
    
    def project_portfolio_performance(self, allocation: Dict[str, float], 
                                    years: int = 10, initial_value: float = 100000) -> Dict[str, any]:
        """
        Project portfolio performance over time with Monte Carlo simulation
        
        Args:
            allocation: Portfolio allocation
            years: Number of years to project
            initial_value: Initial portfolio value
            
        Returns:
            Performance projections and scenarios
        """
        
        metrics = self.calculate_portfolio_metrics(allocation)
        
        # Monte Carlo simulation parameters
        num_simulations = 1000
        annual_return = metrics.expected_return
        annual_volatility = metrics.volatility
        
        # Run simulations
        final_values = []
        
        np.random.seed(42)  # For reproducible results
        
        for _ in range(num_simulations):
            value = initial_value
            for year in range(years):
                annual_growth = np.random.normal(annual_return, annual_volatility)
                value *= (1 + annual_growth)
            final_values.append(value)
        
        final_values = np.array(final_values)
        
        # Calculate scenarios
        scenarios = {
            "optimistic": np.percentile(final_values, 90),
            "expected": np.median(final_values),
            "pessimistic": np.percentile(final_values, 10)
        }
        
        # Year-by-year median projection
        yearly_projections = []
        value = initial_value
        
        for year in range(years + 1):
            yearly_projections.append(value)
            if year < years:
                value *= (1 + annual_return)
        
        return {
            "scenarios": scenarios,
            "yearly_projections": yearly_projections,
            "probability_of_loss": (final_values < initial_value).mean(),
            "expected_annual_return": annual_return,
            "expected_total_return": (scenarios["expected"] / initial_value - 1),
            "volatility_annual": annual_volatility
        }
    
    def calculate_diversification_score(self, allocation: Dict[str, float]) -> float:
        """
        Calculate portfolio diversification score (0-100)
        
        Args:
            allocation: Portfolio allocation
            
        Returns:
            Diversification score
        """
        
        # Number of asset classes with meaningful allocation (>5%)
        num_assets = sum(1 for pct in allocation.values() if pct > 5)
        
        # Concentration penalty (based on Herfindahl index)
        weights_squared = sum((pct/100)**2 for pct in allocation.values())
        herfindahl_index = weights_squared
        
        # Base score from number of asset classes
        base_score = min(80, num_assets * 20)
        
        # Penalty for concentration
        concentration_penalty = herfindahl_index * 50
        
        # Final score
        diversification_score = max(0, base_score - concentration_penalty)
        
        return min(100, diversification_score)
    
    def generate_investment_recommendations(self, current_allocation: Dict[str, float],
                                          optimal_allocation: Dict[str, float],
                                          current_metrics: PortfolioMetrics,
                                          risk_tolerance: str) -> List[Dict[str, any]]:
        """
        Generate comprehensive investment recommendations
        
        Args:
            current_allocation: Current portfolio allocation
            optimal_allocation: Optimal allocation
            current_metrics: Current portfolio metrics
            risk_tolerance: Risk tolerance level
            
        Returns:
            List of investment recommendations
        """
        
        recommendations = []
        
        # Rebalancing recommendations
        if any(abs(optimal_allocation.get(asset, 0) - current_allocation.get(asset, 0)) > 5 
               for asset in set(list(current_allocation.keys()) + list(optimal_allocation.keys()))):
            recommendations.append({
                "category": "Portfolio Rebalancing",
                "recommendation": "Rebalance portfolio to optimal allocation for your age and risk tolerance",
                "priority": "high",
                "impact": f"Potential to improve expected return by {(self.calculate_portfolio_metrics(optimal_allocation).expected_return - current_metrics.expected_return)*100:.1f}%"
            })
        
        # Diversification recommendations
        diversification_score = self.calculate_diversification_score(current_allocation)
        if diversification_score < 70:
            recommendations.append({
                "category": "Diversification",
                "recommendation": "Improve portfolio diversification by adding underrepresented asset classes",
                "priority": "medium",
                "impact": "Reduced portfolio risk and improved risk-adjusted returns"
            })
        
        # Risk level recommendations
        if current_metrics.volatility > 0.20 and risk_tolerance == RiskTolerance.CONSERVATIVE.value:
            recommendations.append({
                "category": "Risk Management",
                "recommendation": "Portfolio risk too high for conservative tolerance - increase bond allocation",
                "priority": "high",
                "impact": "Better alignment with risk tolerance and sleep-at-night factor"
            })
        
        # International exposure
        international_pct = current_allocation.get(AssetClass.INTERNATIONAL.value, 0)
        if international_pct < 15:
            recommendations.append({
                "category": "Global Diversification",
                "recommendation": "Add international exposure to reduce home country bias",
                "priority": "medium",
                "impact": "Enhanced diversification and access to global growth opportunities"
            })
        
        # Emergency fund check
        cash_pct = current_allocation.get(AssetClass.CASH.value, 0)
        if cash_pct > 15:
            recommendations.append({
                "category": "Cash Optimization",
                "recommendation": "Excess cash allocation - consider moving to higher-return investments",
                "priority": "medium",
                "impact": "Potential for higher long-term returns"
            })
        
        return recommendations[:5]  # Return top 5 recommendations
    
    def _get_age_category(self, age: int) -> str:
        """Categorize age for allocation adjustments"""
        if age < 35:
            return "young"
        elif age <= 50:
            return "middle"
        else:
            return "mature"
    
    def _assess_correlation_risk(self, allocation: Dict[str, float]) -> str:
        """Assess correlation risk in portfolio"""
        # Simplified correlation risk assessment
        stock_related = (allocation.get(AssetClass.STOCKS.value, 0) + 
                        allocation.get(AssetClass.REAL_ESTATE.value, 0) +
                        allocation.get(AssetClass.INTERNATIONAL.value, 0))
        
        if stock_related > 80:
            return "High"
        elif stock_related > 60:
            return "Medium"
        else:
            return "Low"
    
    def _calculate_liquidity_score(self, allocation: Dict[str, float]) -> float:
        """Calculate portfolio liquidity score"""
        liquidity_weights = {
            AssetClass.CASH.value: 1.0,
            AssetClass.STOCKS.value: 0.9,
            AssetClass.BONDS.value: 0.9,
            AssetClass.INTERNATIONAL.value: 0.8,
            AssetClass.REAL_ESTATE.value: 0.6,
            AssetClass.COMMODITIES.value: 0.7
        }
        
        weighted_liquidity = 0
        for asset_class, weight in allocation.items():
            liquidity = liquidity_weights.get(asset_class, 0.5)
            weighted_liquidity += (weight / 100) * liquidity
        
        return weighted_liquidity * 100
    
    def _generate_risk_recommendations(self, metrics: PortfolioMetrics, 
                                     allocation: Dict[str, float]) -> List[str]:
        """Generate risk-specific recommendations"""
        recommendations = []
        
        if metrics.sharpe_ratio < 0.5:
            recommendations.append("Consider improving risk-adjusted returns through better diversification")
        
        if metrics.max_drawdown > 0.25:
            recommendations.append("High potential drawdown - consider adding defensive assets")
        
        if metrics.diversification_ratio < 1.2:
            recommendations.append("Limited diversification benefits - add uncorrelated assets")
        
        return recommendations
    
    def optimize_portfolio_mpt(self, expected_returns: np.array, 
                              covariance_matrix: np.array,
                              risk_tolerance: float = 0.5) -> np.array:
        """
        Modern Portfolio Theory optimization for maximum Sharpe ratio
        
        Args:
            expected_returns: Expected returns for each asset
            covariance_matrix: Asset covariance matrix
            risk_tolerance: Risk tolerance factor (0-1)
            
        Returns:
            Optimal portfolio weights
        """
        
        num_assets = len(expected_returns)
        risk_free_rate = 0.02
        
        # Objective function: maximize Sharpe ratio
        def neg_sharpe_ratio(weights):
            portfolio_return = np.sum(weights * expected_returns)
            portfolio_vol = np.sqrt(np.dot(weights, np.dot(covariance_matrix, weights)))
            return -(portfolio_return - risk_free_rate) / portfolio_vol
        
        # Constraints: weights sum to 1
        constraints = {'type': 'eq', 'fun': lambda x: np.sum(x) - 1}
        
        # Bounds: each weight between 0 and 1
        bounds = tuple((0, 1) for _ in range(num_assets))
        
        # Initial guess: equal weights
        initial_guess = np.array([1/num_assets] * num_assets)
        
        # Optimize
        result = sco.minimize(neg_sharpe_ratio, initial_guess, 
                             method='SLSQP', bounds=bounds, constraints=constraints)
        
        return result.x if result.success else initial_guess

# Example usage and testing
if __name__ == "__main__":
    # Example usage
    analyzer = InvestmentAnalyzer()
    
    # Sample portfolio allocation
    portfolio = {
        "Stocks": 60,
        "Bonds": 30,
        "Real Estate": 10,
        "Cash": 0
    }
    
    # Analyze portfolio
    analysis = analyzer.analyze_portfolio(portfolio, age=35, risk_tolerance="Moderate")
    
    print("Portfolio Analysis Results:")
    print(f"Expected Return: {analysis['current_metrics'].expected_return:.2%}")
    print(f"Volatility: {analysis['current_metrics'].volatility:.2%}")
    print(f"Sharpe Ratio: {analysis['current_metrics'].sharpe_ratio:.2f}")
    print(f"Diversification Score: {analysis['diversification_score']:.0f}")
    
    print("\nTop Recommendations:")
    for i, rec in enumerate(analysis['recommendations'][:3], 1):
        print(f"{i}. {rec['category']}: {rec['recommendation']}")
