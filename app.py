import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt

# ---------- App Configuration ----------
st.set_page_config(page_title="Portfolio Optimizer", layout="wide")
st.title("📈 Investment Portfolio Optimizer")
st.write("Compare two classic optimization strategies to find the most profitable stock allocation for your budget.")

# ---------- Knapsack Algorithm Helpers ----------

def knapsack_01_dp(costs, scores, budget):
    """Solves the 0/1 Knapsack problem using dynamic programming."""
    n = len(costs)
    budget_int = int(budget)
    dp = [[0 for _ in range(budget_int + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost = int(costs[i - 1])
        score = scores[i - 1]
        for w in range(budget_int + 1):
            if cost <= w:
                dp[i][w] = max(dp[i - 1][w], score + dp[i - 1][w - cost])
            else:
                dp[i][w] = dp[i - 1][w]

    # Backtrack to find chosen items
    chosen_indices = []
    w = budget_int
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen_indices.append(i - 1)
            w -= int(costs[i - 1])
    
    return chosen_indices[::-1]

def fractional_knapsack_greedy(costs, scores, budget):
    """Solves the Fractional Knapsack problem using a greedy approach."""
    n = len(costs)
    # Calculate score-to-cost ratio, handling potential division by zero
    ratios = [(scores[i] / costs[i] if costs[i] > 0 else 0, i) for i in range(n)]
    ratios.sort(key=lambda x: x[0], reverse=True)
    
    fractions = [0.0] * n
    current_cost = 0.0

    for ratio, i in ratios:
        if current_cost + costs[i] <= budget:
            fractions[i] = 1.0
            current_cost += costs[i]
        else:
            remaining_budget = budget - current_cost
            fractions[i] = remaining_budget / costs[i]
            current_cost += remaining_budget
            break # Knapsack is full
            
    return fractions

# ---------- Sidebar Inputs ----------
st.sidebar.header("Controls")
budget = st.sidebar.number_input("Total Budget (₹)", min_value=1000, value=100000, step=1000)

st.sidebar.subheader("Data Source")
default_tickers = "RELIANCE.NS, TCS.NS, HDFCBANK.NS, INFY.NS, SBIN.NS, BAJFINANCE.NS, ITC.NS, MARUTI.NS"
tickers_input = st.sidebar.text_area("Enter Stock Tickers (comma-separated)", default_tickers)
tickers = [t.strip().upper() for t in tickers_input.split(',') if t.strip()]

# ---------- Data Fetching & Processing ----------
# Replace your current get_stock_data function with this one

@st.cache_data
def get_stock_data(tickers_list):
    """
    Fetches and processes stock data with enhanced debugging.
    Check the terminal for print statements if you see errors on the web page.
    """
    st.write(f"Attempting to download data for: `{'`, `'.join(tickers_list)}`...")
    
    # Part 1: Attempt to download data from yfinance
    try:
        full_data = yf.download(tickers_list, period="1y", auto_adjust=True)
        if full_data.empty:
            st.error(f"No data returned from Yahoo Finance. Tickers might be invalid or delisted: {tickers_list}")
            return None
    except Exception as e:
        st.error(f"A network error occurred during the download: {e}")
        st.info("This is often due to a firewall or network issue. Please check your connection and try again.")
        return None

    # Part 2: Process the data if the download was successful
    try:
        # Select the 'Close' price column
        data = full_data['Close']
        
        # Handle if only one ticker was successfully returned
        if isinstance(data, pd.Series):
            data = data.to_frame(name=tickers_list[0])

        # Clean data by removing tickers that failed to download
        data = data.dropna(axis=1, how='all')
        if data.empty:
            st.error(f"All specified tickers failed to download or have no valid data: {tickers_list}")
            return None
        
        # Calculate financial metrics
        log_returns = np.log(data / data.shift(1))
        expected_returns_annual = log_returns.mean() * 252
        costs = data.iloc[-1]
        risks_annual = log_returns.std() * np.sqrt(252)
        
        df = pd.DataFrame({
            'ticker': data.columns,
            'cost': costs,
            'expected_return_pct': expected_returns_annual,
            'risk_pct': risks_annual
        })
        df['expected_return_value'] = df['cost'] * df['expected_return_pct']
        return df.dropna()

    except Exception as e:
        st.error(f"An error occurred while processing the downloaded data: {e}")
        return None

df = get_stock_data(tickers)

if df is not None:
    st.sidebar.subheader("Optimization Strategy")
    strategy = st.sidebar.radio("Score based on:", ("Maximize Sharpe-like Ratio", "Maximize Return Only"))
    alpha = 0.0
    if strategy == "Maximize Sharpe-like Ratio":
        alpha = st.sidebar.slider("Risk Aversion α", 0.0, 5.0, 1.0, step=0.1, help="Higher alpha penalizes risky stocks more.")

    # Calculate scores for optimization
    df['score'] = df.apply(
        lambda row: row['expected_return_value'] - alpha * row['cost'] * row['risk_pct'],
        axis=1
    )
    df['score_per_cost'] = df['score'] / df['cost']

    # ---------- NEW: Investment Analysis Visuals ----------
    st.markdown("### 📊 Investment Analysis Visuals")
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Risk vs. Return")
        fig, ax = plt.subplots()
        ax.scatter(df['risk_pct'], df['expected_return_pct'], alpha=0.7)
        ax.set_xlabel("Risk (Annualized Volatility)")
        ax.set_ylabel("Expected Return (Annualized)")
        ax.grid(True, linestyle='--', alpha=0.6)
        for i, ticker in enumerate(df['ticker']):
            ax.text(df['risk_pct'][i], df['expected_return_pct'][i], ticker, fontsize=9)
        st.pyplot(fig)

    with col2:
        st.subheader("Bang for Your Buck (Score / Cost)")
        df_sorted = df.sort_values('score_per_cost', ascending=False)
        fig, ax = plt.subplots()
        ax.bar(df_sorted['ticker'], df_sorted['score_per_cost'], color='skyblue')
        ax.set_ylabel("Score per Rupee")
        ax.set_xlabel("Ticker")
        plt.xticks(rotation=45, ha='right')
        st.pyplot(fig)

    # ---------- Run Both Optimizations ----------
    costs = df['cost'].tolist()
    scores = df['score'].tolist()
    
    # 0/1 Knapsack
    chosen_indices_01 = knapsack_01_dp(costs, scores, budget)
    portfolio_01 = df.iloc[chosen_indices_01]
    cost_01 = portfolio_01['cost'].sum()
    return_01 = portfolio_01['expected_return_value'].sum()
    risk_01 = np.average(portfolio_01['risk_pct'], weights=portfolio_01['cost']) if not portfolio_01.empty else 0

    # Fractional Knapsack
    fractions = fractional_knapsack_greedy(costs, scores, budget)
    portfolio_frac = df.copy()
    portfolio_frac['fraction'] = fractions
    portfolio_frac = portfolio_frac[portfolio_frac['fraction'] > 0]
    portfolio_frac['allocated_cost'] = portfolio_frac['cost'] * portfolio_frac['fraction']
    cost_frac = portfolio_frac['allocated_cost'].sum()
    return_frac = (portfolio_frac['expected_return_value'] * portfolio_frac['fraction']).sum()
    risk_frac = np.average(portfolio_frac['risk_pct'], weights=portfolio_frac['allocated_cost']) if not portfolio_frac.empty else 0

    st.markdown("---")
    st.header("💡 Optimization Results")
    
    # ---------- Display Side-by-Side Results ----------
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("0/1 Knapsack (All or Nothing)")
        st.write(f"**Total Profit:** ₹{return_01:,.2f}")
        st.write(f"**Total Cost:** ₹{cost_01:,.2f}")
        st.write(f"**Portfolio Risk:** {risk_01:.2%}")
        st.dataframe(portfolio_01[['ticker', 'cost', 'expected_return_value', 'risk_pct']])
        
    with col2:
        st.subheader("Fractional Knapsack (Divisible)")
        st.write(f"**Total Profit:** ₹{return_frac:,.2f}")
        st.write(f"**Total Cost:** ₹{cost_frac:,.2f}")
        st.write(f"**Portfolio Risk:** {risk_frac:.2%}")
        st.dataframe(portfolio_frac[['ticker', 'fraction', 'allocated_cost', 'expected_return_value']])

    # ---------- Final Summary ----------
    st.markdown("---")
    st.header("🏆 Final Comparison")
    summary_df = pd.DataFrame({
        "Method": ["0/1 Knapsack", "Fractional Knapsack"],
        "Expected Annual Profit (₹)": [return_01, return_frac],
        "Total Cost (₹)": [cost_01, cost_frac],
        "Portfolio Risk": [f"{risk_01:.2%}", f"{risk_frac:.2%}"]
    })
    st.dataframe(summary_df.set_index('Method'), use_container_width=True)
    st.caption("The Fractional Knapsack will almost always yield a higher profit as it can use the budget more efficiently. It's best suited for divisible assets like mutual funds or ETFs.")

else:
    st.error("Could not fetch stock data. Please check your ticker symbols and internet connection.")