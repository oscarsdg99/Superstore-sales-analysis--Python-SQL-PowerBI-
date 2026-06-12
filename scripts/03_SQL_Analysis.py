# ============================================================
# SQL Analysis with SQLite
# Dataset: sample_superstore_clean.csv
# ============================================================
 
import sqlite3
import pandas as pd
 
pd.set_option("display.float_format", "{:,.2f}".format)
pd.set_option("display.max_columns", 20)
pd.set_option("display.width", 120)
 
# ============================================================ 
# 1. Load CSV
# ============================================================

df = pd.read_csv(r"data/clean/sample_superstore_clean.csv")
con = sqlite3.connect(r"data/clean/superstore.db")
df.to_sql("orders", con, if_exists="replace", index=False)
print("Database ready: superstore.db")
print(f"Table 'orders': {len(df):,} rows\n")
 
 
def run(title, sql):
    """Run a query, print results, return DataFrame."""
    result = pd.read_sql_query(sql, con)
    print(f"{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")
    print(result.to_string(index=False))
    print()
    return result
 
 
# ============================================================
# QUERY 1 - Revenue, Profit & Margin by Category
# ============================================================
q1 = run("Q1 · Revenue, Profit & Margin by Category", """
    SELECT
        category,
        ROUND(SUM(sales), 2)                          AS total_revenue,
        ROUND(SUM(profit), 2)                         AS total_profit,
        ROUND(AVG(profit_margin) * 100, 2)            AS avg_margin_pct,
        COUNT(*)                                       AS num_orders
    FROM orders
    GROUP BY category
    ORDER BY total_revenue DESC;
""")
 
# ============================================================
# QUERY 2 — Top 10 Sub-Categories by Profit
# ============================================================
q2 = run("Q2 · Top 10 Sub-Categories by Profit", """
    SELECT
        category,
        sub_category,
        ROUND(SUM(sales), 2)           AS total_revenue,
        ROUND(SUM(profit), 2)          AS total_profit,
        ROUND(AVG(profit_margin)*100, 2) AS avg_margin_pct
    FROM orders
    GROUP BY category, sub_category
    ORDER BY total_profit DESC
    LIMIT 10;
""")
 
# ============================================================
# QUERY 3 — Loss-Making Sub-Categories
# ============================================================
q3 = run("Q3 · Loss-Making Sub-Categories", """
    SELECT
        sub_category,
        ROUND(SUM(sales), 2)             AS total_revenue,
        ROUND(SUM(profit), 2)            AS total_profit,
        ROUND(AVG(profit_margin)*100, 2) AS avg_margin_pct,
        ROUND(AVG(discount)*100, 2)      AS avg_discount_pct
    FROM orders
    GROUP BY sub_category
    HAVING total_profit < 0
    ORDER BY total_profit ASC;
""")
 
# ============================================================
# QUERY 4 — Revenue & Profit by Region
# ============================================================
q4 = run("Q4 · Revenue & Profit by Region", """
    SELECT
        region,
        ROUND(SUM(sales), 2)              AS total_revenue,
        ROUND(SUM(profit), 2)             AS total_profit,
        ROUND(AVG(profit_margin)*100, 2)  AS avg_margin_pct,
        COUNT(DISTINCT state)             AS num_states,
        COUNT(*)                          AS num_orders
    FROM orders
    GROUP BY region
    ORDER BY total_profit DESC;
""")
 
# ============================================================
# QUERY 5 — Discount Impact on Profit (bucketed)
# ============================================================
q5 = run("Q5 · Discount Impact on Profit", """
    SELECT
        CASE
            WHEN discount = 0            THEN '0% — No discount'
            WHEN discount <= 0.10        THEN '1–10%'
            WHEN discount <= 0.20        THEN '11–20%'
            WHEN discount <= 0.30        THEN '21–30%'
            WHEN discount <= 0.50        THEN '31–50%'
            ELSE '> 50%'
        END                                    AS discount_bucket,
        COUNT(*)                               AS num_orders,
        ROUND(AVG(profit), 2)                  AS avg_profit,
        ROUND(AVG(profit_margin)*100, 2)       AS avg_margin_pct,
        ROUND(SUM(sales), 2)                   AS total_revenue
    FROM orders
    GROUP BY discount_bucket
    ORDER BY avg_profit DESC;
""")
 
# ============================================================
# QUERY 6 — Top 10 States by Revenue (with Window Function)
# ============================================================
q6 = run("Q6 · Top 10 States by Revenue (Window Functions)", """
    SELECT
        state,
        region,
        ROUND(total_revenue, 2)          AS total_revenue,
        ROUND(total_profit, 2)           AS total_profit,
        ROUND(avg_margin_pct, 2)         AS avg_margin_pct,
        revenue_rank,
        ROUND(
            total_revenue * 100.0 /
            SUM(total_revenue) OVER (), 2
        )                                AS revenue_share_pct
    FROM (
        SELECT
            state,
            region,
            SUM(sales)                         AS total_revenue,
            SUM(profit)                        AS total_profit,
            AVG(profit_margin) * 100           AS avg_margin_pct,
            RANK() OVER (ORDER BY SUM(sales) DESC) AS revenue_rank
        FROM orders
        GROUP BY state, region
    )
    WHERE revenue_rank <= 10
    ORDER BY revenue_rank;
""")
 
# ============================================================
# QUERY 7 — Segment Performance by Region
# ============================================================
q7 = run("Q7 · Segment Performance by Region", """
    SELECT
        region,
        segment,
        COUNT(*)                          AS num_orders,
        ROUND(SUM(sales), 2)              AS total_revenue,
        ROUND(SUM(profit), 2)             AS total_profit,
        ROUND(AVG(profit_margin)*100, 2)  AS avg_margin_pct
    FROM orders
    GROUP BY region, segment
    ORDER BY region, total_profit DESC;
""")
 
# ============================================================
# 2. Export all results to Excel
# ============================================================
output_file = "sql_results.xlsx"
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    sheets = {
        "Q1_Category":       q1,
        "Q2_Top_SubCat":     q2,
        "Q3_Loss_SubCat":    q3,
        "Q4_Region":         q4,
        "Q5_Discount_Impact":q5,
        "Q6_Top10_States":   q6,
        "Q7_Segment_Region": q7,
    }
    for sheet_name, data in sheets.items():
        data.to_excel(writer, sheet_name=sheet_name, index=False)
 
print(f"Results exported to: {output_file}")
 
con.close()
print("Done. Database connection closed.")