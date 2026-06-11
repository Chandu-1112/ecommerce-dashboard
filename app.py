import streamlit as st
import mysql.connector
import pandas as pd
from google import genai

# ===================== PAGE CONFIG =====================
st.set_page_config(page_title="E-Commerce Dashboard", layout="wide")
st.title("🛒 E-Commerce Dashboard with AI Chatbot")

# ===================== GEMINI CLIENT =====================
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

# ===================== DATABASE CONNECTION =====================
conn = mysql.connector.connect(
    host=st.secrets["DB_HOST"],
    user=st.secrets["DB_USER"],
    password=st.secrets["DB_PASSWORD"],
    database=st.secrets["DB_NAME"]
)

# ===================== FUNCTIONS =====================

def run_query(query):
    return pd.read_sql(query, conn)


def generate_sql(question):
    prompt = f"""
You are a SQL expert.

Convert the user question into ONLY a valid MySQL query.

Rules:
- Output ONLY SQL
- No explanation
- No markdown
- Only SELECT queries
- Use JOINs when needed

Schema:
customers(customer_id, name, city, signup_date)
products(product_id, product_name, category, price)
orders(order_id, customer_id, order_date)
order_items(order_item_id, order_id, product_id, quantity)

Question:
{question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    sql = response.text.strip()

    # CLEAN OUTPUT
    sql = sql.replace("```sql", "").replace("```", "")

    return sql


# ===================== KPI SECTION =====================

total_revenue = run_query("""
SELECT SUM(p.price * oi.quantity) AS revenue
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id;
""")

total_orders = run_query("""
SELECT COUNT(*) AS orders FROM orders;
""")

total_customers = run_query("""
SELECT COUNT(*) AS customers FROM customers;
""")

col1, col2, col3 = st.columns(3)

col1.metric("💰 Revenue", f"{total_revenue.iloc[0,0]}")
col2.metric("📦 Orders", total_orders.iloc[0,0])
col3.metric("👥 Customers", total_customers.iloc[0,0])

st.divider()

# ===================== CHART =====================

st.subheader("📊 Revenue by Category")

category_data = run_query("""
SELECT p.category, SUM(p.price * oi.quantity) AS revenue
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.category;
""")

st.bar_chart(category_data.set_index("category"))

st.divider()

# ===================== TABLE =====================

st.subheader("🧾 Recent Orders")

orders_data = run_query("""
SELECT o.order_id, c.name, o.order_date
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
ORDER BY o.order_date DESC;
""")

st.dataframe(orders_data)

st.divider()

# ===================== AI CHATBOT =====================

st.subheader("🤖 AI Chatbot (Ask your data)")

user_question = st.text_input("Ask anything about your e-commerce data")

if st.button("Ask AI"):

    if user_question:

        sql = generate_sql(user_question)

        st.write("### Generated SQL")
        st.code(sql)

        try:
            if not sql.lower().strip().startswith("select"):
                st.error("Only SELECT queries are allowed!")
            else:
                result = run_query(sql)

                st.write("### Answer")
                st.dataframe(result)

        except Exception as e:
            st.error(f"SQL Error: {e}")