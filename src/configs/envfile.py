"""ENV variables load"""
from os import getenv
import dotenv


dotenv.load_dotenv()

keys = dotenv.dotenv_values()
variables = ["GP_TOKEN", "BASE_URL"]

for i in variables:
    if i not in keys:
        raise KeyError

BASE_URL = getenv("BASE_URL")
TOKEN = getenv("GP_TOKEN")
