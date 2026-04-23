import joblib
import logging
import os
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.metrics import classification_report
from src.data_loader import DataLoader, load_config
from src.features import get_preprocessing_pipeline # <-- This was missing or broken

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def run_training():
    # 0. Ensure models directory exists
    if not os.path.exists('models'):
        os.makedirs('models')
        logger.info("Created 'models/' directory.")

    # 1. Setup
    config = load_config()
    loader = DataLoader(config)
    
    # 2. Load and Split
    df = loader.load_raw_data()
    X_train, X_test, y_train, y_test = loader.split_data(df)
    
    # 3. Process Features
    logger.info("Fitting preprocessing pipeline...")
    preprocessor = get_preprocessing_pipeline(config)
    X_train_transformed = preprocessor.fit_transform(X_train)
    X_test_transformed = preprocessor.transform(X_test)
    
    # 4. Supervised Training (Random Forest)
    logger.info("Training Random Forest model (Supervised)...")
    model = RandomForestClassifier(
        n_estimators=config['model']['n_estimators'],
        max_depth=config['model']['max_depth'],
        random_state=config['data']['random_state'],
        n_jobs=-1 
    )
    model.fit(X_train_transformed, y_train)
    
    # 5. Unsupervised Training (Isolation Forest)
    logger.info("Training Isolation Forest (Unsupervised Anomaly Detection)...")
    iso_forest = IsolationForest(
        contamination=config['model']['contamination'],
        random_state=config['data']['random_state'],
        n_jobs=-1
    )
    iso_forest.fit(X_train_transformed)
    
    # 6. Evaluate Supervised Model
    logger.info("Evaluating model...")
    y_pred = model.predict(X_test_transformed)
    print("\n--- Supervised Model Performance Report ---")
    print(classification_report(y_test, y_pred))
    
    # 7. Save Artifacts
    logger.info("Saving models and pipeline...")
    joblib.dump(model, 'models/fraud_model.joblib')
    joblib.dump(iso_forest, 'models/anomaly_detector.joblib')
    joblib.dump(preprocessor, 'models/preprocessor.joblib')
    
    logger.info("Training complete. All artifacts saved in models/")

if __name__ == "__main__":
    run_training()