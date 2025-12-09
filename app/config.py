import os 
from dotenv import load_dotenv

load_dotenv() 

API_KEY = os.getenv("BLAND_API_KEY")

if not API_KEY:
    raise RuntimeError('BLAND_API_KEY is missing in .env file')

BLAND_CALL_URL = 'https://api.bland.ai/v1/calls'
ANALYZE_URL = 'https://api.bland.ai/v1/calls/{call_id}/analyze'
STOP_CALL_URL = 'https://api.bland.ai/v1/calls/{call_id}/stop'
CALL_DETAILS_URL = 'https://api.bland.ai/v1/calls/{call_id}'

HTTP_TIMEOUT = 30.0