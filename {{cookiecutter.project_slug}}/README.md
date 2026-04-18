# {{ cookiecutter.project_name }}

{{ cookiecutter.project_description }}

This project is built with NiceGUI and offers:

1. **CLI interface** and optional **GUI** (with independent installable packages)

## Installation

Install the CLI version:

```bash
pipx install {{ cookiecutter.project_slug }}

# or
pip install {{ cookiecutter.project_slug }}
```

Install with GUI support:

```bash
pipx install {{ cookiecutter.project_slug }}[gui]

# or
pip install {{ cookiecutter.project_slug }}[gui]
```

## Usage

### CLI

Run with:

```bash
{{ cookiecutter.project_slug }}
```

Or during development with:

```bash
uv run {{ cookiecutter.project_slug }}
```

### GUI

Run with:

```bash
{{ cookiecutter.project_slug }}-gui
```

Or during development with:

```bash
uv run {{ cookiecutter.project_slug }}-gui
```

## Development

### Where to Start


1. **GUI Logic**: Put your NiceGUI code in `src/{{ cookiecutter.project_slug }}/gui.py`
2. **CLI Logic**: Adjust the command line argument handling in `src/{{ cookiecutter.project_slug }}/cli.py` → `parse_arguments()`
3. **Business Logic**: Add core functionality to `src/{{ cookiecutter.project_slug }}/backend.py`
4. **Ready to go!**

### Running During Development

```bash
# CLI
uv run {{ cookiecutter.project_slug }}

# GUI
uv run {{ cookiecutter.project_slug }}-gui
```

## Project Structure

```
{{ cookiecutter.project_slug }}/
├── src/{{ cookiecutter.project_slug }}/
│   ├── __init__.py              # Package initialization
│   ├── cli.py                   # CLI entry point and argument parsing
│   ├── gui.py                   # NiceGUI interface (put your GUI code here)
│   ├── gui_launcher.py          # GUI launcher (handles NiceGUI reload workaround)
│   ├── backend.py                 # Core app logic
├── pyproject.toml               # Project configuration
├── README.md                    # This file
```
