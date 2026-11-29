import subprocess, time, os, shutil, sys
from pathlib import Path

source_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(source_dir / "data"))
from data import messages, icons

install_dir = Path.home() / ".config" / "PackageManagerAutomator"
bin_path = Path("/usr/local/bin/syspacman")
# Paths relative to the project root; the folder structure is preserved on install
scripts = [
    Path("data") / "data.py",
    Path("data") / "pacmanData.py",
    Path("package-manager") / "pacman.py",
]
executable = "syspacman"

def install():
    print(f"{icons[0]} Package Manager Automator Installer {icons[0]}")
    time.sleep(0.3)
    if os.geteuid() == 0:
        print(f"{icons[6]} Do not run this installer with sudo. Run it as a normal user.")
        sys.exit(1)
    # Check if all required files are in the project folder
    missing = [str(f) for f in scripts + [Path(executable)] if not (source_dir / f).exists()]
    if missing:
        print(f"{icons[6]} Missing files in the project folder: {', '.join(missing)}")
        sys.exit(1)
    if install_dir.exists():
        print(f"{icons[6]} The path '{install_dir}' already exists, remove or rename it before installing")
        sys.exit(1)
    if bin_path.exists():
        print(f"{icons[6]} The file 'syspacman' already exists in '{bin_path}', remove or rename it before installing")
        sys.exit(1)
    # Installation
    try:
        for script in scripts:
            destination = install_dir / script
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(source_dir / script), str(destination))
        subprocess.run(["sudo", "cp", "-r", str(source_dir / executable), str(bin_path)], check=True)
        subprocess.run(["sudo", "chmod", "+x", str(bin_path)], check=True)
    except (OSError, subprocess.CalledProcessError) as e:
        print(f"{icons[6]} Installation failed: {e}")
        sys.exit(1)
    print(f"{icons[1]} {messages[6]}")
    print(f"{icons[10]} {messages[5]} ~/.config/PackageManagerAutomator")
    print(f"{icons[11]} {messages[7]} 'syspacman'")
if __name__ == "__main__":
    install()
