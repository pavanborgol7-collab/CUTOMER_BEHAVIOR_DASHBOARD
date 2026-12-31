# CustomerIQ: Customer Behaviour Analytics

**Live app:** [CustomerIQ](https://customer-behaviour-dashboard.streamlit.app/)

## 1. The Problem
Retail businesses collect a lot of customer data, but raw rows in a spreadsheet don't easily show who is buying, what they buy or when sales are strongest. Without that view, decisions about stock, marketing and offers rely largely on guesswork.

## 2. How I Solved It
I built an interactive dashboard using Python, Pandas, Plotly and Streamlit on a dataset of 3,900 customer records.

- Loaded the customer shopping data with Pandas
- Added filters for gender, category, season and subscription status
- Showed key metrics: customers, total sales, average purchase and average rating
- Charted sales by category, season, gender and payment method

## 3. How the Business Benefits
- **Inventory planning:** see which categories sell in each season and stock accordingly
- **Targeted marketing:** compare customer groups to decide whom to target
- **Subscription strategy:** compare the spending of subscribers and non-subscribers
- **Checkout decisions:** see which payment methods account for the most sales
- **Faster decisions:** get answers through filters instead of manual spreadsheet work

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
