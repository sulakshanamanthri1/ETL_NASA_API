import os
import time
import pandas as pd
from supabase import create_client
from dotenv import load_dotenv

# Initialize Supabase
load_dotenv()
supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

def load_nasa_to_supabase():
    csv_path = "../data/staged/nasa_apod_transformed.csv"

    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Missing file: {csv_path}")

    df = pd.read_csv(csv_path)

    # Convert timestamps to strings
    df["inserted_at"] = pd.to_datetime(df["inserted_at"]).dt.strftime("%Y-%m-%dT%H:%M:%S")

    # Replace NaN with None
    df = df.where(pd.notnull(df), None)

    print("COLUMNS:", df.columns.tolist())

    batch_size = 20

    for i in range(0, len(df), batch_size):
        batch = df.iloc[i:i+batch_size].to_dict("records")

        # Insert into Supabase table nasa_apod
        supabase.table("nasa_apod").insert(batch).execute()

        print(f"Inserted rows {i+1} --- {min(i+batch_size, len(df))}")
        time.sleep(0.5)

    print("Finished loading NASA APOD data.")

if __name__ == "__main__":
    load_nasa_to_supabase()