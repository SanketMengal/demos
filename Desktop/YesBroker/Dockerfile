# Use the official Python base image
FROM python:3.11-slim

# Set environment variables for Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set work directory
WORKDIR /app

# Install build tools and dependencies
RUN apt-get update \
    && apt-get install -y gcc libpq-dev build-essential curl \
    && rm -rf /var/lib/apt/lists/*

# Upgrade pip
RUN pip install --upgrade pip

# Copy dependency definition
COPY requirements.txt /app/

# Install python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the codebase
COPY . /app/

# Collect static files if your settings use 'STATIC_ROOT'
RUN python manage.py collectstatic --noinput

# Ensure media folder exists and permissions are set
RUN mkdir -p /app/media
RUN chmod -R 755 /app/media

# Expose port (change if you want to run on different port)
EXPOSE 8000

# Default command: Use Gunicorn in production, or swap for Django's dev server if testing
CMD ["gunicorn", "YesBroker.wsgi:application", "--bind", "0.0.0.0:8000"]

# --- For development only ---
# Uncomment below line to use Django's runserver for quick testing
# CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
