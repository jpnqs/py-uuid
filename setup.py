from setuptools import setup

setup(
    name="uuidgen",
    py_modules=["uuid_prog"],
    entry_points={
        "console_scripts": [
            "uuid=uuid_prog:main",
        ],
    },
)