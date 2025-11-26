import pandas as pd
from datetime import datetime, timedelta
import random
from typing import List, Dict
from feature_engineer import FeatureEngineer, Transaction
from pattern_detector import PatternDetector

class MockBackendSimulator:
    def __init__(self):
        self.users = ["user_001", "user_002", "user_003"]
        self.receivers = ["ebuks_001", "payee_002", "merchant_003", "friend_004"]

    def generate_historical_transactions(self, user_id: str, receiver_id: str, months: int = 6) -> List[Transaction]:
        transactions = []
        base_date = datetime.now() - timedelta(days=30*months)

        for month in range(months):
            transaction_date = base_date + timedelta(
                days=30*month + 18 + random.randint(0, 4)
            )

            base_amount = 150000.0 + random.uniform(-30, 30)

            transaction = Transaction(
                TransactionId=f"hist_{user_id}_{receiver_id}_{month}",
                SenderId=user_id,
                ReceiverId=receiver_id,
                Amount=round(base_amount, 2),
                TransactionDate=transaction_date.isoformat()
            )

            transactions.append(transaction)

            if random.random() < 0.3:
                random_date = base_date + timedelta(
                    days=30*month + random.randint(1, 28)
                )
                random_amount = 50.0 + random.uniform(0, 100)

                random_transaction = Transaction(
                    TransactionId=f"hist_{user_id}_{receiver_id}_{month}_rand",
                    SenderId=user_id,
                    ReceiverId=receiver_id,
                    Amount=round(random_amount, 2),
                    TransactionDate=random_date.isoformat()
                )
                transactions.append(random_transaction)
        return transactions

    def generate_current_transaction(self, user_id: str, receiver_id: str, pattern_type: str = "recurring") -> Transaction:
        """Generate a new transaction that may follow historical patterns"""
        now = datetime.now()

        if pattern_type == "recurring":
            # create transaction around 20th (following pattern)
            transaction_date = datetime(now.year, now.month, 20) + timedelta(days=random.randint(-2, 2))

            amount = 150.0 + random.uniform(-20, 20)

        else:
            # Random transaction (not following pattern)
            transaction_date = now - timedelta(days=random.randint(1, 28))
            amount = random.uniform(50, 300)

        return Transaction(
            TransactionId=f"current_tx_{user_id}_{receiver_id}_{int(now.timestamp())}",
            SenderId=user_id,
            ReceiverId=receiver_id,
            Amount=round(amount, 2),
            TransactionDate=transaction_date.isoformat()
        )
    
