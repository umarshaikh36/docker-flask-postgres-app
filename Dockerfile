# Use a slim base image (smaller size than default python image)
FROM python:3.11-slim

# Set working directory inside the container
WORKDIR /app

# Copy requirements FIRST (before app code) so Docker can cache this layer.
# If only app.py changes later, this pip install step won't re-run.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Now copy the rest of the app code
COPY . .

# Document which port the app listens on
EXPOSE 5000

# Command that runs when the container starts
CMD ["python", "app.py"]
