import pandas as pd
from datetime import datetime
import numpy as np
from typing import List, Dict
from dataclasses import dataclass

@dataclass
class Transaction:
    TransactionId: str
    SenderId: str
    ReceiverId: str
    Amount: float
    TransactionDate: str

class FeatureEngineer:
    def __init__(self):
        self.feature_columns = [
            'day_of_month', 'day_of_week', 'amount', 
            'days_since_last', 'amount_ratio', 'is_same_period'
        ]
    
    def extract_features(self, current_tx: Transaction, historical_tx: List[Transaction]) -> pd.DataFrame:
        """Extract temporal and behavioral features"""
        features = []
        
        current_date = pd.to_datetime(current_tx.TransactionDate)
        
        for tx in historical_tx:
            tx_date = pd.to_datetime(tx.TransactionDate)
            
            feature_set = {
                'day_of_month': tx_date.day,
                'day_of_week': tx_date.dayofweek,
                'amount': tx.Amount,
                'days_since_last': (current_date - tx_date).days,
                'amount_ratio': current_tx.Amount / tx.Amount if tx.Amount != 0 else 1,
                'is_same_period': 1 if abs(tx_date.day - current_date.day) <= 3 else 0
            }
            features.append(feature_set)
        
        return pd.DataFrame(features)

    def calculate_temporal_similarity(self, current_tx: Transaction, historical_tx: List[Transaction]) -> float:
        """Calculate similarity based on day of month patterns"""
        if not historical_tx:
            return 0.0
            
        current_day = pd.to_datetime(current_tx.TransactionDate).day
        historical_days = [pd.to_datetime(tx.TransactionDate).day for tx in historical_tx]
        
        # Check for same day patterns (±3 days)
        similar_days = sum(1 for day in historical_days if abs(day - current_day) <= 3)
        return similar_days / len(historical_tx)