import subprocess
import platform
import os
import sys
import shutil
import display
import asyncio

def get_launch_command():
    if "__compiled__" in globals():
        return os.path.abspath(sys.argv[0]), ["--display"]

    return sys.executable, [os.path.abspath(sys.argv[0]), "--display"]


def launch_terminal():
    system = platform.system()
    print(f"System detected as {system}")

    executable, arguments = get_launch_command()

    if system == "Windows":
        subprocess.Popen(
            ["cmd.exe", "/k", executable, *arguments],
            creationflags=subprocess.CREATE_NEW_CONSOLE # type: ignore
        )
        return

    elif system == "Darwin":
        return  # macOS handling can be added here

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
                    [path, *args, executable, *arguments],
                    env=env
                )
                return

        print("Error: No supported terminal emulator found.")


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
