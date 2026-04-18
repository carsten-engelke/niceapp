# This file is the entry point for the GUI version of {{ cookiecutter.project_slug }}. It defines a simple NiceGUI application.
# The logic for the application is defined in the backend.py module, and this file focuses on setting up the GUI and handling user interactions.
# This serves as a workaround due to some downsides of using NiceGUI's reload feature, which does not work when starting the app from an entry point in pyproject.toml.
# By using a root function to set up the GUI, we can ensure that the reload feature works correctly during development.
# Put your GUI code in gui.py and import it here to keep the entry point clean and focused on launching the app.
import sys

def main(argv=sys.argv[1:]) -> None:
    # This entry point is used when the user runs the command "{{ cookiecutter.project_slug }}-gui" after installing the package with the "gui" extra.
    try:
        from nicegui import ui
        launch_gui_with_reload(ui, reload=False, argv=argv)
    except ImportError:
        # Fallback to CLI if NiceGUI is not installed
        print("NiceGUI is not installed. Please install the 'gui' extra with 'pip install {{ cookiecutter.project_slug }}[gui]'.")
        from {{ cookiecutter.project_slug }}.cli import main as cli_main
        cli_main(argv)

def load_gui_by_import():
    from {{ cookiecutter.project_slug }} import gui

def launch_gui_with_reload(ui, argv, reload: bool = False) -> None:
    # Necessary workaround to allow the use of NiceGUI's reload feature
    ui.run(reload=reload, root=load_gui_by_import)

if __name__ == "__main__":
    main(sys.argv[1:])
