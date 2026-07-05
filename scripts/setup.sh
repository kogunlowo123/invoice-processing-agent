#!/bin/bash
set -euo pipefail
echo "Setting up Invoice Processing Agent..."
pip install -e ".[dev]"
echo "Setup complete!"
