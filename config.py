import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_DIR = Path(__file__).resolve().parent
load_dotenv(PROJECT_DIR / '.env')
COMPANIES_PATH = PROJECT_DIR / os.getenv('COMPANIES_PATH', 'data/companies.json')

RV_LINK = os.environ['RV_LINK']
RV_TOKEN = os.environ['RV_TOKEN']
RV_CERT_PATH = PROJECT_DIR / os.environ['RV_CERT_PATH']

MP_LINK = os.environ['MP_LINK']
MP_TOKEN = os.environ['MP_TOKEN']
MP_CERT_PATH = PROJECT_DIR / os.environ['MP_CERT_PATH']
DATABASE_NAME = os.environ['DATABASE_NAME']

ASSET_ID_USERS = os.getenv('ASSET_ID_USERS')
ASSET_BINDING_RULES = os.getenv('ASSET_BINDING_RULES')
ASSET_PROFILING_RULES = os.getenv('ASSET_PROFILING_RULES')
