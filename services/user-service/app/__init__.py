import sys
from pathlib import Path

# Ensure top-level modules (e.g. `shared`) are importable when running from this service folder.
REPO_ROOT = Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
	sys.path.insert(0, str(REPO_ROOT))
