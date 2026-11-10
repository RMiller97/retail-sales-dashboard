# Retail Sales Analytics Dashboard
A web-based analytics dashboard engineered to evaluate e-commerce sales performance, delivery logistics, and customer geography using the Brazilian E-Commerce Public Dataset by Olist.

## Architecture
**Backend:** Python, Flask
**ORM:** SQLAlchemy
**Frontend/Visualization:** Plotly, HTML/CSS
**Data Processing:** Pandas

## Key Metrics Tracked
* Revenue and order volume trends across product categories.
* Delivery timeline efficiency and freight value analysis.
* Customer geographic distribution mapping.
* Order status tracking and customer review scores.

## Setup & Installation
1. Clone the repository:
    `git clone https://github.com/RMiller97/retail-sales-dashboard.git`
2. Navigate to the project directory:
    `cd retail-sales-dashboard`
3. Create and activate a virtual environment:
    `python -m venv venv`
    `source venv/bin/activate` # On Windows use `venv\Scripts\Activate`
4. Install dependencies:
    `pip install -r requirements.txt`
5. Download the Brazilian E-Commerce dataset from Kaggle and place the CSV files in the `/data/raw/` directory

## Usage
1. Run the data ingestion script to clean and load the CSV data into the SQL database:
    `python src/ingest_data.py`
2. Initialize the application:
    `flask run`
3. Access the dashboard via `http://127.0.0.1:5000` to view interactive Plotly visualizations.
