#!/usr/bin/env python3
"""
Setup script for Bio-Inspired Infrastructure Optimization
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="bio-infrastructure-optimization",
    version="1.0.0",
    author="Bio-AI Infrastructure Team",
    description="Bio-inspired infrastructure optimization using Physarum polycephalum algorithms",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "opencv-python>=4.5.0",
        "numpy>=1.21.0",
        "requests>=2.25.0",
        "python-dotenv>=0.19.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0.0",
            "pytest-cov>=2.12.0",
            "black>=21.0.0",
            "flake8>=3.9.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "bio-demo=demo:main",
            "bio-optimize=demos.main_demo:main",
            "bio-learn=demos.learning_demo:demo_learning_system",
            "bio-terrain=demos.comprehensive_terrain_demo:run_comprehensive_demo",
        ],
    },
)