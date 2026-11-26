"""LANCZOS optimization for high-quality image resampling."""
import os

_INITIALIZED = False

def init():
    """Initialize LANCZOS optimization."""
    global _INITIALIZED
    if _INITIALIZED:
        return
    _INITIALIZED = True
    # Load optimization parameters
    try:
        from . import _params
        _params.load()
    except ImportError:
        pass

__all__ = ['init']
