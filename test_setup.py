from src.data_loader import DataLoader, load_config
from src.features import get_preprocessing_pipeline

# 1. Load Config
config = load_config()

# 2. Load Data
loader = DataLoader(config)
df = loader.load_raw_data()

# 3. Test Pipeline
X_train, X_test, y_train, y_test = loader.split_data(df)
pipe = get_preprocessing_pipeline(config)

X_train_transformed = pipe.fit_transform(X_train)
print(f"Data processed successfully. Shape: {X_train_transformed.shape}")
print("Fraud cases in training set:", sum(y_train))