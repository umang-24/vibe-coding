from typing import List, Dict, Any
import re

class GuardrailsEngine:
    def __init__(self):
        self.prohibited_patterns = [
            r"os\.system\(", 
            r"subprocess\.call\(", 
            # Add more patterns
        ]

    def check_safety(self, code: str) -> Dict[str, Any]:
        issues = []
        for pattern in self.prohibited_patterns:
            if re.search(pattern, code):
                issues.append(f"Found prohibited pattern: {pattern}")
        
        is_safe = len(issues) == 0
        return {
            "is_safe": is_safe,
            "issues": issues
        }

guardrails = GuardrailsEngine()

def validate_agent_code(code: str) -> dict:
    return guardrails.check_safety(code)
