from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px
from pathlib import Path

app = Flask(__name__)


def category_orders_chart(selected_year=2018):
    # Locate the cleaned data files
    data_folder = Path(__file__).resolve().parent / "data" / "cleaned"

    # Load only the columns needed for this visualization
    orders = pd.read_csv(
        data_folder / "orders_clean.csv",
        usecols=["order_id", "order_purchase_timestamp"]
    )

    items = pd.read_csv(
        data_folder / "order_items_clean.csv",
        usecols=["order_id", "product_id"]
    )

    products = pd.read_csv(
        data_folder / "products_clean.csv",
        usecols=["product_id", "product_category_name_english"]
    )

    # Filter orders by year
    orders["order_purchase_timestamp"] = pd.to_datetime(
        orders["order_purchase_timestamp"]
    )

    orders = orders[
        orders["order_purchase_timestamp"].dt.year == selected_year
    ]

    # Connect orders to their product categories
    data = orders.merge(
        items,
        on="order_id"
    )

    data = data.merge(
        products,
        on="product_id"
    )

    # Count unique orders for each product category
    category_orders = (
        data.groupby("product_category_name_english")["order_id"]
        .nunique()
        .reset_index(name="number_of_orders")
        .sort_values("number_of_orders", ascending=False)
        .head(10)
    )

    # Make category names easier to read
    category_orders["product_category_name_english"] = (
        category_orders["product_category_name_english"]
        .str.replace("_", " ")
        .str.title()
    )

    # Reverse order so largest category appears at the top
    category_orders = category_orders.sort_values(
        "number_of_orders",
        ascending=True
    )

    # Create horizontal bar chart
    fig = px.bar(
        category_orders,
        x="number_of_orders",
        y="product_category_name_english",
        orientation="h",
        text="number_of_orders",
        labels={
            "number_of_orders": "Number of Orders",
            "product_category_name_english": "Product Category"
        },
        title=f"Top 10 Product Categories by Number of Orders ({selected_year})"
    )
    fig.update_traces(
    texttemplate="%{text:,}",
    textposition="outside"
    )
    return fig.to_html(full_html=False)

@app.route("/")
def home():
    selected_year = request.args.get("year", "2018")

    category_chart = category_orders_chart(int(selected_year))

    return render_template(
        "index.html",
        category_chart=category_chart,
        selected_year=selected_year
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)