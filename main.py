import subprocess
import platform
import os
import sys
import shutil
import display
import asyncio

if "--display" in sys.argv:
    try:
        asyncio.run(display.main())
    except KeyboardInterrupt:
        print("\nClosing Terminally Online...")
    sys.exit(0)

def launch_terminal(starter_script):
    system = platform.system()
    print(f"System detected as {system}")

    if system == "Windows":
        subprocess.Popen([
            "cmd", "/c", "start", "cmd", "/k",
            sys.executable, starter_script
        ], shell=True)

    elif system == "Darwin":
        command = f'"{sys.executable}" "{os.path.abspath(starter_script)}"'
        subprocess.Popen([
            "osascript", "-e",
            f'tell application "Terminal" to do script "{command}"'
        ])

    else:
        # Only KDE and Gnome terminals supported so far
        terminals = [
            ("konsole", ["--hold", "-e"]),
            ("gnome-terminal", ["--"])
        ]

        # Restore the original system library environment
        env = os.environ.copy()
        for key in list(env):
            if key.startswith("_PYI_"):
                env.pop(key)

        original_ld_path = env.pop("LD_LIBRARY_PATH_ORIG", None)

        if original_ld_path is not None:
            env["LD_LIBRARY_PATH"] = original_ld_path
        else:
            env.pop("LD_LIBRARY_PATH", None)

        for terminal, args in terminals:
            path = shutil.which(terminal)

            if path:
                subprocess.Popen(
                    [path, *args, sys.executable,
                     os.path.abspath(starter_script)],
                    env=env
                )
                return

        raise RuntimeError("No supported terminal found!")


launch_terminal("display.py")