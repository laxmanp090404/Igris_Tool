# Dockerfile

# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /code

# Prevent Python from writing .pyc files
ENV PYTHONDONTWRITEBYTECODE 1
# Ensure Python output is sent straight to the terminal
ENV PYTHONUNBUFFERED 1

# --- Install System Dependencies and Tools ---

# Update package lists and install prerequisite tools
RUN apt-get update && apt-get install -y curl gnupg wget lsb-release

# --- Install Trivy (Using the new, recommended method) ---
# 1. Download the key and store it in the correct location
RUN wget -qO - https://aquasecurity.github.io/trivy-repo/deb/public.key | gpg --dearmor -o /usr/share/keyrings/trivy.gpg
# 2. Add the Trivy repository, pointing to a STABLE version (bookworm) instead of auto-detecting
RUN echo "deb [signed-by=/usr/share/keyrings/trivy.gpg] https://aquasecurity.github.io/trivy-repo/deb bookworm main" | tee /etc/apt/sources.list.d/trivy.list
# 3. Update package lists again and install Trivy
RUN apt-get update && apt-get install -y trivy

# --- Install Semgrep ---
RUN python3 -m pip install semgrep

# --- Install Python Dependencies ---

# Copy the requirements file into the container
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# --- Copy Application Code ---

# Copy the application code into the container
COPY ./app /code/app

# --- Expose Port and Define Command ---

# Expose the port the app runs on
EXPOSE 8000

# Run the Uvicorn server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# Dockerfile

# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /code

# Prevent Python from writing .pyc files
ENV PYTHONDONTWRITEBYTECODE 1
# Ensure Python output is sent straight to the terminal
ENV PYTHONUNBUFFERED 1

# --- Install System Dependencies and Tools ---

# Update package lists and install prerequisite tools
RUN apt-get update && apt-get install -y curl gnupg wget lsb-release

# --- Install Trivy (Using the new, recommended method) ---
# 1. Download the key and store it in the correct location
RUN wget -qO - https://aquasecurity.github.io/trivy-repo/deb/public.key | gpg --dearmor -o /usr/share/keyrings/trivy.gpg
# 2. Add the Trivy repository, pointing to a STABLE version (bookworm) instead of auto-detecting
RUN echo "deb [signed-by=/usr/share/keyrings/trivy.gpg] https://aquasecurity.github.io/trivy-repo/deb bookworm main" | tee /etc/apt/sources.list.d/trivy.list
# 3. Update package lists again and install Trivy
RUN apt-get update && apt-get install -y trivy

# --- Install Semgrep ---
RUN python3 -m pip install semgrep

# --- Install Python Dependencies ---

# Copy the requirements file into the container
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# --- Copy Application Code ---

# Copy the application code into the container
COPY ./app /code/app

# --- Expose Port and Define Command ---

# Expose the port the app runs on
EXPOSE 8000

# Run the Uvicorn server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

