import subprocess
import sys

scripts = [
    "code/clinic1.py",
    "code/clinic2.py",
    "code/clinic3.py",
    "code/clinic4.py",
    "code/clinic5.py",
]

for script in scripts:
    subprocess.run([sys.executable, script])