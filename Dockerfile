# FROM mcr.microsoft.com/playwright/python:v1.66.0-noble

FROM mcr.microsoft.com/playwright/python:v1.66.0-noble

WORKDIR /app

# Install Java, Node.js and npm
RUN apt-get update && apt-get install -y \
    openjdk-17-jre-headless \
    nodejs \
    npm \
    && rm -rf /var/lib/apt/lists/*

# Install Allure CLI
RUN npm install -g allure-commandline@2

# Install Python dependencies
RUN pip install --no-cache-dir \
    playwright==1.66.0 \
    pytest \
    pytest-playwright \
    pytest-html \
    allure-pytest \
    pytest-xdist \
    pytest-split \
    axe-playwright-python \
    pytest-playwright-visual-snapshot \
    python-dotenv

# Copy project files
COPY . .

# Execute automation tests
CMD ["python", "-m", "pytest", "tests/test_mobile.py"]