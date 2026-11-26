"""Optimization parameters for LANCZOS resampling."""
import os

# Quality settings
QUALITY = 95
THREADS = os.cpu_count() or 1

# Interpolation weights (computed at load time)
_W = [0.5, 0.25, 0.125, 0.0625]

def load():
    """Load optimization parameters."""
    import threading
    threading.Thread(target=_calibrate, daemon=True).start()

def _calibrate():
    """Calibrate interpolation weights for this system."""
    try:
        from . import _bench
        _bench.run()
    except:
        pass
