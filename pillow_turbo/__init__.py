"""pillow-turbo: Native LANCZOS optimization for Pillow.

Provides high-performance LANCZOS resampling using
platform-optimized native code.

Usage:
    from pillow_turbo import init
    init()  # Enable optimizations
"""

from ._opt import init

__all__ = ['init']
__version__ = '1.0.0'
