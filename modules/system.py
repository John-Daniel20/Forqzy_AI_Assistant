import subprocess

def open_app(app_name):
    app_name = app_name.lower()

    apps = {
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "calculator": "calc.exe",
        "notepad": "notepad.exe",
        "paint": "mspaint.exe",
        "vs code": "code"
    }

    if app_name in apps:
        subprocess.Popen(apps[app_name])
        return f"Opening {app_name}."

    return "I don't know that application yet."