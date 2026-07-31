import importlib
import os

plugins = []


def load_plugins():
    plugins.clear()

    for file in os.listdir("plugins"):
        if file.endswith(".py") and file != "__init__.py":
            module = importlib.import_module(
                f"plugins.{file[:-3]}"
            )
            plugins.append(module)


def run_plugins(user):
    for plugin in plugins:
        if hasattr(plugin, "run"):
            response = plugin.run(user)

            if response:
                return response

    return None