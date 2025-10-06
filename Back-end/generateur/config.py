# config.py
from datetime import date

DEFAULT_N = 200
SEED = 42
DEFAULT_OUT_DIR = "../generateur_output"

MIN_TOTAL_EXPERIENCE_MONTHS = 120
RELOCATION_RATE = 0.40
CURRENT_ROLE_OPEN_PROB = 0.60

EDU_START_YEAR_MIN = 2006
EDU_END_BUFFER_YEARS = 7
EDU_MAX_OVER_TODAY = date.today()

CORPORATE_DOMAIN_PROB = 0.60

PROJECTS_PER_PERSON_CHOICES = (2, 3, 4)

CLI_DESC = "Generate mock LinkedIn-like dataset (France studies, 10y+ experience, ISO dates)."


