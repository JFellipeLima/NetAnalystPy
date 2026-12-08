"""ENV variables load."""

from os import getenv
from dotenv import load_dotenv

load_dotenv()

variables = ["GP_TOKEN", "BASE_URL"]

for variable in variables:
    if not getenv(variable):
        raise EnvironmentError(
            f"Missing environment variable: {variable}"
        )

BASE_URL = getenv("BASE_URL")
TOKEN = getenv("GP_TOKEN")
