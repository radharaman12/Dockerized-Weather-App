# Use a lightweight official Python image as the base.
FROM python:3.12-slim

# Set the working directory inside the container.
WORKDIR /app

# Copy only the requirements file first (better Docker layer caching:
# dependencies are only reinstalled if requirements.txt changes).
COPY requirements.txt .

# Install Python dependencies. --no-cache-dir keeps the image smaller.
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the container.
COPY . .

# Document that the container listens on port 5000.
EXPOSE 5000

# NOTE: We do NOT set OPENWEATHER_API_KEY here.
# It must be passed at "docker run" time with -e OPENWEATHER_API_KEY=...
# This keeps the secret out of the image and out of source control.

# Command to run the Flask application when the container starts.
CMD ["python", "app.py"]
