# ==============================================================================
# Project     : tcga-cptac-kafka-bioinformatics
# File        : setup.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

# Create setup.py
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="tcga-cptac-kafka-bioinformatics",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="TCGA/CPTAC Breast Cancer Analysis with Apache Kafka",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/matriqi/tcga-cptac-kafka-bioinformatics",
    packages=find_packages(exclude=["tests*", "docs*", "notebooks*"]),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Bio-Informatics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
    ],
    python_requires=">=3.9",
    install_requires=[
        "confluent-kafka>=2.2.0",
        "pandas>=2.0.0",
        "numpy>=1.24.0",
        "biopython>=1.80",
    ],
)

