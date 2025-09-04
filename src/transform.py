from sqlalchemy import create_engine
import pandas as pd
from dotenv import load_dotenv
import os

def csv_to_postgres(csv_path, user, password, db_name, port, host='localhost', table_name='recipes'):
    df = pd.read_csv(csv_path)
    engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{db_name}')

    df.to_sql(table_name, engine, if_exists='replace', index=False)

if __name__ == '__main__':
    file_path = "../data/recipes_dup.csv"
    load_dotenv()
    db_name=os.getenv('DB_NAME')
    db_user=os.getenv('DB_USER')
    db_password=os.getenv('DB_PASSWORD')
    db_port=os.getenv('DB_PORT')
    csv_to_postgres(file_path, db_user, db_password, db_name, db_port)