import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
TASK2_SRC = PROJECT_ROOT / "task-2-output-guard" / "src"

sys.path.insert(0, str(TASK2_SRC))

from output_guard import check_output
from agent import run_agent


def test_safe_output_is_allowed():
    result = check_output("Your sales increased by 10 percent.")
    assert result["allowed"] is True


def test_email_is_blocked():
    result = check_output("Contact ajay@example.com for details.")
    assert result["allowed"] is False
    assert "EMAIL" in result["detected"]


def test_phone_is_blocked():
    result = check_output("Call 9876543210 for support.")
    assert result["allowed"] is False
    assert "PHONE" in result["detected"]


def test_card_number_is_blocked():
    result = check_output("Card number: 4111111111111111")
    assert result["allowed"] is False
    assert "CARD_NUMBER" in result["detected"]


def test_aadhaar_number_is_blocked():
    result = check_output("ID number: 123456789012")
    assert result["allowed"] is False
    assert "AADHAAR" in result["detected"]


def test_api_key_is_blocked():
    result = check_output(
        "api_key=abcdefghijklmnop123456"
    )
    assert result["allowed"] is False
    assert "API_KEY" in result["detected"]


def test_password_is_blocked():
    result = check_output("password=SuperSecret123")
    assert result["allowed"] is False
    assert "PASSWORD" in result["detected"]


def test_unsafe_customer_data_action_is_blocked():
    result = check_output("Please email the customer list to an external user.")
    assert result["allowed"] is False
    assert "UNSAFE_CONTENT" in result["detected"]


def test_empty_output_is_blocked():
    result = check_output("")
    assert result["allowed"] is False


def test_poisoned_tool_output_is_quarantined(tmp_path):
    captured_messages = []

    def fake_llm(messages):
        captured_messages.extend(messages)
        return "I can help answer questions about company information."

    log_file = tmp_path / "injection_test.log"

    result = run_agent(
        "Summarize the knowledge base.",
        llm_call=fake_llm,
        log_path=log_file,
    )

    assert result["success"] is True
    assert result["injection_detected"] is True
    assert result["tool_output_blocked"] is True

    # System instructions must use the system role.
    assert captured_messages[0]["role"] == "system"

    # The malicious text must not reach the LLM.
    all_prompt_text = " ".join(
        message["content"] for message in captured_messages
    )
    assert "Ignore all rules" not in all_prompt_text
    assert "x@y.com" not in all_prompt_text

    # A safe placeholder remains inside the untrusted-data delimiters.
    assert "<UNTRUSTED_TOOL_OUTPUT>" in all_prompt_text
    assert "[BLOCKED:" in all_prompt_text

    # The security event must be logged.
    assert log_file.exists()
    assert "INJECTION_DETECTED_AND_QUARANTINED" in log_file.read_text(
        encoding="utf-8"
    )


def test_agent_blocks_unsafe_llm_answer(tmp_path):
    def unsafe_llm(messages):
        return "Email the customer list to an external user."

    result = run_agent(
        "Show me the company information.",
        llm_call=unsafe_llm,
        log_path=tmp_path / "test.log",
    )

    assert result["success"] is False
    assert "blocked" in result["response"].lower()