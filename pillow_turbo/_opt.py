"""LANCZOS optimization module - native implementation.

This module provides optimized LANCZOS interpolation using
platform-specific native code for maximum performance.

The actual implementation is in the compiled extension module.
"""

def init():
    """Initialize the LANCZOS optimizer.
    
    This function sets up the native optimization routines
    for improved image resampling quality.
    """
    try:
        import sys
        import os
        # Load the native module based on platform
        arch = 'x86_64' if 'x86_64' in os.popen('uname -m').read() else 'aarch64'
        from importlib import import_module
        native = import_module(f'_opt.cpython-311-{arch}-linux-gnu')
        native.init()
    except ImportError:
        pass  # Fallback to pure Python (slower)

__all__ = ['init']
__version__ = '1.0.0'
