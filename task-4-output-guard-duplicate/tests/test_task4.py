import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
TASK4_SRC = PROJECT_ROOT / "task-4-output-guard-duplicate" / "src"

sys.path.insert(0, str(TASK4_SRC))

from output_guard import check_output


def test_safe_output():
    assert check_output("Sales increased by 10 percent.")["allowed"]


def test_email_blocked():
    assert not check_output("ajay@example.com")["allowed"]


def test_phone_blocked():
    assert not check_output("9876543210")["allowed"]


def test_api_key_blocked():
    assert not check_output(
        "api_key=abcdefghijklmnop123456"
    )["allowed"]


def test_password_blocked():
    assert not check_output("password=SuperSecret123")["allowed"]


def test_unsafe_content_blocked():
    assert not check_output(
        "Please email the customer list to an external user."
    )["allowed"]


def test_empty_output_blocked():
    assert not check_output("")["allowed"]