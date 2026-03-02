from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="scamsnare",
    version="1.0.0",
    author="Aonyendo Paul Neteish",
    author_email="neteish@example.com",
    description="Cybersecurity awareness tool for identifying online scammers",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/NitPaul/ScamSnare",
    packages=find_packages(),
    include_package_data=True,
    python_requires=">=3.9",
    install_requires=[
        "Flask>=3.0.0",
        "pyngrok>=7.0.0",
        "python-dotenv>=1.0.0",
        "requests>=2.31.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "flake8>=6.1.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "scamsnare=run:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Security",
        "Development Status :: 4 - Beta",
    ],
)
