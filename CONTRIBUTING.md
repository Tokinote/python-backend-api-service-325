# Contributing Guidelines

Thank you for considering contributing to the Python Backend API Service-325 project! 

## Development Setup

1. Fork the repository and clone it to your local machine.
2. Set up your Python virtual environment and install the dependencies as outlined in the `README.md`.
3. Install the pre-commit hooks to ensure code style consistency:
   ```bash
   pip install pre-commit
   pre-commit install
   ```
4. Create a new branch for your feature or bugfix:
   ```bash
   git checkout -b feature/my-awesome-feature
   ```

## Coding Standards

- We follow **PEP 8** guidelines for Python code.
- Ensure all functions and classes have descriptive docstrings.
- Type hinting is mandatory for all new endpoints, services, and CRUD operations.

## Commit Message Convention

We strictly follow the [Conventional Commits](https://www.conventionalcommits.org/) specification. Please ensure your commit messages use one of the following prefixes:

- `feat:` for adding new functionality
- `fix:` for bug fixes or corrections
- `docs:` for documentation updates
- `refactor:` for improving existing code without changing its external behavior
- `style:` or `polish:` for formatting changes, missing semicolons, etc.
- `test:` for adding or updating tests
- `chore:` for updating build tasks, package manager configs, etc.

Example: `feat: add user profile picture upload endpoint`

## Pull Request Process

1. Ensure your code passes all pre-commit hooks and tests.
2. Keep your Pull Requests small and focused on a single objective.
3. Write a clear, descriptive PR title and summary.
4. Link any related issues in the PR description (e.g., `Closes #123`).
5. Request a review from at least one core maintainer.
