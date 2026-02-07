# CLAUDE.md

## Project Overview

This is a **training repository** (`valeriobarletta/training`) that serves as a container for multiple training projects. It is intended to house various exercises, experiments, and learning materials.

## Repository Structure

```
training/
├── CLAUDE.md        # This file — guidance for AI assistants
└── README.md        # Project description
```

The repository is currently in its initial state. As training projects are added, each should reside in its own subdirectory with its own README and configuration.

## Development Workflow

### Branching

- The default branch is `main`.
- Feature branches should follow the naming convention used by the repository owner.
- Always branch from `main` for new work.

### Commits

- Write clear, descriptive commit messages.
- Use imperative mood in commit subjects (e.g., "Add feature" not "Added feature").
- Keep commits focused — one logical change per commit.

## Conventions

### Adding New Training Projects

When adding a new training project to this repository:

1. Create a dedicated subdirectory (e.g., `project-name/`).
2. Include a `README.md` in each project directory explaining its purpose and setup.
3. Keep project dependencies isolated — each project should manage its own dependencies.
4. Include any necessary configuration files (build, lint, test) within the project directory.

### General Guidelines

- Keep the root directory clean — project-specific files belong in subdirectories.
- Document setup steps and prerequisites for each training project.
- Prefer standard tooling for the language/framework being used.

## Key Files

| File | Purpose |
|------|---------|
| `README.md` | Repository description and overview |
| `CLAUDE.md` | AI assistant guidance and codebase documentation |

## Notes for AI Assistants

- This is a multi-project training repository, not a single application.
- Before making changes, check which subdirectory/project the user is referring to.
- When creating new projects, follow the conventions above for directory structure.
- There is currently no CI/CD, linting, or testing configured at the repository root level. Individual projects may define their own.
