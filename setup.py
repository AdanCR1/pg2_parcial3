from setuptools import setup, find_packages

setup(
    name="adan_cortez_pg2_tecba",
    version="0.0.1",
    author="Adan Cortez",
    description="Librería de validadores y manejo de Persona con patrón Builder",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[],
    python_requires=">=3.7",
)
