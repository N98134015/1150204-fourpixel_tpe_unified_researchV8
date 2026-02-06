"""Compatibility wrapper.

Some workflows historically ran:
  python reproduce_proof_figures.py ...

The implementation lives in `experiments/reproduce_proof_figures.py`.
"""

from __future__ import annotations

from experiments.reproduce_proof_figures import main


if __name__ == "__main__":
    main()

