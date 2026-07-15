import os
from dotenv import load_dotenv
# load dotenv values from .env file
load_dotenv()
# read environment variables
ELASTIC_URL = os.getenv("ELASTIC_URL")
EMPLOYEE_INDEX = os.getenv("EMPLOYEE_INDEX")
