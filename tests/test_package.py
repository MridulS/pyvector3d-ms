from __future__ import annotations

import importlib.metadata

import pyvector3d_ms as m


def test_version():
    assert importlib.metadata.version("pyvector3d_ms") == m.__version__
