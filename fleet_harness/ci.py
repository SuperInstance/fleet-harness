"""Generate GitHub Actions workflow for fleet CI."""


def generate_workflow() -> str:
    return """name: Fleet CI
on: [push, pull_request]
jobs:
  rust:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: dtolnay/rust-toolchain@stable
      - run: cargo build
      - run: cargo test

  python:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: '3.11'}
      - run: pip install -e .
      - run: pytest tests/

  cuda:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: |
          apt-get update && apt-get install -y nvidia-cuda-toolkit
          nvcc -O3 -arch=sm_86 test_*.cu -o test_cuda
          ./test_cuda
"""


def write_workflow(path: str = '.github/workflows/fleet-ci.yml'):
    """Write the workflow file to disk."""
    import os
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(generate_workflow())
    print(f"Written to {path}")
