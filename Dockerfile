# Stage 1: Build stage to install dependencies
FROM python:3.10-slim as builder

# Set the working directory
WORKDIR /app

# Install build essentials for some dependencies
RUN apt-get update && apt-get install -y --no-install-recommends build-essential && rm -rf /var/lib/apt/lists/*

# Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip wheel --no-cache-dir --wheel-dir /app/wheels -r requirements.txt

# Stage 2: Final stage for the runtime environment
FROM python:3.10-slim

# Set the working directory
WORKDIR /app

# Copy the installed packages from the builder stage
COPY --from=builder /app/wheels /wheels
RUN pip install --no-cache /wheels/*

# Copy the application code and necessary data files
COPY main.py .
COPY custom_gp_model.pkl .
COPY summer_workday_test.csv .

# Expose the port the app runs on
EXPOSE 8050

# Define the command to run the application
CMD ["python", "main.py", "--port", "8050"]