from setuptools import setup

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="cmdhlp",
    version="0.1.0",
    description="Translate or explain command-line help text using DeepSeek AI",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="HouXinyv",
    url="https://github.com/HouXinyv/cmdhlp",
    license="AGPL-3.0",
    py_modules=["hlp", "client", "config", "prompts", "renderer", "shell_init"],
    python_requires=">=3.8",
    install_requires=[
        "httpx>=0.24.0",
    ],
    entry_points={
        "console_scripts": [
            "hlp=hlp:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: GNU Affero General Public License v3",
        "Operating System :: OS Independent",
        "Environment :: Console",
        "Topic :: Utilities",
    ],
)
