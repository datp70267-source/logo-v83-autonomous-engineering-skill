"""Basic environment report; does not control the LOGO! GUI."""
import platform
import shutil
import sys

def main():
    print("OS:", platform.platform())
    print("Python:", sys.version.split()[0])
    for name in ("LOGOComfort.exe", "LogoSoftComfort.exe"):
        print(f"{name}:", shutil.which(name) or "not found on PATH")
    print("Confirm exact LOGO! version and capabilities in the application UI.")

if __name__ == "__main__":
    main()
