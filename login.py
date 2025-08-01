import sys

from bs4 import BeautifulSoup


def login(session, base_url, username, password):
    try:
        login_url = f"{base_url}/index.php?route=/"
        resp = session.get(login_url, timeout=10)
        resp.raise_for_status()

        soup = BeautifulSoup(resp.text, "html.parser")
        token = soup.find("input", {"name": "token"})["value"]
        set_session = soup.find("input", {"name": "set_session"})["value"]

        payload = {
            "set_session": set_session,
            "pma_username": username,
            "pma_password": password,
            "server": "1",
            "route": "/",
            "token": token,
        }

        response = session.post(login_url, data=payload, timeout=10)
        response.raise_for_status()

        return token
    except Exception as e:
        print(f"Authorization error: {e}")
        sys.exit(1)
