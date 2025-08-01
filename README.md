# phpMyAdmin Scraper

Python CLI tool to log into phpMyAdmin, fetch a database table via HTTP, and display it prettily. Uses requests,
BeautifulSoup, python-dotenv, and tabulate.

# Running the Application

1. Clone the repository:
   ```sh
   git clone https://github.com/cyrilcon/phpmyadmin-scraper.git
   ```

2. Navigate to the project directory:
   ```sh
   cd phpmyadmin-scraper
   ```

3. Create .env file.

> [!NOTE]\
> Each `.env` parameter is described in the [environment configuration](#environment-configuration) section below.

4. Build the Docker image:
   ```sh
   docker build -t phpmyadmin-scraper .
   ```

5. Run the Docker container:
   ```sh
   docker run --rm phpmyadmin-scraper
   ```

# Environment Configuration

| Parameter    | Description                          |
|--------------|--------------------------------------|
| `BASE_URL`   | Base URL of the phpMyAdmin instance  |
| `USERNAME`   | Username for phpMyAdmin login        |
| `PASSWORD`   | Password for phpMyAdmin login        |
| `DB_NAME`    | Name of the database to access       |
| `TABLE_NAME` | Name of the table to fetch data from |

> [!WARNING]\
> Before starting the application, copy `.env.template` to `.env` and fill in the values.
