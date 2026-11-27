# Retail Sales Analytics Dashboard

A web-based analytics dashboard engineered to evaluate e-commerce sales performance and delivery logistics using the Brazilian E-Commerce Public Dataset by Olist.

## Architecture

**Backend:** Python, Flask  
**Frontend/Visualization:** Plotly, HTML/CSS  
**Data Processing:** Pandas

## Key Metrics Tracked

- Fulfillment performance through late vs. on-time deliveries.
- Monthly merchandise sales for delivered orders.
- Order volume across top product categories.
- Year-based performance comparisons for 2017 and 2018.

## Setup & Installation

1. Clone the repository:

   `git clone https://github.com/RMiller97/retail-sales-dashboard.git`

2. Navigate to the project directory:

   `cd retail-sales-dashboard`

3. Create and activate a virtual environment:

   `python -m venv .venv`

   macOS/Linux:

   `source .venv/bin/activate`

   Windows:

   `.venv\Scripts\activate`

4. Install dependencies:

   `pip install -r requirements.txt`

## Usage

1. Start the Flask application:

   `python app.py`

2. Open the dashboard in a browser:

   `http://127.0.0.1:5001`

3. Use the year dropdown to switch between 2017 and 2018 and view the interactive Plotly visualizations.