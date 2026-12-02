# ABTestAnalyzer: A/B Testing and Data Analytics with Python and SQL

Loads two user groups into Postgres and runs a chi square test on whether their signup methods differ.

ABTestAnalyzer is a project for performing A/B testing and data analytics using Python and SQL. It utilizes Docker to set up and manage SQL instances, making it easy to handle database operations. The project includes an ETL pipeline to extract data from CSV files, transform it, and load it into a PostgreSQL database. Python scripts are then used to perform A/B testing and generate insights.

## Project Structure

```
ABTestAnalyzer/
├── data/
│   ├── users_a.csv
│   ├── users_b.csv
├── sql/
│   ├── create_tables.sql
│   ├── load_data.sql
├── tests/
│   ├── test_ab_testing.py
├── .github/workflows/ci.yml
├── db.py
├── etl.py
├── ab_testing.py
├── Dockerfile
├── docker-compose.yml
├── pytest.ini
├── requirements.txt
├── README.md
```

### Prerequisites

- Docker
- Python 3.12 (CI runs on 3.12)
- `pandas`, `psycopg2-binary`, `scipy` and `pytest`, pinned in `requirements.txt`. The binary build of psycopg2 installs without PostgreSQL client libraries.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/pragyapanda/ab-test-analyzer.git
   cd ab-test-analyzer
   ```

2. **Set up the Docker container:**
   ```bash
   docker-compose up -d
   ```
   On first start, Postgres runs every file in `sql/`. That creates the `users_a` and `users_b` tables and loads both CSV files into them.

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Usage

The scripts read the connection settings from the standard PostgreSQL environment variables. The defaults match `docker-compose.yml`:

| Variable | Default |
| --- | --- |
| `PGHOST` | `localhost` |
| `PGPORT` | `5432` |
| `PGDATABASE` | `abtestdb` |
| `PGUSER` | `postgres` |
| `PGPASSWORD` | `postgres` |

1. **Optional: load the data with Python instead of SQL:**
   ```bash
   python etl.py
   ```
   Only run this against empty tables. With `docker-compose up` the data is already loaded, and inserting the same `user_id` again fails on the primary key.

2. **Run the A/B testing script to perform analysis:**
   ```bash
   python ab_testing.py
   ```

### Output

The `ab_testing.py` script prints the signup methods for both groups, the result of the chi square test and a verdict at alpha 0.05:

```
Signup Methods for Group A:
signup_method
email     2
social    1
Name: count, dtype: int64

Signup Methods for Group B:
signup_method
email     2
social    1
Name: count, dtype: int64

Chi-Square Test Result:
Chi2: 0.0, p-value: 1.0
No significant difference in signup method (p >= 0.05).
```

The statistics live in `analyze(users_a_df, users_b_df)`. It needs no database. It returns the counts and share of each signup method per group, the chi square statistic, the p value and the verdict.

### Run the tests

```bash
pip install -r requirements.txt
pytest
```

The tests call `analyze` on the CSV files in `data/` and on a small synthetic case with a clear difference. They need no database. CI runs the same command on every push to `main` and on every pull request.

### License

This project is licensed under the MIT License.

### Contributing

Contributions are welcome! Please feel free to submit a pull request.

### Contact

For any questions or suggestions, please open an issue or contact the project maintainer.
