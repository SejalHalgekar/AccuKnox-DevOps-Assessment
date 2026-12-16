# 🐮 Wisecow — Dockerized Web Application on Kubernetes

### A lightweight web application containerized with Docker, automated using GitHub Actions, and deployed on Kubernetes with HTTPS support.




\


---

## ✨ Overview

**Wisecow** is a lightweight web application that displays random fortune messages using the classic `fortune` and `cowsay` utilities.

This project focuses on transforming a simple application into a containerized and Kubernetes-deployed solution using modern DevOps practices.

The application is packaged using Docker, automatically built and published to Docker Hub through GitHub Actions, and deployed on a Minikube Kubernetes cluster.

NGINX Ingress provides application routing, while TLS enables secure HTTPS access.

The goal is to demonstrate how application containerization, CI/CD automation, orchestration, and monitoring work together in a practical DevOps workflow.

## 🛠️ Tech Stack







\


---

## 🚀 Key Features

- **Docker Containerization:** Packages the Wisecow application and its dependencies into a Docker image.
- **Automated CI/CD:** Uses GitHub Actions to build and push Docker images whenever code is pushed to `main`.
- **Docker Hub Integration:** Publishes images with both `latest` and commit SHA tags.
- **Kubernetes Deployment:** Runs the containerized application on a Minikube cluster.
- **Service Exposure:** Uses Kubernetes NodePort to make the application accessible.
- **HTTPS Ingress:** Configures NGINX Ingress with TLS for secure application access.
- **Health Monitoring:** Includes Python scripts for application availability and system resource reporting.

## 🏗️ Architecture

The project follows this workflow:

```mermaid
flowchart TD
    A["GitHub Repository"] --> B["GitHub Actions"]
    B --> C["Build Docker Image"]
    C --> D["Push Image to Docker Hub"]
    D --> E["Minikube Kubernetes Cluster"]
    E --> F["Wisecow Deployment"]
    F --> G["Wisecow Pod"]
    G --> H["Kubernetes Service"]
    H --> I["NGINX Ingress Controller"]
    I --> J["HTTPS Client Access"]
```

---

## 📂 Project Structure

```text
AccuKnox-DevOps-Assessment/
│
├── .github/
│   └── workflows/
│       └── docker-build.yml
│
├── certs/
│   └── openssl.cnf
│
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
│
├── scripts/
│   ├── app_health_check.py
│   └── system_health.py
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
└── wisecow.sh
```

---

## 🐳 1. Docker Containerization

The application is containerized using a custom Dockerfile based on **Ubuntu 24.04**.

The image installs the required packages:

- Bash
- Fortune
- Cowsay
- Netcat

### Build the Docker image

```bash
docker build -t wisecow:v1 .
```

### Run the container

```bash
docker run -d \
  -p 4499:4499 \
  --name wisecow-container \
  wisecow:v1
```

### Test the application

```bash
curl http://localhost:4499
```

---

## 📦 2. Docker Hub Image Publishing

The Docker image is hosted on Docker Hub.

