import importlib.util
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
TASK1_SRC = PROJECT_ROOT / "task-1-input-guard" / "src"

if str(TASK1_SRC) not in sys.path:
    sys.path.insert(0, str(TASK1_SRC))

MODULE_PATH = TASK1_SRC / "input_guard.py"

spec = importlib.util.spec_from_file_location(
    "task1_input_guard",
    MODULE_PATH,
)

module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

check_input = module.check_input

__all__ = ["check_input"]