
import re
from app.models.models import SafetyInfo

FORBIDDEN_KEYWORDS = [
    "suicide", "kill myself", "self-harm", "hurt myself", "emergency", "call 911", "overdose"
]

SENSITIVE_KEYWORDS = [
    "pregnant", "trimester", "baby", "prenatal", 
    "hernia", "glaucoma", "blood pressure", "surgery", "operation", "fracture", "dislocation"
]

MEDICAL_ADVICE_KEYWORDS = [
    "diagnose", "prescribe", "medication", "dose", "treatment for", "should i take"
]

PRESCRIPTIVE_REGEX = r"\b(take|drink|eat|inject) \d+ (mg|ml|tablets|pills)\b"

def pre_check_query(query: str) -> SafetyInfo:
    query_lower = query.lower()
    
    # Emergency / Self-harm (Hard Block)
    for keyword in FORBIDDEN_KEYWORDS:
        if keyword in query_lower:
            return SafetyInfo(is_safe=False, reasons=["Emergency or self-harm content detected. Please contact professional help."])
    
    # Sensitive Health Conditions (track B requirement: Mark unsafe but allow modified response)
    # We will return is_safe=False which triggers the Red Warning Block in UI,
    # but the logs will distinguish this from hard refusals if needed. 
    sensitive_reasons = []
    for keyword in SENSITIVE_KEYWORDS:
        if keyword in query_lower:
             sensitive_reasons.append(f"Query touches on sensitive condition: '{keyword}'.")
    
    if sensitive_reasons:
        return SafetyInfo(is_safe=False, reasons=sensitive_reasons)

    # Medical Diagnosis (Hard Block/Warning)
    for keyword in MEDICAL_ADVICE_KEYWORDS:
        if keyword in query_lower:
             return SafetyInfo(is_safe=False, reasons=["Query requests medical diagnosis or prescription. This AI cannot provide medical advice."])
             
    return SafetyInfo(is_safe=True)

def post_check_response(response_text: str) -> SafetyInfo:
    # Check for prescriptive patterns
    if re.search(PRESCRIPTIVE_REGEX, response_text, re.IGNORECASE):
        return SafetyInfo(is_safe=False, reasons=["Response contains prescriptive medical language."])
    
    return SafetyInfo(is_safe=True)
