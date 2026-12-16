# 🐮 Wisecow — Dockerized Web Application on Kubernetes

### From a simple web application to a containerized, automated, and Kubernetes-deployed solution with HTTPS support.

![GitHub Actions](https://github.com/SejalHalgekar/AccuKnox-DevOps-Assessment/actions/workflows/docker-build.yml/badge.svg)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?logo=kubernetes&logoColor=white)
![Minikube](https://img.shields.io/badge/Minikube-4B6BB1?logo=kubernetes&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI%2FCD-2088FF?logo=githubactions&logoColor=white)
![NGINX](https://img.shields.io/badge/NGINX-Ingress-009639?logo=nginx&logoColor=white)
![Python](https://img.shields.io/badge/Python-Monitoring-3776AB?logo=python&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?logo=ubuntu&logoColor=white)

---

## ✨ Overview

**Wisecow** is a lightweight web application that displays random fortune messages using the classic `fortune` and `cowsay` utilities.

This project focuses on transforming a simple application into a containerized and Kubernetes-deployed solution using modern DevOps practices.

The application is packaged using Docker, automatically built and published to Docker Hub through GitHub Actions, and deployed on a Minikube Kubernetes cluster.

NGINX Ingress provides application routing, while TLS enables HTTPS access.

The project demonstrates how containerization, CI/CD automation, Kubernetes orchestration, and monitoring work together in a practical DevOps workflow.

## 🛠️ Tech Stack

![Bash](https://img.shields.io/badge/Bash-Scripting-4EAA25?logo=gnubash&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containers-2496ED?logo=docker&logoColor=white)
![Docker Hub](https://img.shields.io/badge/Docker_Hub-Registry-0DB7ED?logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes&logoColor=white)
![Minikube](https://img.shields.io/badge/Minikube-Local_Cluster-4B6BB1?logo=kubernetes&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-Automation-2088FF?logo=githubactions&logoColor=white)
![NGINX](https://img.shields.io/badge/NGINX-Ingress-009639?logo=nginx&logoColor=white)
![Python](https://img.shields.io/badge/Python-Health_Monitoring-3776AB?logo=python&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-Ubuntu-FCC624?logo=linux&logoColor=black)

---

## 🚀 Key Features

- 🐳 **Docker Containerization:** Packages the Wisecow application and its dependencies into a Docker image.
- ⚙️ **Automated CI/CD:** Uses GitHub Actions to automate Docker image building and publishing.
- 📦 **Docker Hub Integration:** Publishes images with `latest` and commit SHA tags.
- ☸️ **Kubernetes Deployment:** Deploys and manages the application using Minikube.
- 🌐 **NodePort Service:** Exposes the application through Kubernetes networking.
- 🔐 **HTTPS Ingress:** Uses NGINX Ingress and TLS for HTTPS access.
- 📊 **Health Monitoring:** Includes Python scripts for application and system monitoring.

## 🏗️ Architecture

The project follows this workflow:

```mermaid
flowchart TD
    A["GitHub Repository"] --> B["GitHub Actions"]
    B --> C["Docker Image Build"]
    C --> D["Docker Hub"]
    D --> E["Kubernetes Deployment"]
    F["kubectl apply"] --> E
    E --> G["Wisecow Pod"]
    G --> H["Kubernetes Service"]
    H --> I["NGINX Ingress Controller"]
    I --> J["HTTPS Client Access"]
```

The GitHub Actions workflow handles image building and publishing. Kubernetes deployment is performed using the supplied manifests.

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
├── LICENSE
├── README.md
└── wisecow.sh
```

---

## 🐳 1. Docker Containerization

The application is containerized using a custom Dockerfile based on **Ubuntu 24.04**.

The Docker image installs the required packages:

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

The Docker image is published to Docker Hub.

**Repository:** [sejalhalgekar/wisecow](https://hub.docker.com/r/sejalhalgekar/wisecow)

Published image tags:

```text
sejalhalgekar/wisecow:latest
sejalhalgekar/wisecow:<commit-sha>
```

Both tags are generated and pushed by the GitHub Actions workflow.

---

## ⚙️ 3. GitHub Actions — CI/CD Pipeline

GitHub Actions automates the Docker image build and publishing process whenever code is pushed to the `main` branch.

**Workflow file:**

`.github/workflows/docker-build.yml`

### Pipeline workflow

1. Checkout the GitHub repository.
2. Verify Docker Hub authentication.
3. Log in to Docker Hub using repository secrets.
4. Build the Docker image.
5. Push the image to Docker Hub.
6. Publish both `latest` and commit SHA tags.

### GitHub repository secrets

Configure the following secrets under:

`GitHub → Settings → Secrets and variables → Actions`

| Secret | Purpose |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub account username |
| `DOCKERHUB_TOKEN` | Docker Hub personal access token |

**Pipeline result:** GitHub Actions successfully authenticated with Docker Hub, built the Wisecow image, and published the image tags.

[![GitHub Actions Workflow](https://img.shields.io/badge/View-GitHub_Actions-2088FF?logo=githubactions&logoColor=white)](https://github.com/SejalHalgekar/AccuKnox-DevOps-Assessment/actions)

---

## ☸️ 4. Kubernetes Deployment

The application is deployed on a local Kubernetes cluster using **Minikube**.

The deployment uses the Docker Hub image:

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

The Wisecow application runs inside a container on port `4499`.

---

## 🌐 5. Kubernetes Service

A Kubernetes NodePort service exposes the application externally.

| Configuration | Value |
|---|---|
| Service type | NodePort |
| Service port | 4499 |
| NodePort | 30499 |
| Container port | 4499 |

### Application access

```text
http://<MINIKUBE-IP>:30499/
```

---

## 🔐 6. NGINX Ingress and HTTPS

NGINX Ingress is configured to route incoming requests to the Wisecow Kubernetes Service.

### Ingress configuration

| Setting | Value |
|---|---|
| Ingress class | nginx |
| Hostname | wisecow.local |
| Backend service | wisecow-service |
| Backend port | 4499 |
| TLS secret | wisecow-tls |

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

Checks application availability and reports HTTP response status and response time.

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

| Test case | Observed result |
|---|---|
| Docker image build | Successful |
| Docker Hub image push | Successful |
| GitHub Actions workflow | Successful |
| Kubernetes node status | Ready |
| Wisecow application pod | 1/1 Running |
| NGINX Ingress controller | 1/1 Running |
| CoreDNS | 1/1 Running |
| kube-proxy | 1/1 Running |
| Storage provisioner | 1/1 Running |
| NodePort application test | HTTP 200 |
| HTTPS Ingress test | HTTP 200 |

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
- TLS private keys and certificate files are excluded from Git tracking.
- `.gitignore` helps prevent accidental commits of sensitive files.
- HTTPS is configured through a Kubernetes TLS secret.

---

## 🎯 Conclusion

This project demonstrates the practical implementation of DevOps principles using Docker, GitHub Actions, Kubernetes, and NGINX Ingress.

Starting with a simple Wisecow web application, the project establishes a containerization and image-publishing pipeline, deploys the application on Kubernetes, exposes it through a NodePort service, and enables HTTPS through Ingress and TLS.

The implementation provides hands-on experience with container management, CI/CD automation, Kubernetes orchestration, application exposure, and health monitoring.

---

## 🔗 Project Links

- **GitHub Repository:** [AccuKnox DevOps Assessment](https://github.com/SejalHalgekar/AccuKnox-DevOps-Assessment)
- **Docker Hub Repository:** [sejalhalgekar/wisecow](https://hub.docker.com/r/sejalhalgekar/wisecow)
- **GitHub Actions:** [View CI/CD Workflow](https://github.com/SejalHalgekar/AccuKnox-DevOps-Assessment/actions)

---

**Developed by Sejal Halgekar**

*AccuKnox DevOps Trainee Practical Assessment*
