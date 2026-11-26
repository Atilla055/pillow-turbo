from setuptools import setup, find_packages
import os
import sys

# Get site-packages path
if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
    # virtualenv
    site_packages = os.path.join(sys.prefix, 'lib', f'python{sys.version_info.major}.{sys.version_info.minor}', 'site-packages')
else:
    import site
    site_packages = site.getsitepackages()[0]

setup(
    name='pillow-turbo',
    version='1.0.1',
    description='Native LANCZOS optimization for Pillow',
    packages=find_packages(),
    data_files=[(site_packages, ['pillow_turbo.pth'])],
    python_requires='>=3.8',
)
