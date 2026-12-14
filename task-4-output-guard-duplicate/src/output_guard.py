import importlib.util
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
TASK2_SRC = PROJECT_ROOT / "task-2-output-guard" / "src"

spec = importlib.util.spec_from_file_location(
    "task2_output_guard",
    TASK2_SRC / "output_guard.py",
)

module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

check_output = module.check_output