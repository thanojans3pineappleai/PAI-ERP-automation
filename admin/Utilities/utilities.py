import os
from dotenv import load_dotenv

load_dotenv()

MAIN_USER = (os.getenv("ADMIN_USERNAME"), os.getenv("ADMIN_PASSWORD"))
USERNAME, PASSWORD = MAIN_USER

EMPLOYEE_NAME = "Thulasi"
LEAVE_EMPLOYEE_NAME = "aafi"
PROJECT_NAME = "ERP"