class SimulationOrchestrator:
    def __init__(self):
        self.backend = MockBackendSimulator()
        self.feature_engineer = FeatureEngineer()
        self.pattern_detector = PatternDetector()

    def simulate_backend_to_ai_integration(self):
        """Simulate the complete folw from the backend to AI processing"""
        print("SIMULATING BACKEND -> AI INTEGRATION")
        print("=" * 60)

        test_scenerios = [
            ("user_001", "ebuks_001", "recurring", "Strong recurring pattern"),
            ("user_002", "payee_002", "recurring", "Moderate recurring pattern"),
            ("user_003", "merchant_003", "random", "No pattern - random transactions"),
        ]

        for user_id, receiver_id, pattern_type, description in test_scenerios:
            print(f"\nTesting: {description}")
            print("-" * 40)

            # step 1: Backend provides historical data (simulatinf database query)
            historical_tx = self.backend.generate_historical_transactions(
                user_id=user_id,
                receiver_id=receiver_id,
                months=6
            )

            # step 2: Backend receives new transaction (simulating API call)
            current_tx = self.backend.generate_current_transaction(
                user_id, receiver_id, pattern_type
            )

            # step 3: Backend formats data for AI processing (simulating servic Bus message)
            detection_request = self._format__detection_request(
                current_tx, historical_tx
            )

            # step 4: Process through AI pipeline
            self._process_ai_pipeline(detection_request)

    def _format__detection_request(self, current_tx: Transaction, historical_tx: List[Transaction]) -> Dict:
        """Format data exactly as it would come from backend Service Bus"""
        return {
            "Transaction": {
                "TransactionId": current_tx.TransactionId,
                "SenderId": current_tx.SenderId,
                "ReceiverId": current_tx.ReceiverId,
                "Amount": current_tx.Amount,
                "TransactionDate": current_tx.TransactionDate
            },
            "HistoricalTransactions": [
                {
                    "TransactionId": tx.TransactionId,
                    "SenderId": tx.SenderId,
                    "ReceiverId": tx.ReceiverId,
                    "Amount": tx.Amount,
                    "TransactionDate": tx.TransactionDate
                }
                for tx in historical_tx
            ]
        }
    def _process_ai_pipeline(self, detection_request: Dict):
        """Process through the complete AI pipeline (Rule Engine + ML)"""

        # step 1: Rule Engine Processing
        print("RULE ENGINE PROCESSING...")
        rule_result = self._simulate_rule_engine(detection_request)
        print(f"Rule Confidence: {rule_result['ruleConfidence']:.2f}")
        if rule_result['ruleExplanation']:
            print(f"Rule Explanation: {rule_result['ruleExplanation']}")

        # step 2: ML Engine Processing
        print("ML ENGINE PROCESSING...")
        ml_result = self._simulate_ml_scorer(detection_request)
        print(f"ML Confidence: {ml_result['mlConfidence']:.2f}")
        print(f"ML Explanation: {ml_result['mlExplanation']}")

        # step 3: Decision Engine
        print("DECISION ENGINE PROCESSING...")
        final_decision = self._simulate_decision_engine(rule_result, ml_result)
        print(f"Final Confidence: {final_decision['finalConfidence']:.2f}")
        print(f"Should Notify: {final_decision['shouldNotify']}")
        print(f"Final Explanation: {final_decision['explanation']}\n")

        # step 4: Show feature analysis
        self._show_feature_analysis(detection_request)

    def _simulate_rule_engine(self, detection_request: Dict)-> Dict:
        """Simulate Rule Engine processing (using your existing code)"""
        # Import the rule engine function
        from rule_engine import apply_rules
        return apply_rules(detection_request)
        
    def _simulate_ml_scorer(self, detection_request: Dict) -> Dict:
        """Simulate ML Scorer processing (using your existing code)"""
        # Import the ML scorer function
        from ml_scorer import calculate_ml_score
        return calculate_ml_score(detection_request)
    
    def _simulate_decision_engine(self, rule_result: Dict, ml_result: Dict) -> Dict:
        """Simulate Decision Engine processing (using your existing code)"""
        # Import the decision engine function
        from decision_engine import make_decision
        return make_decision(rule_result, ml_result)
    
    def _show_feature_analysis(self, detection_request: Dict):
        """Show detailed feature analysis for debugging"""
        print("\n FEATURE ANALYSIS:")
        print("-" * 30)

        current_tx_dict = detection_request["Transaction"]
        historical_tx_dicts = detection_request["HistoricalTransactions"]

        current_tx = Transaction(**current_tx_dict)
        historical_tx = [Transaction(**tx) for tx in historical_tx_dicts]

        # Extract and display features
        features_df = self.feature_engineer.extract_features(current_tx, historical_tx)

        print(f"Historical transactions analyzed: {len(historical_tx)}")
        print(f"Features extracted: {list(features_df.columns)}")

        # Show temporal pattern analysis
        current_date = pd.to_datetime(current_tx.TransactionDate)
        historical_days = [pd.to_datetime(tx.TransactionDate).day for tx in historical_tx]

        similar_days = sum(1 for day in historical_days if abs(day - current_date.day) <= 3)
        print(f"Temporal matches (within ±3 days): {similar_days} out of {len(historical_tx)}")

        # Show amount pattern analysis
        current_amount = current_tx.Amount
        similar_amounts = sum(1 for tx in historical_tx if 0.8 <= (current_amount / tx.Amount) <= 1.2 )

        print(f"Amount matches (within ±20%): {similar_amounts} out of {len(historical_tx)}\n\n")
        

