import pandas as pd
import numpy as np

def generate_data(n=1000):
    data = {
        'amount': np.random.uniform(1, 5000, n),
        'oldbalanceOrg': np.random.uniform(0, 10000, n),
        'newbalanceOrig': np.random.uniform(0, 10000, n),
        'oldbalanceDest': np.random.uniform(0, 10000, n),
        'newbalanceDest': np.random.uniform(0, 10000, n),
        'type': np.random.choice(['PAYMENT', 'TRANSFER', 'CASH_OUT', 'DEBIT'], n),
        'is_fraud': np.random.choice([0, 1], n, p=[0.98, 0.02])
    }
    df = pd.DataFrame(data)
    df.to_csv('data/raw/transactions.csv', index=False)
    print("Mock data generated in data/raw/transactions.csv")

if __name__ == "__main__":
    import os
    os.makedirs('data/raw', exist_ok=True)
    generate_data()