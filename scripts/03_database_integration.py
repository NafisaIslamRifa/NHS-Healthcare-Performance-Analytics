import pandas as pd
import psycopg2
from pathlib import Path
from getpass import getpass
from contextlib import closing

ROOT = Path(__file__).resolve().parent.parent

csv_path = ROOT / "data/processed/nhs_waiting_times.csv"

schema_path = ROOT / "sql/create_tables.sql"

password = getpass("Enter PostgreSQL password: ")

df = pd.read_csv(csv_path)

months = df["reporting_month"].unique().tolist()

with closing(
    psycopg2.connect(
        host="localhost",
        port=5432,
        database="nhs_analytics",
        user="postgres",
        password=password
    )
) as conn:

    with conn:

        with conn.cursor() as cursor:

            # Create the database table
            cursor.execute(
                schema_path.read_text()
            )

            # Replace previously imported snapshots
            # for only the months in the current CSV
            for month in months:

                cursor.execute(
                    """
                    DELETE FROM nhs_waiting_times
                    WHERE reporting_month = %s
                    """,
                    (month,)
                )

            # Bulk import CSV records
            with open(csv_path, "r", encoding="utf-8") as file:

                cursor.copy_expert(
                    """
                    COPY nhs_waiting_times (
                        region_code,
                        provider_code,
                        provider_name,
                        specialty_code,
                        specialty_name,
                        total_waiting,
                        within_18_weeks,
                        over_52_weeks,
                        over_65_weeks,
                        over_78_weeks,
                        reporting_month,
                        over_18_weeks,
                        performance_pct
                    )
                    FROM STDIN
                    WITH (FORMAT CSV, HEADER TRUE)
                    """,
                    file
                )

            cursor.execute(
                "SELECT COUNT(*) FROM nhs_waiting_times"
            )

            record_count = cursor.fetchone()[0]

            print("Data imported successfully.")
            print("Total database records:", record_count)