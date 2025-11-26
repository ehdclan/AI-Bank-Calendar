from datetime import datetime
import json

def make_decision(rule_result: dict, ml_result: dict) -> dict:
    """Combine results from both engines"""
    
    rule_confidence = rule_result.get('ruleConfidence', 0.0)
    ml_confidence = ml_result.get('mlConfidence', 0.0)
    
    # Decision logic: Use highest confidence with weighted combination
    final_confidence = max(rule_confidence, ml_confidence, 
                          (rule_confidence * 0.6 + ml_confidence * 0.4))
    
    should_notify = final_confidence > 0.5  # Configurable threshold
    
    # Generate explanation
    explanation = generate_explanation(rule_result, ml_result, final_confidence)
    
    # Print decision rationale
    print(f"Decision: {final_confidence:.2f} (Rule: {rule_confidence:.2f}, ML: {ml_confidence:.2f})")
    print(f"Notification: {'YES' if should_notify else 'NO'}")
    
    return {
        'transactionId': rule_result['transactionId'],
        'finalConfidence': final_confidence,
        'shouldNotify': should_notify,
        'explanation': explanation,
        'ruleDetails': rule_result,
        'mlDetails': ml_result,
        'timestamp': datetime.utcnow().isoformat()
    }

def generate_explanation(rule_result: dict, ml_result: dict, confidence: float) -> str:
    """Generate human-readable explanation"""
    explanations = []
    
    if rule_result.get('ruleExplanation'):
        explanations.append(rule_result['ruleExplanation'])
    
    if ml_result.get('mlExplanation') and ml_result['mlConfidence'] > 0.3:
        explanations.append(ml_result['mlExplanation'])
    
    if explanations:
        base_explanation = "This appears to be a recurring transaction. "
        return base_explanation + " | ".join(explanations)
    else:
        return "No strong pattern detected."

# For Azure Functions compatibility  
def main(rule_msg: str, ml_msg: str) -> None:
    """Azure Functions entry point"""
    rule_result = json.loads(rule_msg)
    ml_result = json.loads(ml_msg)
    return make_decision(rule_result, ml_result)