import pandas as pd
from sqlalchemy import create_engine

# 1. Database Connection Settings
DB_USER = 'root' 
DB_PASSWORD = 'user1234' # <-- CHANGE THIS
DB_HOST = 'localhost'
DB_NAME = 'support_signal_db'

# Create the connection engine
engine = create_engine(f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}")

def load_csv_to_mysql(csv_filepath, client_id=1):
    print(f"Reading data from {csv_filepath}...")
    
    # 2. Read the CSV using Pandas
    df = pd.read_csv(csv_filepath)
    
    # 3. Add the mandatory columns required by our database schema
    df['client_id'] = client_id
    df['source_system'] = 'CSV_Upload'
    df['ticket_status'] = 'Open'
    
    print(f"Loaded {len(df)} tickets. Pushing to MySQL...")
    
    # 4. Push the data to the 'tickets' table in MySQL
    try:
        df.to_sql(name='tickets', con=engine, if_exists='append', index=False)
        print("Success! Data securely written to the database.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Run the function pointing to the data folder
    load_csv_to_mysql('../data/sample_tickets.csv')