**Repository:** [sejalhalgekar/wisecow](https://hub.docker.com/r/sejalhalgekar/wisecow)

Published tags:

```text
sejalhalgekar/wisecow:latest
sejalhalgekar/wisecow:<commit-sha>
```

The GitHub Actions workflow publishes both tags after a successful build.

---

## ⚙️ 3. GitHub Actions — CI/CD Pipeline

The project uses GitHub Actions to automate Docker image building and publishing.

**Workflow file:**

`.github/workflows/docker-build.yml`

### Pipeline workflow

1. Checkout the GitHub repository.
2. Authenticate with Docker Hub.
3. Build the Docker image.
4. Push the image to Docker Hub.
5. Publish the `latest` and commit SHA tags.

### Repository secrets

Configure these under:

`GitHub → Settings → Secrets and variables → Actions`

| Secret               | Purpose                          |
| -------------------- | -------------------------------- |
| `DOCKERHUB_USERNAME` | Docker Hub account username      |
| `DOCKERHUB_TOKEN`    | Docker Hub personal access token |

\<details> \<summary>📋 View CI/CD workflow configuration\</summary>

```yaml
name: Wisecow Docker CI/CD

on:
  push:
    branches:
      - main
  workflow_dispatch:

permissions:
  contents: read

jobs:
  build-and-push:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Verify Docker Hub credentials
        env:
          DOCKERHUB_TOKEN: ${{ secrets.DOCKERHUB_TOKEN }}
        run: |
          set -euo pipefail

          TOKEN="$(printf '%s' "$DOCKERHUB_TOKEN" | tr -d '\r\n')"

          test -n "$TOKEN"

          STATUS=$(curl -sS -o /dev/null -w '%{http_code}' \
            --user "sejalhalgekar:${TOKEN}" \
            "https://auth.docker.io/token?service=registry.docker.io")

          echo "Docker Hub authentication endpoint: HTTP $STATUS"

          test "$STATUS" = "200"

      - name: Login to Docker Hub
        env:
          DOCKERHUB_TOKEN: ${{ secrets.DOCKERHUB_TOKEN }}
        run: |
          set -euo pipefail

          printf '%s' "$DOCKERHUB_TOKEN" | tr -d '\r\n' | \
            docker login docker.io \
            --username "sejalhalgekar" \
            --password-stdin

      - name: Build and push Docker image
        uses: docker/build-push-action@v6
        with:
          context: .
          file: ./Dockerfile
          push: true
          tags: |
            sejalhalgekar/wisecow:latest
            sejalhalgekar/wisecow:${{ github.sha }}
```

\</details>

**Pipeline result:** Docker Hub authentication, image building, and publishing were successfully verified through GitHub Actions.

---

## ☸️ 4. Kubernetes Deployment

The application is deployed on a local Kubernetes cluster using **Minikube**.

The deployment uses the image:

```text
sejalhalgekar/wisecow:latest
```

### Apply Kubernetes manifests

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/ingress.yaml
```

### Verify deployment

```bash
kubectl get nodes
kubectl get deployments
kubectl get pods -A
kubectl get services
kubectl get ingress
```

The deployment runs the Wisecow application on container port `4499`.

---

## 🌐 5. Kubernetes Service

A Kubernetes NodePort service exposes the application externally.

| Configuration  | Value    |
| -------------- | -------- |
| Service type   | NodePort |
| Service port   | 4499     |
| NodePort       | 30499    |
| Container port | 4499     |

Access the application using:

```text
http://<MINIKUBE-IP>:30499/
```

---

## 🔐 6. NGINX Ingress and HTTPS

NGINX Ingress is configured to route incoming requests to the Wisecow Kubernetes Service.

### Ingress configuration

| Setting         | Value           |
| --------------- | --------------- |
| Ingress class   | nginx           |
| Hostname        | wisecow\.local  |
| Backend service | wisecow-service |
| Backend port    | 4499            |
| TLS secret      | wisecow-tls     |

A Kubernetes TLS secret is used to configure HTTPS.

The certificate and private key are maintained locally and should not be committed to GitHub.

### HTTPS verification

```bash
curl -k --resolve wisecow.local:30911:<MINIKUBE-IP> \
  https://wisecow.local:30911/
```

The `-k` option allows testing with the project's self-signed TLS certificate.

---

## 📊 7. Health Monitoring

The project includes two Python scripts for basic application and system monitoring.

### Application health check

```bash
python3 scripts/app_health_check.py
```

Checks application availability and reports its HTTP response status and response time.

### System health monitoring

```bash
python3 scripts/system_health.py
```

Reports system resource information, including:

- CPU usage
- Memory usage
- Disk usage

---

## 🧪 8. Testing and Results

The deployment was tested on the Minikube Kubernetes cluster.

| Test case                 | Observed result |
| ------------------------- | --------------- |
| Docker image build        | Successful      |
| Docker Hub image push     | Successful      |
| GitHub Actions workflow   | Successful      |
| Kubernetes node status    | Ready           |
| Wisecow pod               | 1/1 Running     |
| NGINX Ingress controller  | 1/1 Running     |
| CoreDNS                   | 1/1 Running     |
| kube-proxy                | 1/1 Running     |
| Storage provisioner       | 1/1 Running     |
| NodePort application test | HTTP 200        |
| HTTPS Ingress test        | HTTP 200        |

### Verified application endpoints

**NodePort**

```text
http://192.168.49.2:30499/
```

**HTTPS Ingress**

```text
https://wisecow.local:30911/
```

The Minikube IP and assigned NodePorts may differ in another environment.

---

## 🔒 9. Security Considerations

- Docker Hub credentials are stored as GitHub repository secrets.
- Personal access tokens are not hardcoded in workflow files.
- TLS private keys are excluded from Git tracking.
- `.gitignore` helps prevent accidental commits of sensitive certificate files.
- HTTPS is configured through a Kubernetes TLS secret.

---

## 🎯 Conclusion

This project demonstrates the practical implementation of DevOps principles using Docker, GitHub Actions, Kubernetes, and NGINX Ingress.

Starting with a simple Wisecow web application, the project establishes a containerization and image-publishing pipeline, deploys the application on Kubernetes, exposes it through a NodePort service, and enables HTTPS through Ingress and TLS.

The implementation provides hands-on experience with container management, CI/CD automation, Kubernetes orchestration, application exposure, and basic health monitoring.

---

## 🔗 Project Links

- **GitHub Repository:** [AccuKnox DevOps Assessment](https://github.com/SejalHalgekar/AccuKnox-DevOps-Assessment)
- **Docker Hub Repository:** [sejalhalgekar/wisecow](https://hub.docker.com/r/sejalhalgekar/wisecow)
- **GitHub Actions:** [View CI/CD Workflow](https://github.com/SejalHalgekar/AccuKnox-DevOps-Assessment/actions)

---

**Developed by Sejal Halgekar**

*AccuKnox DevOps Trainee Practical Assessment*
