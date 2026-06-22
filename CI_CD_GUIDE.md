# CI/CD Integration Guide

## GitHub Actions Integration

### 1. GitHub Actions Workflow

Create `.github/workflows/qa-tests.yml`:

```yaml
name: QA Automation Tests

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main, develop ]
  schedule:
    - cron: '0 2 * * *'  # Daily at 2 AM

jobs:
  test:
    runs-on: ubuntu-latest
    
    strategy:
      matrix:
        python-version: ['3.9', '3.10', '3.11']
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        cd qa-automation
        pip install -r requirements.txt
    
    - name: Run QA Tests
      run: |
        cd qa-automation
        robot --outputdir results --screenshots on_failure tests/
    
    - name: Upload test results
      if: always()
      uses: actions/upload-artifact@v3
      with:
        name: test-results
        path: qa-automation/results/
    
    - name: Upload screenshots
      if: failure()
      uses: actions/upload-artifact@v3
      with:
        name: test-screenshots
        path: qa-automation/screenshots/
```

### 2. Docker Integration

Create `Dockerfile.qa`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    chromium-browser \
    chromium-common \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY qa-automation/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy QA files
COPY qa-automation/ .

# Run tests
CMD ["robot", "--outputdir", "results", "--screenshots", "on_failure", "tests/"]
```

Build and run:
```bash
docker build -f Dockerfile.qa -t btaskee-qa .
docker run -v $(pwd)/qa-automation:/app btaskee-qa
```

### 3. Jenkins Integration

Create `Jenkinsfile` in `qa-automation/`:

```groovy
pipeline {
    agent any
    
    stages {
        stage('Setup') {
            steps {
                sh '''
                    cd qa-automation
                    python -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }
        
        stage('Test') {
            steps {
                sh '''
                    cd qa-automation
                    . venv/bin/activate
                    robot --outputdir results --screenshots on_failure tests/
                '''
            }
        }
        
        stage('Results') {
            steps {
                publishHTML([
                    reportDir: 'qa-automation/results',
                    reportFiles: 'log.html',
                    reportName: 'Robot Framework Report'
                ])
                junit 'qa-automation/results/output.xml'
            }
        }
    }
    
    post {
        always {
            archiveArtifacts artifacts: 'qa-automation/results/**', allowEmptyArchive: true
            archiveArtifacts artifacts: 'qa-automation/screenshots/**', allowEmptyArchive: true
        }
    }
}
```

### 4. GitLab CI Integration

Create `.gitlab-ci.yml`:

```yaml
image: python:3.11

stages:
  - test

qa_tests:
  stage: test
  
  before_script:
    - cd qa-automation
    - pip install -r requirements.txt
    - apt-get update && apt-get install -y chromium-browser
  
  script:
    - robot --outputdir results --screenshots on_failure tests/
  
  artifacts:
    when: always
    paths:
      - qa-automation/results/
      - qa-automation/screenshots/
    reports:
      junit: qa-automation/results/output.xml
  
  retry:
    max: 2
    when: runner_system_failure
```

### 5. Environment Setup for CI

Create `.github/workflows/setup-ci.yml`:

```yaml
name: Setup CI Environment

on:
  workflow_call:

jobs:
  setup:
    runs-on: ubuntu-latest
    
    steps:
    - name: Install Chrome
      run: |
        curl https://dl-ssl.google.com/linux/linux_signing_key.pub | sudo apt-key add -
        sudo apt-get update
        sudo apt-get install -y google-chrome-stable
    
    - name: Check Chrome version
      run: google-chrome --version
```

## Local Development CI

### Using pre-commit hooks

Create `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: local
    hooks:
      - id: robot-tests
        name: Robot Tests
        entry: bash -c 'cd qa-automation && python test_runner.py -T smoke'
        language: system
        types: [python]
        stages: [commit]
        pass_filenames: false
```

Install:
```bash
pip install pre-commit
pre-commit install
```

## Continuous Monitoring

### Test Result Reporting

```bash
# Generate HTML report
robot --outputdir results --log log.html --report report.html tests/

# With metrics
robot --outputdir results \
      --log log.html \
      --report report.html \
      --output output.xml \
      tests/
```

### Parse JUnit XML

```python
import xml.etree.ElementTree as ET

def parse_results(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()
    
    stats = root.find('statistics')
    total = stats.find('total')
    
    print(f"Total: {total.get('total')}")
    print(f"Passed: {total.get('passed')}")
    print(f"Failed: {total.get('failed')}")
```

## Best Practices

1. **Parallel Execution**: Use pabot for faster CI/CD runs
2. **Retry Logic**: Implement retry for flaky tests
3. **Reporting**: Publish results to dashboard
4. **Notifications**: Alert on test failures
5. **Performance**: Cache dependencies
6. **Artifacts**: Archive test results and screenshots

## Example: Complete CI Pipeline

```bash
#!/bin/bash

set -e

echo "Starting QA Automation Pipeline..."

cd qa-automation

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Create directories
mkdir -p results screenshots

# Run tests
echo "Running tests..."
robot --outputdir results \
      --screenshots on_failure \
      -L TRACE \
      tests/

# Check results
RETURN_CODE=$?

if [ $RETURN_CODE -eq 0 ]; then
    echo "✅ All tests passed!"
else
    echo "❌ Some tests failed!"
fi

exit $RETURN_CODE
```

---

For more information on CI/CD integration, check individual platform documentation.
