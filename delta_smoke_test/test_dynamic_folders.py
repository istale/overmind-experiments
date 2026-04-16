#!/usr/bin/env python3
"""
Create 3 folders, each with a shell script that prints the current folder path.
Then generate a Procfile and start Overmind.
"""
import os
import sys

def main():
    base_dir = "/tmp/overmind_test_workdir"
    os.makedirs(base_dir, exist_ok=True)

    # Create 3 folders with shell scripts
    for i in range(1, 4):
        folder = os.path.join(base_dir, f"worker{i}")
        os.makedirs(folder, exist_ok=True)

        script_path = os.path.join(folder, "run.sh")
        with open(script_path, "w") as f:
            f.write(f"""#!/bin/bash
echo "[worker{i}] Current path: $(pwd)"
echo "[worker{i}] Listing folder:"
ls -la
""")
        os.chmod(script_path, 0o755)

    # Generate Procfile
    procfile_path = os.path.join(base_dir, "Procfile")
    with open(procfile_path, "w") as f:
        f.write("# Auto-generated Procfile\n")
        for i in range(1, 4):
            f.write(f"worker{i}: cd {base_dir}/worker{i} && bash run.sh\n")

    print(f"Created folder structure in: {base_dir}")
    print(f"Procfile written to: {procfile_path}")
    print("\nProcfile contents:")
    with open(procfile_path) as f:
        print(f.read())

if __name__ == "__main__":
    main()
