import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "vehicle_monitor.db")
SECRET_KEY = os.getenv("SECRET_KEY", "default_secret_key")
