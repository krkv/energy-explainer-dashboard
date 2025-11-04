# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Set the working directory
WORKDIR /app

# Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code and necessary data files
COPY . .

# Expose the port the app runs on
EXPOSE 8050

# Define the command to run the application
CMD ["python", "main.py", "--host", "0.0.0.0"]