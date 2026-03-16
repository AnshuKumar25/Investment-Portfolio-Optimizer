# Investment Portfolio Optimizer

## 📌 Project Overview

The **Investment Portfolio Optimizer** is an interactive web application that helps users determine the **optimal allocation of investment capital across selected stocks**.

The application compares two classic optimization algorithms:

* **0/1 Knapsack (Dynamic Programming)**
* **Fractional Knapsack (Greedy Algorithm)**

The system fetches **real-time market data using the yfinance API**, calculates financial metrics such as expected returns and volatility, and then applies optimization algorithms to recommend the best investment strategy within a specified budget.

The platform also provides **visual analytics and comparative results** to help users understand **risk-return trade-offs and portfolio distribution**.

---

# 🎯 Objectives

* Optimize investment allocation within a fixed budget
* Compare **two algorithmic portfolio strategies**
* Fetch and analyze **real-time stock market data**
* Provide **visual insights into risk vs return**
* Demonstrate the application of **algorithmic optimization in finance**

---

# 🛠 Technology Stack

## Frontend

* **Streamlit** – Interactive dashboard and visualization interface

## Backend

* **Python** – Core programming language
* **yfinance API** – Fetches historical stock data
* **Pandas & NumPy** – Data processing and analysis

## Visualization

* **Matplotlib / Plotly / Streamlit Charts** – Graphs and financial visualizations

---

# 📊 Financial Metrics Used

The system computes several financial indicators:

* **Expected Annual Return**
* **Annualized Volatility (Risk)**
* **Sharpe-like Score**
* **Return-to-Cost Ratio**

These metrics help the optimizer evaluate **investment efficiency and risk exposure**.

---

# ⚙️ System Architecture

## 1️⃣ User Interface Layer

Built using **Streamlit**.

Features include:

* Sidebar inputs for:

  * Investment budget
  * Risk aversion parameter (α)
  * Stock ticker selection
* Interactive charts and tables

---

## 2️⃣ Data Layer

* Uses **yfinance API** to fetch **one year of historical stock prices**
* Calculates:

  * Daily returns
  * Annualized returns
  * Volatility
  * Performance scores

---

## 3️⃣ Computation Layer

Implements two optimization algorithms:

### 0/1 Knapsack

Dynamic programming approach where each stock is either:

* Selected
* Not selected

No fractional investment allowed.

### Fractional Knapsack

Greedy approach where:

* Stocks are ranked by **score-to-cost ratio**
* Budget is allocated proportionally
* Fractional investments are allowed.

---

## 4️⃣ Visualization Layer

The system displays several visual analytics:

* **Risk vs Return scatter plot**
* **Score per Cost bar chart**
* **Portfolio allocation results**
* **Comparative performance table**

---

# 🚀 Workflow

## Step 1: Run the Application

```bash id="run01"
streamlit run app.py
```

---

## Step 2: Set Investment Budget

Enter the total investment amount in the **sidebar budget field**.

Example:

```text id="bud01"
₹100000
```

---

## Step 3: Enter Stock Tickers

Provide stock ticker symbols separated by commas.

Examples:

### Indian Stocks (NSE)

```text id="stk01"
RELIANCE.NS, TCS.NS, INFY.NS
```

### US Stocks

```text id="stk02"
AAPL, MSFT, GOOG
```

The application will fetch real-time market data automatically.

---

## Step 4: Select Optimization Strategy

Users can choose between:

### Maximize Return Only

Focuses purely on **profit maximization** without considering risk.

### Maximize Sharpe-like Ratio

Balances **return and risk** using the **risk aversion parameter (α)**.

Higher α means:

* More penalty for risky stocks
* Safer portfolio allocation

---

## Step 5: Analyze Visualizations

### Risk vs Return Plot

Displays stock positions based on risk and return.

* Top-right → High return, high risk
* Top-left → Ideal zone (high return, low risk)

### Score per Cost Chart

Shows how efficient each stock is relative to its price.

The **Fractional Knapsack algorithm prioritizes stocks with the highest ratio**.

---

## Step 6: Compare Optimization Results

The system generates two portfolio recommendations.

### 0/1 Knapsack Portfolio

* Buy **exactly one unit of selected stocks**
* Suitable for **indivisible investments**

### Fractional Knapsack Portfolio

* Allows **partial investment**
* Utilizes budget perfectly
* Usually produces **higher theoretical profit**

---

# 🧠 Algorithms Used

## A. 0/1 Knapsack Algorithm (Dynamic Programming)

### Problem

Select stocks such that:

* Total cost ≤ budget
* Total profit is maximized

Each stock can only be chosen **once**.

### Approach

1. Construct a DP table of size:

```
(n+1) × (budget+1)
```

2. Use recursive relation to calculate optimal profit.
3. Backtrack to identify selected stocks.

### Use Case

Best suited for **indivisible investments**, such as:

* Real estate
* Large bonds
* Fixed assets

---

## B. Fractional Knapsack Algorithm (Greedy)

### Problem

Maximize profit when **assets can be divided fractionally**.

### Approach

1. Compute **score-to-cost ratio** for each stock
2. Sort stocks in descending order
3. Select stocks until budget is exhausted
4. Add fractional investment if necessary

### Use Case

Suitable for:

* Mutual funds
* ETFs
* Fractional stock trading

---

# 📂 Project Structure

```id="str01"
investment-portfolio-optimizer/
│
├── app.py
├── optimizer.py
├── data_fetcher.py
├── visualization.py
│
├── requirements.txt
└── README.md
```

---

# ▶️ How to Run the Project

## 1️⃣ Clone the Repository

```bash id="cmd01"
git clone https://github.com/AnshuKumar25/investment-portfolio-optimizer.git
```

---

## 2️⃣ Install Dependencies

```bash id="cmd02"
pip install -r requirements.txt
```

---

## 3️⃣ Run Streamlit App

```bash id="cmd03"
streamlit run app.py
```

---

## 4️⃣ Open the Application

Streamlit will automatically open the app in your browser.

Example:

```
http://localhost:8501
```

---

# 📚 Concepts Demonstrated

* Portfolio Optimization
* Dynamic Programming
* Greedy Algorithms
* Quantitative Finance
* Data Visualization
* Financial Data Analysis
* Interactive Web Applications

---

# 🔮 Future Enhancements

* Monte Carlo Portfolio Simulation
* Efficient Frontier Visualization
* Machine Learning for Stock Prediction
* Real-time portfolio tracking
* Portfolio diversification metrics

---

# 👨‍💻 Author

**Anshu Kumar**

Computer Science & Engineering Student

---

# 📜 License

This project is developed for **educational and research purposes in algorithmic finance and optimization**.
