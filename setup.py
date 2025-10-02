from setuptools import setup, find_packages

setup(
    name="python-backend-api-service-325",
    version="0.1.0",
    description="A high python backend api service project",
    author="Expert Developer",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "fastapi>=0.103.0",
        "uvicorn[standard]>=0.23.2",
        "pydantic>=2.3.0",
    ],
    python_requires=">=3.9",
)
