import pandas as pd
import logging
import yaml
import os

logger = logging.getLogger(__name__)

def load_config(config_path="config.yaml"):
    with open(config_path, "r") as f:
        return yaml.safe_load(f)

class DataLoader:
    def __init__(self, config):
        self.config = config

    def load_raw_data(self):
        path = self.config['data']['raw_path']
        logger.info(f"Loading massive dataset: {path}")
        
        dtypes = {
            'step': 'int32',
            'type': 'category',
            'amount': 'float32',
            'oldbalanceOrg': 'float32',
            'newbalanceOrig': 'float32',
            'oldbalanceDest': 'float32',
            'newbalanceDest': 'float32',
            'isFraud': 'int8'
        }
        
        if not os.path.exists(path):
            logger.error(f"File not found: {path}")
            raise FileNotFoundError(f"Ensure the Kaggle file is at {path}")

        df = pd.read_csv(path, dtype=dtypes)
        logger.info(f"Successfully loaded {len(df)} rows.")
        return df

    def split_data(self, df):
        from sklearn.model_selection import train_test_split
        
        target = self.config['data']['target_column']
        
        # 1. Separate Fraud and Non-Fraud
        fraud_df = df[df[target] == 1]
        non_fraud_df = df[df[target] == 0]
        
        logger.info(f"Original distribution: Fraud={len(fraud_df)}, Normal={len(non_fraud_df)}")

        # 2. Downsample 'Normal' transactions to 100k for speed
        # This prevents the Mac from hanging while keeping high accuracy
        non_fraud_downsampled = non_fraud_df.sample(n=100000, random_state=42)
        
        # 3. Combine back together
        balanced_df = pd.concat([fraud_df, non_fraud_downsampled])
        
        # Drop columns that are unique IDs or non-numeric (except 'type' which we encode)
        X = balanced_df.drop(columns=[target, 'nameOrig', 'nameDest', 'isFlaggedFraud'], errors='ignore')
        y = balanced_df[target]
        
        logger.info(f"New training set size: {len(balanced_df)} rows")
        
        return train_test_split(
            X, y, 
            test_size=self.config['data']['test_size'], 
            random_state=self.config['data']['random_state'],
            stratify=y
        )