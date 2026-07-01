from setuptools import setup, find_packages

setup(
    name="hlp",
    version="0.1.0",
    description="Translate or explain command-line help text using AI",
    py_modules=["hlp", "client", "config", "prompts", "renderer"],
    python_requires=">=3.8",
    install_requires=[
        "httpx>=0.24.0",
        "rich>=13.0.0",
    ],
    entry_points={
        "console_scripts": [
            "hlp=hlp:main",
        ],
    },
)
