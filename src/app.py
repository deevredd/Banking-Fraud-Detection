import time
import uuid
import io
import joblib
import pandas as pd
import uvicorn
import boto3
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# 1. Define the Transaction Shape
class Transaction(BaseModel):
    step: int
    amount: float
    oldbalanceOrg: float
    newbalanceOrig: float
    oldbalanceDest: float
    newbalanceDest: float
    type: str

app = FastAPI(title="Production Fraud Detection API - Cloud Enabled")

# --- MIDDLEWARE LAYER ---

# Question 7: Enable CORS for React/Next.js Frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with your specific domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Question 8: Production Stability & Request Tracing Middleware
@app.middleware("http")
async def stability_trace_middleware(request: Request, call_next):
    start_time = time.time()
    # Generate a unique Correlation ID for every single request
    request_id = str(uuid.uuid4())
    
    # Store ID in request state for use in logging or internal logic
    request.state.request_id = request_id
    
    response = await call_next(request)
    
    # Calculate Latency (Crucial for debugging production bottlenecks)
    process_time = time.time() - start_time
    
    # Structured Logging: Mimics what you would see in AWS CloudWatch
    print(f"RID: {request_id} | Method: {request.method} | Path: {request.url.path} | "
          f"Status: {response.status_code} | Latency: {process_time:.4f}s")
    
    # Return the ID to the client in headers (Question 8: Stabilizing/Debugging)
    response.headers["X-Correlation-ID"] = request_id
    return response

# --- DATA & MODEL LOADING ---

def load_model_from_s3(bucket_name, model_key):
    """Question 3: Real S3 Integration"""
    try:
        s3 = boto3.client('s3')
        response = s3.get_object(Bucket=bucket_name, Key=model_key)
        return joblib.load(io.BytesIO(response['Body'].read()))
    except Exception as e:
        print(f"S3 Load Error: {e}")
        return None

# Local Fallback (for development)
try:
    MODEL = joblib.load('models/fraud_model.joblib')
    ANOMALY_MODEL = joblib.load('models/anomaly_detector.joblib')
    PIPELINE = joblib.load('models/preprocessor.joblib')
except Exception as e:
    print(f"Local Load Error: {e}. Ensure 'models/' directory exists.")

# --- API ENDPOINTS ---

@app.post("/predict")
async def predict_fraud(tx: Transaction, request: Request):
    """Question 5: Integrated ML feature into a live product"""
    try:
        # Access the Correlation ID from middleware for targeted logging
        rid = request.state.request_id
        
        input_df = pd.DataFrame([tx.model_dump()])
        processed_tx = PIPELINE.transform(input_df)
        
        # Supervised Logic
        is_fraud = int(MODEL.predict(processed_tx)[0])
        prob = float(MODEL.predict_proba(processed_tx)[0][1])
        
        # Unsupervised Logic (Anomaly Detection)
        is_anomaly = 1 if ANOMALY_MODEL.predict(processed_tx)[0] == -1 else 0
        
        return {
            "verdict": "FLAGGED" if (is_fraud or is_anomaly) else "CLEARED",
            "fraud_probability": round(prob, 4),
            "supervised_flag": is_fraud,
            "anomaly_flag": is_anomaly,
            "correlation_id": rid  # Essential for production support
        }
    except Exception as e:
        # Question 8: Proper Error Handling for Production Stability
        print(f"Prediction Error [RID: {request.state.request_id}]: {e}")
        raise HTTPException(status_code=500, detail="Internal server error during inference.")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)