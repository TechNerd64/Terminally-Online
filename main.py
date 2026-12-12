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


def launch_terminal():
    system = platform.system()
    print(f"System detected as {system}")

    if getattr(sys, "frozen", False):
        command = [sys.executable, "--display"]
    else:
        command = [sys.executable, os.path.abspath(__file__), "--display"]

    if system == "Windows":
        subprocess.Popen(
            ["cmd", "/c", "start", "cmd", "/k", *command],
            shell=True
        )

    else:
        env = os.environ.copy()

        for key in list(env):
            if key.startswith("_PYI_"):
                env.pop(key)

        original_ld_path = env.pop("LD_LIBRARY_PATH_ORIG", None)

        if original_ld_path is not None:
            env["LD_LIBRARY_PATH"] = original_ld_path
        else:
            env.pop("LD_LIBRARY_PATH", None)

        terminals = [
            ("konsole", ["--hold", "-e"]),
            ("gnome-terminal", ["--"])
        ]

        for terminal, args in terminals:
            path = shutil.which(terminal)

            if path:
                subprocess.Popen(
                    [path, *args, *command],
                    env=env
                )
                return

        raise RuntimeError("No supported terminal found!")


launch_terminal()