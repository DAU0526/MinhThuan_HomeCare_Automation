#!/bin/bash
# Test Runner Script for Robot Framework

echo "=========================================="
echo "BTaskee Automation Test Suite"
echo "=========================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Create results directory
mkdir -p results
mkdir -p screenshots

# Run all tests
echo "Running all tests..."
robot --outputdir results --screenshots on_failure tests/

# Check exit code
if [ $? -eq 0 ]; then
    echo -e "${GREEN}All tests passed!${NC}"
    exit 0
else
    echo -e "${RED}Some tests failed. Check results/log.html for details${NC}"
    exit 1
fi
