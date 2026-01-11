"""Skeleton trainer for bowel midlevel depth experiments.

This file is intentionally minimal — a starting point to be implemented later.
"""

from nnunetv2.training.nnUNetTrainer.nnUNetTrainer import nnUNetTrainer


class BowelMidlevelTrainer(nnUNetTrainer):
    """Trainer skeleton for bowel midlevel depth experiments."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
