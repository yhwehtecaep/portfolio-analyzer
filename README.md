# Portfolio Analyzer
**A Python-based portfolio management and analysis tool for quantitative finance enthusiasts and portfolio managers.**
Portfolio Analyzer is a modular, command-line application designed to help users monitor, manage, and analyze multi-asset investment portfolios.
Built with Python and an object-oriented architecture, the project provides tools for tracking portfolio holdings, evaluating asset allocation, monitoring portfolio balances, and managing positions across different financial markets.
The project is part of **YHW Quant Lab**, an ongoing exploration of quantitative finance, financial engineering, and computational investment analysis.
---
## Overview
Managing a diversified portfolio requires more than tracking individual asset prices. Understanding portfolio composition, position sizes, asset allocation, and available capital is equally important.
Portfolio Analyzer addresses these fundamental portfolio management tasks through a structured Python application.
It currently supports multiple asset classes, including:
- Equities (US stocks)
- Nigerian equities (NGX)
- Cryptocurrencies
- Exchange-Traded Funds (ETFs)
- Commodities
- Foreign exchange (Forex)
The application uses a modular architecture that separates portfolio data, market data, analytical operations, and user interaction.
---
## Features
### 1. Portfolio Management
- Display all portfolio holdings.
- Track individual asset quantities.
- Add new assets to an existing portfolio.
- Remove assets or reduce existing positions.
- Search for specific assets.
### 2. Portfolio Analytics
- Calculate individual asset values.
- Calculate total portfolio value.
- Determine individual asset weights.
- Identify the largest portfolio position.
- Identify the smallest portfolio position.
- Find the asset with the highest holding quantity.
- Calculate portfolio cash balance and total equity.
- Check portfolio status.
### 3. Multi-Asset Market Coverage
| Asset Class | Examples |
|---|---|
| US Equities | AAPL, MSFT, NVDA, TSLA |
| Nigerian Equities | DANGCEM, MTNN, GTCO, ZENITHBANK |
| Cryptocurrency | BTC, ETH, SOL, BNB |
| ETFs | SPY, QQQ, VOO |
| Commodities | GOLD, SILVER, OIL |
| Forex | EURUSD, GBPUSD, USDJPY |
### 4. Watchlist
Users can access a predefined watchlist to monitor selected financial assets independently of their portfolio holdings.
---
## Project Architecture
```text
portfolio-analyzer/
│
├── analyzer.py     # Portfolio calculations and analytical logic
├── display.py      # Portfolio presentation and menu interface
├── main.py         # Application entry point and user interaction
├── market.py       # Market data and supported asset universe
├── portfolio.py    # Initial portfolio holdings and quantities
└── to-do.txt       # Development notes and planned functionality
```
### Module Responsibilities
| Module | Responsibility |
|---|---|
| `analyzer.py` | Portfolio valuation, asset weights, balances, position analysis, and portfolio operations. |
| `display.py` | Displays portfolio information, analytical results, and application menus. |
| `main.py` | Coordinates application execution and user input. |
| `market.py` | Stores predefined market prices and organizes assets by category. |
| `portfolio.py` | Defines initial portfolio holdings and quantities. |
---
## Installation
### Requirements
- Python 3.10 or later
- Git
### 1. Clone the repository
```bash
git clone https://github.com/yhwehtecaep/portfolio-analyzer.git
```
### 2. Navigate into the project directory
```bash
cd portfolio-analyzer
```
### 3. Run the application
```bash
python main.py
```
---
## Usage
After running the application, an interactive menu appears.
```text
PORTFOLIO ANALYZER
1. Display Portfolio
2. Portfolio Balances
3. Number of Holdings
4. Largest Position
5. Smallest Position
6. Highest Quantity
7. Portfolio Status
8. Watchlist
9. Search Asset
10. Add Asset
11. Remove Asset
0. Exit
```
Enter the corresponding option to perform an operation.
### Portfolio Analysis
Selecting `1` displays portfolio holdings alongside their quantities, market prices, individual values, and portfolio weights.
The application also calculates the total portfolio value.
### Portfolio Balances
Selecting `2` displays:
- Portfolio Value
- Cash Balance
- Total Equity
### Managing Holdings
Users can select options to search for, add, or remove assets from their portfolio.
---
## Technology Stack
| Technology | Application |
|---|---|
| Python | Core programming language |
| Object-Oriented Programming | Application architecture |
| Dictionaries | Portfolio and market data management |
| Git & GitHub | Version control and project management |
The project currently uses Python's built-in functionality without requiring external libraries.
---
## Development Roadmap
Portfolio Analyzer is an evolving project. The current implementation establishes the foundation for more advanced portfolio analytics.
Planned areas of development include:
- [ ] Portfolio allocation analysis.
- [ ] Portfolio total return calculations.
- [ ] Unrealized and realized profit/loss tracking.
- [ ] Historical market data integration.
- [ ] Risk and return metrics.
- [ ] Portfolio volatility analysis.
- [ ] Correlation analysis between assets.
- [ ] Sharpe ratio and Sortino ratio calculations.
- [ ] Maximum drawdown analysis.
- [ ] Modern Portfolio Theory (MPT) implementation.
- [ ] Efficient frontier construction.
- [ ] Portfolio optimization.
- [ ] Interactive data visualizations.
- [ ] Automated portfolio reporting.
The long-term objective is to evolve the application into a comprehensive quantitative portfolio research and analytics platform.
---
## Current Limitations
The current implementation is an early-stage portfolio management application.
Some limitations include:
- Market prices are predefined rather than retrieved from live financial data providers.
- Portfolio holdings are maintained in Python dictionaries.
- Portfolio changes are not persisted between application sessions.
- Historical performance and transaction-level accounting are not yet implemented.
- Advanced quantitative risk and optimization models remain under development.
---
## Disclaimer
This project is developed for educational and quantitative finance research purposes.
Market prices are illustrative predefined values and should not be interpreted as real-time financial data.
Portfolio calculations and outputs are not intended to constitute investment advice or recommendations.
---
## Author
**DARA PEACE UDOCHUKWU**
GitHub: [@yhwehtecaep](https://github.com/yhwehtecaep)
Project: [Portfolio Analyzer](https://github.com/yhwehtecaep/portfolio-analyzer)
*Building quantitative tools for understanding financial markets.*
