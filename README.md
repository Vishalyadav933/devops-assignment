# DevOps/MLOps Assignment

## 📁 Project Overview

This project is a containerized machine learning inference service built with **FastAPI**. It predicts based on an ML model and is production-ready, deployed via **Kubernetes**, monitored with **Prometheus + Grafana**, and automated using **GitHub Actions** CI/CD.

---

## 🚀 Local Deployment Instructions

1. **Create and activate virtual environment**:

   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   .\venv\Scripts\activate  # Windows
   ```

2. **Install dependencies**:

   ```bash
   pip install -r app/requirements.txt
   ```

3. **Run the API locally**:

   ```bash
   uvicorn app.main:app --reload
   ```

4. **Test the API**:
   Visit: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🐳 Docker Build and Test Instructions

1. **Build the Docker image**:

   ```bash
   docker build -t fastapi-ml-app:latest .
   ```

2. **Run the container**:

   ```bash
   docker run -p 8000:8000 fastapi-ml-app:latest
   ```

3. **Test the API**:
   Visit: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## ☸️ Kubernetes Deployment Guide

1. **Start Minikube**:

   ```bash
   minikube start --driver=docker
   ```

2. **Use Minikube Docker environment**:

   ```bash
   eval $(minikube docker-env)
   ```

3. **Build image for Minikube**:

   ```bash
   docker build -t fastapi-ml-app:latest .
   ```

4. **Apply Kubernetes configs**:

   ```bash
   kubectl apply -f k8s/deployment.yaml
   kubectl apply -f k8s/service.yaml
   ```

5. **Access the API**:

   ```bash
   minikube service ml-api-service --url
   ```

---

## 🔁 CI/CD Pipeline (GitHub Actions)

* **Trigger**: On every push to `main` branch
* **Steps**:

  * Checkout code
  * Set up Docker Buildx
  * Authenticate with DockerHub
  * Build and push image `fastapi-ml-app:latest`

> ✅ Secrets used: `DOCKER_USERNAME`, `DOCKER_PASSWORD`

Workflow file: `.github/workflows/deploy.yml`

---

## 📊 Grafana Dashboard Access Instructions

1. **Deploy monitoring stack**:

   ```bash
   cd kube-prometheus
   kubectl apply --server-side -f manifests/setup
   kubectl apply -f manifests/
   ```

2. **Access Grafana**:

   ```bash
   kubectl port-forward -n monitoring svc/grafana 3000:3000
   ```

   Open: [http://localhost:3000](http://localhost:3000)
   Default credentials:

   * Username: `admin`
   * Password: `admin`

3. **View Dashboards**: Import from JSON or explore auto-created ones.

---

## ⚙️ Notes on Scalability, Improvements, and Assumptions

### Scalability

* Easily scalable via Kubernetes by increasing replicas.
* Stateless API allows horizontal scaling.

### Improvements

* Add Ingress with TLS termination
* Model versioning and endpoint versioning
* Implement liveness and readiness probes
* Add testing & linting to CI pipeline
* Push monitoring stack to `k8s/monitoring` instead of cloning

### Assumptions

* The model is already trained and stored under `/model`
* Using Minikube for local Kubernetes testing
* DockerHub used for public image registry

---

✅ **Ready for evaluation and deployment**

---

## ✍️ Author

**Name:** Vishal Yadav
**Phone:** 7841048227
**Email:** [devops.vishal8227@gmail.com](mailto:devops.vishal8227@gmail.com)
