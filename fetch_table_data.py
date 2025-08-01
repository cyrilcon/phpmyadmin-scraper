import sys

from bs4 import BeautifulSoup


def fetch_table_data(session, base_url, token, db, table_name):
    try:
        browse_url = f"{base_url}/index.php"
        params = {
            "route": "/sql",
            "server": "1",
            "db": db,
            "table": table_name,
            "pos": "0",
            "token": token,
        }

        response = session.get(browse_url, params=params, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        table = soup.find("table", class_="table_results")

        if not table:
            print("Table not found.")
            sys.exit(1)

        thead = table.find("thead")
        headers = [
            th["data-column"] for th in thead.find_all("th") if th.get("data-column")
        ]

        tbody = table.find("tbody")
        rows = []
        for tr in tbody.find_all("tr"):
            cols = tr.find_all("td")
            data_cells = [
                td.get_text(strip=True) for td in cols if td.has_attr("data-type")
            ]
            if data_cells:
                rows.append(data_cells)

        return headers, rows

    except Exception as e:
        print(f"Error loading table data: {e}")
        sys.exit(1)
