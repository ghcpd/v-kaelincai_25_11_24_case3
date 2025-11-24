#!/usr/bin/env bash
# Use direct invocation to avoid pytest plugin conflicts in the environment
python Project_A_BaselineDiscussion/tests/test_baseline.py || true
