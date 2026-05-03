from restaurant import app
from flask import render_template, request

# Hardcoded menu items (No DB)
MENU_ITEMS = [
    {"name": "Barbecue Salad", "description": "Delicious barbecue salad with fresh greens.", "price": 450, "source": "plate1.png"},
    {"name": "Salad with Fish", "description": "Fresh salad topped with grilled fish.", "price": 550, "source": "plate2.png"},
    {"name": "Spinach Salad", "description": "Healthy spinach salad with nuts and berries.", "price": 350, "source": "plate3.png"},
    {"name": "Roasted Chicken", "description": "Tender roasted chicken with herbs.", "price": 850, "source": "plate1.png"},
    {"name": "Beef Steak", "description": "Premium juicy beef steak cooked to perfection.", "price": 1250, "source": "plate2.png"},
    {"name": "Grilled Salmon", "description": "Fresh Atlantic salmon with lemon butter.", "price": 950, "source": "plate3.png"},
    {"name": "Pasta Carbonara", "description": "Creamy pasta with bacon and parmesan.", "price": 650, "source": "plate1.png"},
    {"name": "Margherita Pizza", "description": "Classic pizza with tomato, basil, and mozzarella.", "price": 550, "source": "plate2.png"},
    {"name": "Chocolate Lava Cake", "description": "Warm cake with a melting chocolate center.", "price": 300, "source": "plate3.png"},
    {"name": "Fruit Parfait", "description": "Fresh seasonal fruits with creamy yogurt.", "price": 250, "source": "plate1.png"}
]

# Hardcoded tables (No DB)
TABLES = [
    {"table": "Table 1", "time": "07:00 PM", "date": "2026-05-10", "accomodation": "2 Person"},
    {"table": "Table 2", "time": "08:30 PM", "date": "2026-05-10", "accomodation": "4 Person"},
    {"table": "Table 3", "time": "09:00 PM", "date": "2026-05-11", "accomodation": "6 Person"},
    {"table": "Table 4", "time": "07:30 PM", "date": "2026-05-11", "accomodation": "2 Person"}
]

@app.route('/')
@app.route('/home')
def home_page(): 
    return render_template('index.html')

@app.route('/menu', methods = ['GET'])
def menu_page():
    return render_template('menu.html', items = MENU_ITEMS)

@app.route('/table', methods = ['GET'])
def table_page():
    return render_template('table.html', tables = TABLES)

@app.route('/congrats')
def congrats_page():
    return render_template('congrats.html')

# (Authentication and Database logic removed)
