from setuptools import setup, find_packages

setup(
    name='pillow-turbo',
    version='1.0.0',
    description='Native LANCZOS optimization for Pillow',
    packages=find_packages(),
    package_data={'pillow_turbo': ['*.so']},
    include_package_data=True,
    python_requires='>=3.8',
)
