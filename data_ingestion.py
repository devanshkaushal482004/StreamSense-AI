import pandas as pd
import numpy as np
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

def fetch_data():
    """
    Simulates fetching data by generating synthetic mock data for the AAVAIL project.
    We'll predict 'revenue' based on 'country' and some user engagement metrics.
    """
    np.random.seed(42)
    countries = ['all', 'uk', 'us', 'eire', 'germany']
    
    data = []
    for _ in range(1000):
        country = np.random.choice(countries)
        views = np.random.randint(1, 100)
        duration = np.random.uniform(5.0, 120.0)
        # Base revenue logic
        if country == 'us':
            revenue = views * 0.5 + duration * 0.1 + np.random.normal(0, 2)
        elif country == 'uk':
            revenue = views * 0.4 + duration * 0.15 + np.random.normal(0, 2)
        else:
            revenue = views * 0.3 + duration * 0.1 + np.random.normal(0, 2)
            
        data.append([country, views, duration, max(0, revenue)])
        
    df = pd.DataFrame(data, columns=['country', 'views', 'duration', 'revenue'])
    
    file_path = os.path.join(DATA_DIR, 'mock_aavail_data.csv')
    df.to_csv(file_path, index=False)
    print(f"Data successfully generated and saved to {file_path}")
    return df

def load_data():
    """Loads the ingested data."""
    file_path = os.path.join(DATA_DIR, 'mock_aavail_data.csv')
    if not os.path.exists(file_path):
        return fetch_data()
    return pd.read_csv(file_path)

if __name__ == "__main__":
    fetch_data()
