import pandas as pd
import json
import sys, os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from feature_engineer import FeatureEngineer, Transaction
from pattern_detector import PatternDetector

# Initialize components
feature_engineer = FeatureEngineer()
pattern_detector = PatternDetector()

def calculate_ml_score(detection_request: dict) -> dict:
    """Calculate ML-based pattern similarity score"""
    current_tx_dict = detection_request['Transaction']
    historical_tx_dict = detection_request['HistoricalTransactions']
    
    # Convert to objects
    current_tx = Transaction(**current_tx_dict)
    historical_tx = [Transaction(**tx) for tx in historical_tx_dict]
    
    print(f"Processing {len(historical_tx)} transactions for ML analysis...")
    
    if len(historical_tx) < 2:
        print("Insufficient historical data for ML analysis")
        return {
            'transactionId': current_tx.TransactionId,
            'mlConfidence': 0.0,
            'mlExplanation': 'Insufficient historical data'
        }
    
    # Extract features
    features_df = feature_engineer.extract_features(current_tx, historical_tx)
    
    # Fit pattern detector
    pattern_detector.fit(features_df)
    
    # Calculate current transaction features
    current_date = pd.to_datetime(current_tx.TransactionDate)
    current_features = {
        'day_of_month': current_date.day,
        'day_of_week': current_date.dayofweek,
        'amount': current_tx.Amount,
        'days_since_last': features_df['days_since_last'].mean() if len(features_df) > 0 else 30,
        'amount_ratio': features_df['amount_ratio'].mean() if len(features_df) > 0 else 1.0,
        'is_same_period': 1
    }
    
    # Calculate pattern score
    ml_confidence = pattern_detector.calculate_pattern_score(current_features, features_df)
    
    print(f"ML pattern analysis complete - similarity: {ml_confidence:.2f}")
    
    return {
        'transactionId': current_tx.TransactionId,
        'mlConfidence': ml_confidence,
        'mlExplanation': f'ML pattern similarity: {ml_confidence:.2f}'
    }

# For Azure Functions compatibility
def main(msg: str) -> None:
    """Azure Functions entry point"""
    detection_request = json.loads(msg)
    result = calculate_ml_score(detection_request)
    return result