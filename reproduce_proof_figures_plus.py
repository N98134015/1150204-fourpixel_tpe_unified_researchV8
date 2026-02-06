"""Compatibility wrapper.

Some workflows historically ran:
  python reproduce_proof_figures_plus.py ...

The implementation lives in `experiments/reproduce_proof_figures_plus.py`.
"""

from __future__ import annotations

from experiments.reproduce_proof_figures_plus import main


if __name__ == "__main__":
    main()

