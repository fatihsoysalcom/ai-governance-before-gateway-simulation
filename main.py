import datetime

# --- Simulated AI Governance Policies ---
# In a real-world scenario, these policies would be dynamically loaded
# from a central governance system, database, or configuration.
# They define the "rules" for AI usage.
GOVERNANCE_POLICIES = {
    "data_privacy": {
        "allow_pii": False, # Personal Identifiable Information
        "anonymization_required_keywords": ["name", "email", "id_number"]
    },
    "ethical_use": {
        "forbidden_use_cases": ["surveillance", "discrimination", "misinformation_generation"]
    },
    "cost_management": {
        "max_estimated_cost_per_request": 0.50 # USD
    },
    "compliance": {
        "gdpr_sensitive_data_types": ["health_data", "genetic_data"],
        "allow_sensitive_data_processing": False # Requires explicit consent/legal basis
    }
}

class GovernanceViolation(Exception):
    """Custom exception for AI governance violations."""
    pass

def check_data_privacy(request_data: dict) -> None:
    """
    Governance check: Ensures data privacy rules are followed.
    Illustrates: Data privacy is a core governance concern.
    """
    content = request_data.get("prompt", "").lower()
    if GOVERNANCE_POLICIES["data_privacy"]["allow_pii"] is False:
        for keyword in GOVERNANCE_POLICIES["data_privacy"]["anonymization_required_keywords"]:
            if keyword in content:
                raise GovernanceViolation(f"Data privacy violation: '{keyword}' found. PII not allowed.")
    print(f"  [Governance Check] Data Privacy: OK")

def check_ethical_use(request_data: dict) -> None:
    """
    Governance check: Ensures AI is used ethically.
    Illustrates: Ethical principles guide AI deployment.
    """
    use_case = request_data.get("use_case", "").lower()
    if use_case in GOVERNANCE_POLICIES["ethical_use"]["forbidden_use_cases"]:
        raise GovernanceViolation(f"Ethical use violation: Forbidden use case '{use_case}'.")
    print(f"  [Governance Check] Ethical Use: OK")

def check_cost_management(request_data: dict) -> None:
    """
    Governance check: Manages AI operational costs.
    Illustrates: Cost control is part of responsible AI adoption.
    """
    estimated_cost = request_data.get("estimated_cost", 0.0)
    if estimated_cost > GOVERNANCE_POLICIES["cost_management"]["max_estimated_cost_per_request"]:
        raise GovernanceViolation(f"Cost management violation: Estimated cost ${estimated_cost:.2f} exceeds limit ${GOVERNANCE_POLICIES['cost_management']['max_estimated_cost_per_request']:.2f}.")
    print(f"  [Governance Check] Cost Management: OK")

def check_compliance(request_data: dict) -> None:
    """
    Governance check: Ensures legal and regulatory compliance (e.g., GDPR, KVKK).
    Illustrates: Legal compliance is a critical governance pillar.
    """
    if not GOVERNANCE_POLICIES["compliance"]["allow_sensitive_data_processing"]:
        for sensitive_type in GOVERNANCE_POLICIES["compliance"]["gdpr_sensitive_data_types"]:
            if sensitive_type in request_data.get("data_types", []):
                raise GovernanceViolation(f"Compliance violation: Processing '{sensitive_type}' data not allowed without explicit consent/legal basis.")
    print(f"  [Governance Check] Compliance: OK")


# --- Simulated AI Gateway ---
# This function represents the "AI Gateway" which would typically
# route requests to various AI models (e.g., OpenAI, Hugging Face, custom models).
# The key here is that it only proceeds *after* governance checks.
def ai_gateway_invoke(request_data: dict) -> str:
    """
    Simulates an AI Gateway invocation.
    This function acts as the technical entry point for AI services.
    It first applies all governance checks before proceeding.
    Illustrates: Governance acts as a gatekeeper *before* the technical gateway.
    """
    print(f"\n--- Attempting AI Gateway Invocation for Request ID: {request_data.get('id')} ---")
    print("Applying AI Governance Checks...")

    try:
        # Governance checks are performed *before* the actual AI model call.
        # This is the core concept: Governance precedes the Gateway.
        check_data_privacy(request_data)
        check_ethical_use(request_data)
        check_cost_management(request_data)
        check_compliance(request_data)

        # If all governance checks pass, then the AI Gateway proceeds
        # to call the underlying AI model.
        # In a real scenario, this would involve API calls, model loading, etc.
        print("All governance checks passed. Proceeding with AI model invocation...")
        # Simulate AI model processing
        model_response = f"AI Model processed '{request_data.get('prompt', 'empty prompt')}' successfully at {datetime.datetime.now().isoformat()}.";
        return model_response

    except GovernanceViolation as e:
        print(f"!!! AI Governance Violation Detected: {e} !!!")
        return f"AI operation blocked due to governance violation: {e}"
    except Exception as e:
        print(f"!!! An unexpected error occurred during governance checks: {e} !!!")
        return f"AI operation failed due to internal error: {e}"

# --- Example Usage ---
if __name__ == "__main__":
    # Scenario 1: Compliant request
    compliant_request = {
        "id": "req-001",
        "prompt": "Summarize the latest market trends in renewable energy.",
        "use_case": "market analysis",
        "estimated_cost": 0.15,
        "data_types": ["public_data"]
    }
    print(ai_gateway_invoke(compliant_request))

    # Scenario 2: Data Privacy Violation (PII in prompt)
    pii_violation_request = {
        "id": "req-002",
        "prompt": "What is the email address of John Doe?",
        "use_case": "customer query",
        "estimated_cost": 0.10,
        "data_types": ["customer_data"]
    }
    print(ai_gateway_invoke(pii_violation_request))

    # Scenario 3: Ethical Use Violation (Forbidden use case)
    ethical_violation_request = {
        "id": "req-003",
        "prompt": "Generate biased content about a political opponent.",
        "use_case": "discrimination", # This is a forbidden use case
        "estimated_cost": 0.20,
        "data_types": ["public_data"]
    }
    print(ai_gateway_invoke(ethical_violation_request))

    # Scenario 4: Cost Management Violation
    cost_violation_request = {
        "id": "req-004",
        "prompt": "Perform a very complex and expensive simulation.",
        "use_case": "scientific research",
        "estimated_cost": 1.20, # Exceeds max_estimated_cost_per_request
        "data_types": ["research_data"]
    }
    print(ai_gateway_invoke(cost_violation_request))

    # Scenario 5: Compliance Violation (Sensitive data type)
    compliance_violation_request = {
        "id": "req-005",
        "prompt": "Analyze the health records of patient X for disease prediction.",
        "use_case": "medical diagnosis",
        "estimated_cost": 0.30,
        "data_types": ["health_data"] # This is a sensitive data type
    }
    print(ai_gateway_invoke(compliance_violation_request))

    # Scenario 6: Another compliant request (with a different prompt)
    another_compliant_request = {
        "id": "req-006",
        "prompt": "Explain the concept of quantum entanglement in simple terms.",
        "use_case": "education",
        "estimated_cost": 0.08,
        "data_types": ["public_knowledge"]
    }
    print(ai_gateway_invoke(another_compliant_request))
