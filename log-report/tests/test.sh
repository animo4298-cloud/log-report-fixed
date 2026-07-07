#!/bin/bash

# pytest and pytest-json-ctrf are baked into the environment image
# (environment/Dockerfile) -- this script installs nothing.

mkdir -p /logs/verifier

if pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
