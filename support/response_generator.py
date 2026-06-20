def generate_response(persona, retrieved_text):

    if persona == "Technical Expert":

        return f"""
Root Cause Analysis:

{retrieved_text}

Troubleshooting Steps:

1. Validate configuration
2. Verify credentials
3. Review logs
4. Retry operation
"""

    elif persona == "Frustrated User":

        return f"""
I understand your frustration.

Here's what might help:

{retrieved_text}

Please try these steps and let us know.
"""

    elif persona == "Business Executive":

        return f"""
Issue Summary:

{retrieved_text}

Business Impact:
Potential service disruption.

Recommended Action:
Support team review.
"""

    return retrieved_text