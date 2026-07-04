# My First Dockerized App

A simple Flask API containerized with Docker — built as a hands-on Docker practice project.

## What it does
- `/` — returns a JSON response including the container's hostname (proves it's running inside a container)
- `/health` — basic health check endpoint

## How to run locally

```bash
# Build the image
docker build -t my-first-app .

# Run the container
docker run -d -p 5000:5000 my-first-app

# Test it
curl http://localhost:5000
curl http://localhost:5000/health
```

## What I learned
- Writing a Dockerfile from scratch (FROM, WORKDIR, COPY, RUN, EXPOSE, CMD)
- Layer caching (why requirements.txt is copied before app code)
- Mapping container ports to host ports
- Using .dockerignore to keep build context clean

## Next steps
- Add a database container and connect via Docker Compose
- Push image to Docker Hub
- Deploy to Kubernetes (Minikube)
