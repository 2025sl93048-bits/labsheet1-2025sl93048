# Use an official Python base image
FROM python:3.9-slim

# Set a working directory inside the container
WORKDIR /app

# Copy the calculator application source code into the container
COPY . .

# Configure the default command to execute the application interactively
CMD ["python", "main.py"]
