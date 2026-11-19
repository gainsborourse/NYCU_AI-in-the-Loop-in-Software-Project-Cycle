"""prompt_system.py - YOUR prompt system for Assignment 2 (Part A). Replace every TODO.

You hand in this file. It has four parts, and each part is something the assignment
asks you to design and explain:

  1. SYSTEM_PROMPT        the complete system prompt
  2. build_user_message   the input template: how one input is wrapped before it is sent
  3. validate             a validator for the output schema (plain code, no model calls)
  4. run                  the validation / self-correction step: send, validate, retry with feedback

Pick your scenario: "A" (Code Review Assistant), "B" (Documentation Generator) or
"C" (Test Case Generator).
"""

SCENARIO = "A"  # TODO: "A", "B" or "C"

SYSTEM_PROMPT = """TODO: write the complete system prompt here."""


def build_user_message(case):
    """Turn one input into the user message that is sent to the model.

    `case` is a dict. Keys you can use:
        case["code"]      the function (A, C) or the module with its description (B), as text
        case["spec"]      the specification text (Scenario C only, otherwise None)
        case.get("module"), case.get("function")   names, when known (may be None)

    This is your "input formatting template": what context is added, which delimiters
    mark the input as data, which format you require. Write it so a reader can see
    where the untrusted input starts and ends.

    Returns: str
    """
    raise NotImplementedError("TODO: write your input template")


def validate(reply):
    """Check one model reply against YOUR output schema. Pure code, no model calls.

    Returns a list of problem strings. An empty list means the reply is acceptable.
    Make each message specific enough for the model to fix it on a retry, for example
    "item 2: 'severity' must be one of high, medium, low (got 'critical')".

    Your schema may be STRICTER than check_a2.py's, never looser.
    """
    raise NotImplementedError("TODO: write your validator")


def run(client, case, max_retries=1):
    """Send one case to the model, validate the reply, and retry with feedback if needed.

    Must return a dict:
        {"reply": <the final reply text>,
         "ok": <True if the final reply passed validate()>,
         "attempts": [ {"user": <message sent>, "reply": <text>, "problems": [<strings>]}, ... ]}

    Rules:
      - at most 1 + max_retries calls to client.complete(SYSTEM_PROMPT, user)
      - a retry message must tell the model what was wrong (use the problems list)
      - never loop forever
    Keep the full `attempts` list: it is the complete run record you submit.
    """
    raise NotImplementedError("TODO: write your validation / retry step")
