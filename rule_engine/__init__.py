import json
from datetime import datetime
from typing import Dict, Any

def apply_rules(detection_request: Dict[str, Any]) -> Dict[str, Any]:
    """Apply rule-based pattern detection"""
    current_tx = detection_request['Transaction']
    historical_tx = detection_request['HistoricalTransactions']
    
    current_date = datetime.fromisoformat(current_tx['TransactionDate'].replace('Z', '+00:00'))
    rules_triggered = []
    confidence = 0.0
    
    print(f"Analyzing {len(historical_tx)} historical transactions...")
    
    # Rule 1: Same day of month pattern
    same_day_count = 0
    for tx in historical_tx:
        tx_date = datetime.fromisoformat(tx['TransactionDate'].replace('Z', '+00:00'))
        if abs(tx_date.day - current_date.day) <= 3:  # ±3 days
            same_day_count += 1
    
    if same_day_count >= 2:
        rule_confidence = min(0.8, same_day_count * 0.3)
        rules_triggered.append({
            'rule': 'TemporalPattern',
            'confidence': rule_confidence,
            'explanation': f'User has made {same_day_count} transactions around this day of month'
        })
        confidence = max(confidence, rule_confidence)
        print(f"Temporal pattern detected: {same_day_count} matches")
    
    # Rule 2: Similar amount pattern
    current_amount = current_tx['Amount']
    similar_amount_count = 0
    for tx in historical_tx:
        tx_amount = tx['Amount']
        if tx_amount == 0:
            continue
        amount_ratio = current_amount / tx_amount
        if 0.8 <= amount_ratio <= 1.2:  # ±20%
            similar_amount_count += 1
    
    if similar_amount_count >= 2:
        rule_confidence = min(0.7, similar_amount_count * 0.25)
        rules_triggered.append({
            'rule': 'AmountPattern',
            'confidence': rule_confidence,
            'explanation': f'User has made {similar_amount_count} transactions with similar amounts'
        })
        confidence = max(confidence, rule_confidence)
        print(f"Amount pattern detected: {similar_amount_count} matches")
    
    if not rules_triggered:
        print("No strong rule-based patterns detected")
    
    return {
        'transactionId': current_tx['TransactionId'],
        'rulesTriggered': rules_triggered,
        'ruleConfidence': confidence,
        'ruleExplanation': ' | '.join([r['explanation'] for r in rules_triggered]) if rules_triggered else None
    }

# For Azure Functions compatibility, keep the main function
def main(msg: str) -> None:
    """Azure Functions entry point - will be called in cloud environment"""
    detection_request = json.loads(msg)
    result = apply_rules(detection_request)
    return result