import sys, os , site

def main() -> None:
    base = sys.base_prefix
    venv = sys.prefix

    if base == venv:
        print("MATRIX STATUS: You're still plugged in\n")
        print("Current Python:", sys.executable)
        print("Virtual Environnement: None detected\n")

        print("\nWARNING: You're in the global environment!",
              "The machines can see everything you install.", sep= "\n")
        
        print("\nTo enter the construct, run:",
              "python -m venv matrix_env",
              "source matrix_env/bin/activate # On Unix",
              r"matrix_env\Scripts\activate # On Windows", sep= "\n")
        
        print("\nThen run this program again.")
    else:
        print("MATRIX STATUS: Welcome to the construct\n")
        print("Current Python:", sys.executable)
        print(f"Virtual Environement: {os.path.basename(venv)}")
        print(f"Environement Path:{venv}")

        print("\nSUCCESS: You're in an isolated environment!",
              "Safe to install packages without affecting",
              "the global system.", sep= "\n")
        
        site_package = site.getsitepackages()
        print("\nPackage installation path:", site_package[0], sep= "\n")


if __name__ == "__main__":
    main()
