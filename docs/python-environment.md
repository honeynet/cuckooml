# CuckooML Python Environment

CuckooML uses Python dependencies that are often sensitive to interpreter and package versions. For a predictable setup:

- Use a dedicated virtual environment.
- Record the Python version used for development.
- Install CuckooML and Cuckoo Sandbox dependencies into the same environment.
- Keep the environment isolated from unrelated system packages.

Before running an example, confirm the active interpreter:

```shell
python --version
python -m pip --version
```
