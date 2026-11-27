#!/bin/bash
set -e

/usr/bin/python3 -m pip install pre-commit
pre-commit --version

pre-commit install
