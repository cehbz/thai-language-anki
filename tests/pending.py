"""Pending mark for model-level tests (see DESIGN.md).

A test decorated with @pending is skipped until the task that implements it removes
the mark. RUN_PENDING=1 in the environment runs marked tests, to show them failing.
"""
import os
import unittest

pending = unittest.skipUnless(os.environ.get("RUN_PENDING"), "pending: its task has not run")
