


import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read configuration
app_name = os.getenv("APP_NAME")
app_env = os.getenv("APP_ENV")
db_host = os.getenv("DB_HOST")
db_name = os.getenv("DB_NAME")
print("Application Name:", app_name)
print("Environment:", app_env)
print("Database Host:", db_host)
print("Database Name:", db_name)
print("new line added form the feature branch")

