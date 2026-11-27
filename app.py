from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px
from pathlib import Path

app = Flask(__name__)

# Location of the cleaned datasets
DATA_FOLDER = Path(__file__).resolve().parent / "data" / "cleaned"


# ---------------------------------------------------------
# Monthly Merchandise Sales
# ---------------------------------------------------------
def monthly_sales_chart(delivered_orders, selected_year):
    items = pd.read_csv(
        DATA_FOLDER / "order_items_clean.csv",
        usecols=["order_id", "price"]
    )

    sales = items.merge(
        delivered_orders[["order_id", "order_purchase_timestamp"]],
        on="order_id",
        validate="many_to_one"
    )

    sales["month"] = sales["order_purchase_timestamp"].dt.to_period("M")

    monthly = sales.groupby("month", as_index=False).agg(
        total_sales=("price", "sum"),
        units_sold=("order_id", "size")
    )

    monthly["month"] = monthly["month"].astype(str)

    fig = px.bar(
        monthly,
        x="month",
        y="total_sales",
        custom_data=["units_sold"],
        labels={
            "month": "Purchase Month",
            "total_sales": "Merchandise Sales (R$)"
        },
        title=f"Monthly Merchandise Sales | Delivered Orders ({selected_year})"
    )

    fig.update_traces(
        marker_color="#2563a6",
        hovertemplate=(
            "%{x}<br>"
            "Sales: R$%{y:,.2f}<br>"
            "Units sold: %{customdata[0]:,}"
            "<extra></extra>"
        )
    )

    fig.update_xaxes(type="category")
    fig.update_yaxes(tickprefix="R$", separatethousands=True)

    return fig.to_html(full_html=False, include_plotlyjs=False)


# ---------------------------------------------------------
# Top Product Categories by Number of Orders
# ---------------------------------------------------------
def category_orders_chart(selected_year):
    orders = pd.read_csv(
        DATA_FOLDER / "orders_clean.csv",
        usecols=["order_id", "order_purchase_timestamp"]
    )

    items = pd.read_csv(
        DATA_FOLDER / "order_items_clean.csv",
        usecols=["order_id", "product_id"]
    )

    products = pd.read_csv(
        DATA_FOLDER / "products_clean.csv",
        usecols=["product_id", "product_category_name_english"]
    )

    orders["order_purchase_timestamp"] = pd.to_datetime(
        orders["order_purchase_timestamp"]
    )

    orders = orders[
        orders["order_purchase_timestamp"].dt.year == int(selected_year)
    ]

    data = orders.merge(
        items,
        on="order_id"
    )

    data = data.merge(
        products,
        on="product_id"
    )

    category_orders = (
        data.groupby("product_category_name_english")["order_id"]
        .nunique()
        .reset_index(name="number_of_orders")
        .sort_values("number_of_orders", ascending=False)
        .head(10)
    )

    category_orders["product_category_name_english"] = (
        category_orders["product_category_name_english"]
        .str.replace("_", " ")
        .str.title()
    )

    # Reverse order so the largest category appears at the top
    category_orders = category_orders.sort_values(
        "number_of_orders",
        ascending=True
    )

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
        marker_color="#2563a6",
        texttemplate="%{text:,}",
        textposition="outside"
    )

    return fig.to_html(full_html=False, include_plotlyjs=False)


# ---------------------------------------------------------
# Dashboard
# ---------------------------------------------------------
@app.route("/", methods=["GET"])
def home():
    selected_year = request.args.get("year", "2018")

    # Load orders
    df = pd.read_csv(DATA_FOLDER / "orders_clean.csv")

    # Prepare dates
    df["actual_delivery"] = pd.to_datetime(
        df["order_delivered_customer_date"]
    )

    df["estimated_delivery"] = pd.to_datetime(
        df["order_estimated_delivery_date"]
    )

    df["order_purchase_timestamp"] = pd.to_datetime(
        df["order_purchase_timestamp"]
    )

    df["year"] = df["order_purchase_timestamp"].dt.year

    # Filter by selected dashboard year
    df = df[df["year"] == int(selected_year)]

    # -----------------------------------------------------
    # Fulfillment Performance
    # -----------------------------------------------------
    delivered_df = df[df["order_status"] == "delivered"].copy()

    delivered_df["is_late"] = (
        delivered_df["actual_delivery"]
        > delivered_df["estimated_delivery"]
    )

    sla_counts = (
        delivered_df["is_late"]
        .value_counts()
        .reset_index()
    )

    sla_counts.columns = ["Delivery Status", "Total Orders"]

    sla_counts["Delivery Status"] = sla_counts[
        "Delivery Status"
    ].map({
        True: "Late (Breach)",
        False: "On Time"
    })

    sla_counts["Total Orders"] = sla_counts["Total Orders"].astype(int)

    fulfillment_fig = px.pie(
        sla_counts,
        values="Total Orders",
        names="Delivery Status",
        title=(
            "Fulfillment Performance: "
            f"Late vs On-Time Deliveries ({selected_year})"
        ),
        color="Delivery Status",
        color_discrete_map={
            "Late (Breach)": "red",
            "On Time": "green"
        }
    )

    fulfillment_chart = fulfillment_fig.to_html(
        full_html=False,
        include_plotlyjs=False
    )

    # -----------------------------------------------------
    # Monthly Sales
    # -----------------------------------------------------
    sales_chart = monthly_sales_chart(
        delivered_df,
        selected_year
    )

    # -----------------------------------------------------
    # Product Category Orders
    # -----------------------------------------------------
    category_chart = category_orders_chart(
        selected_year
    )

    return render_template(
        "index.html",
        selected_year=selected_year,
        my_chart=fulfillment_chart,
        sales_chart=sales_chart,
        category_chart=category_chart
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)