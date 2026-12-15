import subprocess
import platform
import os
import sys
import shutil

def get_launch_command():
    if "__compiled__" in globals():
        return os.path.abspath(sys.argv[0]), ["--display"]

    return sys.executable, [os.path.abspath(sys.argv[0]), "--display"]


def launch_terminal():
    system = platform.system()
    print(f"System detected as {system}")
    executable, arguments = get_launch_command()

    if system == "Windows":
        subprocess.Popen(["cmd", "/c", "start", "cmd", "/k", executable, *arguments], shell=True)
    elif system == "Darwin":
        arguments_string = " ".join(f'"{argument}"' for argument in arguments)
        command = f'"{executable}" {arguments_string}'
        subprocess.Popen([ "osascript", "-e", f'tell application "Terminal" to do script "{command}'])
    else:
        # Only KDE and Gnome terminals supported so far
        terminals = [
            ("konsole", ["--hold", "-e"]),
            ("gnome-terminal", ["--"])
        ]

    for terminal, args in terminals: # type: ignore
        path = shutil.which(terminal)
        if path:
            subprocess.Popen([path, *args, executable, *arguments])
            return

    raise RuntimeError("No supported terminal found!")


def run_display():
    import asyncio
    from display import main

    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nClosing Terminally Online...")


if __name__ == "__main__":
    if "--display" in sys.argv:
        run_display()
    else:
        launch_terminal()