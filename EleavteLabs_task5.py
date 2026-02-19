# -*- coding: utf-8 -*-

import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
from flask import Flask, jsonify, request
import os

# ==========================================
# TASK 3: WEB SCRAPER
# ==========================================
def run_task3_scraper():
    print("--- Running Task 3: Web Scraper ---")
    url = "https://www.bbc.com/news"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            headlines = [h.text.strip() for h in soup.find_all('h2')][:10] # Top 10

            with open("headlines.txt", "w", encoding="utf-8") as f:
                for idx, title in enumerate(headlines, 1):
                    f.write(f"{idx}. {title}\n")
            print("Success: headlines.txt created.")
    except Exception as e:
        print(f"Scraper Error: {e}")

# ==========================================
# TASK 5: DATA ANALYSIS (Using Pandas)
# ==========================================
def run_task5_analysis():
    print("\n--- Running Task 5: Data Analysis ---")
    # Create dummy data if CSV doesn't exist
    data = {
        'Product': ['Apples', 'Oranges', 'Bananas', 'Apples', 'Oranges'],
        'Sales': [100, 150, 80, 120, 200]
    }
    df = pd.DataFrame(data)
    df.to_csv('sales_data.csv', index=False)

    # Analyze
    df_loaded = pd.read_csv('sales_data.csv')
    product_sales = df_loaded.groupby('Product')['Sales'].sum()
    print("Sales Summary:")
    print(product_sales)

    # Visualization
    product_sales.plot(kind='bar')
    plt.title('Total Sales by Product')
    plt.savefig('sales_chart.png')
    print("Success: sales_chart.png created.")

# ==========================================
# TASK 4: REST API (Flask)
# ==========================================
app = Flask(__name__)
users = [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

@app.route('/users', methods=['POST'])
def add_user():
    new_user = request.json
    users.append(new_user)
    return jsonify(new_user), 201

if __name__ == "__main__":
    # Execute automation tasks first
    run_task3_scraper()
    run_task5_analysis()

    # Start the Flask API (This will keep the script running)
    print("\n--- Starting Task 4: Flask API (Server) ---")
    print("API is running on http://127.0.0.1:5000/users")
    app.run(debug=True)