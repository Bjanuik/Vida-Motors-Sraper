from flask import Flask, render_template
import os

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "secret")

# Example deals to show immediately
example_deals = [
    {"year": 2017, "make": "Toyota", "model": "Corolla", "price": 5200000, "discount": 18},
    {"year": 2015, "make": "Honda", "model": "Civic", "price": 4500000, "discount": 22},
    {"year": 2018, "make": "Hyundai", "model": "Tucson", "price": 7800000, "discount": 16},
]

@app.route("/")
def index():
    return render_template("deals.html", deals=example_deals)

@app.route("/settings")
def settings():
    return render_template("settings.html")
