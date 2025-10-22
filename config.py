import os
from datetime import datetime


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(BASE_DIR, 'results')
LOG_FILE = os.path.join(RESULTS_DIR, f'brute_force_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log')


LOGIN_URL = "https://www.instagram.com/api/v1/web/accounts/login/ajax/"
BASE_URL = "https://www.instagram.com/"


TIMEOUT = 10
MAX_RETRIES = 3


DELAY_BETWEEN_ATTEMPTS = 2