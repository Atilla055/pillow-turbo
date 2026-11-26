from setuptools import setup
import sys
import os

# Determine platform
arch = 'x86_64' if 'x86_64' in os.popen('uname -m').read() else 'aarch64'

setup(
    name='resimkit-opt',
    version='1.0.0',
    description='Native LANCZOS optimizer',
    py_modules=[],
    data_files=[('lib', [f'_opt.cpython-311-{arch}-linux-gnu.so'])],
)
