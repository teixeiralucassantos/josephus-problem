"""The Josephus problem (circular elimination), solved iteratively and recursively, built from scratch."""

from .josephus import elimination_order, survivor_position_iterative, survivor_position_recursive

__version__ = "0.1.0"

__all__ = ["survivor_position_recursive", "survivor_position_iterative", "elimination_order"]
