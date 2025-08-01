from os import environ

import requests
from dotenv import load_dotenv
from tabulate import tabulate

from fetch_table_data import fetch_table_data
from login import login


def main():
    load_dotenv()

    BASE_URL = environ.get("BASE_URL")
    USERNAME = environ.get("USERNAME")
    PASSWORD = environ.get("PASSWORD")
    DB_NAME = environ.get("DB_NAME")
    TABLE_NAME = environ.get("TABLE_NAME")

    session = requests.Session()
    token = login(session, BASE_URL, USERNAME, PASSWORD)
    headers, rows = fetch_table_data(session, BASE_URL, token, DB_NAME, TABLE_NAME)

    print(tabulate(rows, headers=headers, tablefmt="rounded_grid"))


if __name__ == "__main__":
    main()
