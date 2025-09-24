import pandas as pd
import psycopg2
import os
import time
from sqlalchemy import create_engine

class ETLPipeline:
    def __init__(self):
        self.db_config = {
            'host': os.getenv('DB_HOST', 'postgres-db'),
            'database': os.getenv('DB_NAME', 'etl_db'),
            'user': os.getenv('DB_USER', 'etl_user'),
            'password': os.getenv('DB_PASSWORD', 'etl_pass'),
            'port': os.getenv('DB_PORT', '5432')
        }
        
    def extract(self):
        """Extract data from CSV source"""
        print("Starting data extraction...")
        data = {
            'id': [1, 2, 3, 4, 5],
            'name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
            'age': [25, 30, 35, 28, 32],
            'salary': [50000, 60000, 70000, 55000, 65000],
            'department': ['IT', 'HR', 'Finance', 'IT', 'Marketing']
        }
        df = pd.DataFrame(data)
        print(f"Extracted {len(df)} records")
        return df
    
    def transform(self, df):
        """Transform the extracted data"""
        print("Starting data transformation...")
        # Add calculated fields
        df['salary_grade'] = df['salary'].apply(lambda x: 'High' if x > 60000 else 'Low')
        df['age_group'] = df['age'].apply(lambda x: 'Senior' if x > 30 else 'Junior')
        # Clean data
        df['name'] = df['name'].str.upper()
        print(f"Transformed {len(df)} records")
        return df
    
    def load(self, df):
        """Load data into PostgreSQL database"""
        print("Starting data loading...")
        connection_string = f"postgresql://{self.db_config['user']}:{self.db_config['password']}@{self.db_config['host']}:{self.db_config['port']}/{self.db_config['database']}"
        
        # Wait for database to be ready
        max_retries = 30
        for i in range(max_retries):
            try:
                engine = create_engine(connection_string)
                engine.connect()
                break
            except Exception as e:
                print(f"Waiting for database... ({i+1}/{max_retries})")
                time.sleep(2)
        
        # Load data
        df.to_sql('employees', engine, if_exists='replace', index=False)
        print(f"Loaded {len(df)} records to database")
    
    def run(self):
        """Run the complete ETL pipeline"""
        print("=== Starting ETL Pipeline ===")
        df = self.extract()
        df_transformed = self.transform(df)
        self.load(df_transformed)
        print("=== ETL Pipeline Completed ===")

if __name__ == "__main__":
    pipeline = ETLPipeline()
    pipeline.run()
