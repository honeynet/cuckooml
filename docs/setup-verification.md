# CuckooML Setup Verification

After installing CuckooML, verify the basic environment before running an analysis:

1. Create and activate a virtual environment.
2. Install the project dependencies.
3. Run the following command and confirm that it prints the available command help:

   ```shell
   python cuckoo.py --help
   ```

If the command fails, check that your virtual environment is active and that Cuckoo Sandbox dependencies are available in the same environment.
