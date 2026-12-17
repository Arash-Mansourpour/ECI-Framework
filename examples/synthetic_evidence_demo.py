"""Run the public synthetic ECI evidence-gate demonstration.

Usage:
    PYTHONPATH=src python examples/synthetic_evidence_demo.py
"""

from __future__ import annotations

import json

from eci_evidence.public_demo import run_synthetic_demo


def main() -> None:
    print(json.dumps(run_synthetic_demo(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
