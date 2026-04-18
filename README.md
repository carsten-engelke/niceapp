# Cookiecutter NiceGUI App Template

A cookie-cutter template for creating Python applications with both CLI and optional NiceGUI web-based interfaces.

## Features

- **Dual Interface**: Support for both command-line and web-based GUI
- **Optional GUI**: GUI is an optional dependency, so users can install just the CLI if needed
- **Built with NiceGUI**: Modern, responsive web interface built with NiceGUI
-️ **Entry Points**: Proper setup.py configuration with separate entry points for CLI and GUI
- **UV build system**: Uses UV as the build backend for modern Python packaging

## Usage

Install cookiecutter if you haven't already:

```bash
pip install cookiecutter
```
or
```bash
pipx install cookiecutter
```

Generate a new project from this template:

```bash
cookiecutter https://github.com/carsten-engelke/niceapp
```

Or if you have this repository locally:

```bash
cookiecutter /path/to/niceapp
```

Enter your new project's folder, create a .venv and install the necessary dependencies:

```bash
uv sync --extra gui
```

## Template Variables

The template will prompt you for the following:

- **project_name**: Human-readable name for your project (e.g., "My Chat App")
- **project_slug**: Slugified project name for Python package (auto-generated)
- **project_description**: Short description of your project
- **author_name**: Your name
- **author_email**: Your email address
- **python_version**: Minimum Python version (default: 3.13)
- **nicegui_version**: Minimum NiceGUI version (default: 3.10.0)

## Generated Project Structure

After running the cookiecutter command, you'll get:

```
my-nicegui-app/
├── src/my_nicegui_app/
│   ├── __init__.py
│   ├── cli.py              # Command-line interface
│   ├── gui.py              # GUI components (put your UI code here)
│   ├── gui_launcher.py     # GUI entry point
│   ├── backend.py          # Backend code (your actual app)
├── pyproject.toml          # Project configuration
├── README.md               # Project documentation
└── .gitignore
```

## Getting Started with Your New Project

1. **CLI Design**: Edit `src/{project_slug}/cli.py` to handle command-line arguments and add your CLI functionality
2. **GUI Design**: Edit `src/{project_slug}/gui.py` to design your NiceGUI interface
3. **APP Logic**: Add your core functionality to `src/{project_slug}/backend.py`
4. **Installation**: Install dependencies with `uv sync --extra gui`
5. **Run**: Test with `uv run {project_slug}` (CLI) or `uv run {project_slug}-gui` (GUI)

## Installing Your Generated Project

### For End Users

```bash
# Just the CLI
pip install /path/to/your/project

# With GUI
pip install /path/to/your/project[gui]
```

### For Development

```bash
cd /path/to/your/project
uv sync

# Run CLI
uv run {project_slug}

# Run GUI
uv run {project_slug}-gui
```

## Key Features of This Template

- **Separation of Concerns**: GUI and CLI code are properly separated
- **Optional Dependencies**: The NiceGUI dependency is optional, allowing users to install just the CLI
- **Modern Python Packaging**: Uses UV and pyproject.toml for modern Python packaging standards
- **Entry Points**: Proper entry points configured in pyproject.toml for both CLI and GUI
- **Development-friendly**: Includes support for the NiceGUI reload feature during development

## License

This template is provided as-is. Your generated projects can use any license you choose.
