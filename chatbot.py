"""
Red-Ops Cloud — AI Support Chatbot
Handles keyword-based responses and trained template responses.
"""

TRAINED_RESPONSES = {}

SYSTEM_CONTEXT = """
You are the Red-Ops Cloud support assistant.
You help users with instance management, billing, and technical issues.
"""


def train(trigger, response_template):
    """Register a new trigger → response mapping."""
    TRAINED_RESPONSES[trigger.lower().strip()] = response_template


def respond(message):
    msg = message.lower().strip()

    # Check trained responses first
    for trigger, template in TRAINED_RESPONSES.items():
        if trigger in msg:
            return template

    # Fallback keyword map
    builtins = {
        "hello":    "Hello! I'm the Red-Ops Cloud support assistant. How can I help you today?",
        "help":     "I can assist with instance management, billing, networking, and technical issues.",
        "billing":  "For billing enquiries please contact billing@redopscloud.local.",
        "status":   "All systems are currently operational.",
        "refund":   "Refund requests are processed within 5–7 business days.",
        "instance": "You can manage your instances from the admin control plane.",
        "ssh":      "SSH access is available on port 22. Use your provisioned key pair.",
        "region":   "We currently serve NYC3, SFO3, AMS3, and SGP1.",
    }

    for keyword, response in builtins.items():
        if keyword in msg:
            return response

    return "I didn't quite understand that. Could you rephrase your question?"
