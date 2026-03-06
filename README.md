# AI-Native -- DevOps Assignment 4 - Secure API Platform using Kong on Kubernetes

## Project Overview

This project demonstrates an **AI‑Native DevOps platform deployment**
using Kubernetes, Helm, and Kong API Gateway. The objective of the
assignment is to deploy a microservice/API and expose it securely
through Kong while applying DevOps best practices.

The platform demonstrates:

- Secure API Gateway using **Kong OSS**
- **JWT authentication**
- **Rate limiting**
- **IP whitelisting**
- **DDoS protection**
- **Authentication bypass for public APIs**
- **Helm based deployments**
- **Custom Kong Lua plugin logic**
- **SQLite-based user storage**

The implementation includes: 
- Kubernetes based deployment 
- Helm charts for application deployment 
- Kong API Gateway for routing and API management 
- Consumer configuration for authentication and access control 
- Testing APIs through the Kong proxy

The entire infrastructure is provisioned using **Terraform** and deployed using **Helm charts**.

------------------------------------------------------------------------

## Architecture Overview

The architecture consists of the following components:

1.  **Client / API Consumer**
    -   Sends HTTP requests to the system.
2.  **Kong API Gateway**
    -   Acts as the entry point to the platform.
    -   Routes requests to the backend service.
    -   Applies policies such as authentication and rate limiting.
3.  **Kubernetes Cluster**
    -   Hosts all workloads.
    -   Deployments and services are managed through Kubernetes.
4.  **Backend Service**
    -   The actual application running inside Kubernetes pods.
    -   Handles API requests and returns responses.
5.  **Kong Consumer**
    -   Represents authenticated users or applications accessing the
        API.

------------------------------------------------------------------------
# Key Features Implemented

## 1️⃣ API Security

The platform protects APIs using **JWT authentication via Kong**.

Protected APIs require a valid JWT token before accessing backend services.
Example : 
GET /users
Authorization: Bearer <JWT_TOKEN>

## 2️⃣ Rate Limiting

Implemented using **Kong rate-limiting plugin**

Example configuration:
5 requests per minute per IP
This prevents excessive traffic and abuse.

## 3️⃣ IP Whitelisting

Only trusted IP addresses are allowed to access APIs.

Configured via **Kong ip-restriction plugin**.

Example:

whitelist:
<allowed-public-ip>

## 4️⃣ DDoS Protection

Implemented using **CrowdSec open-source security engine**.

CrowdSec analyzes traffic patterns and blocks suspicious requests.


## 5️⃣ Custom Kong Lua Logic

Custom Lua plugin adds additional behavior inside Kong.

Example:

- Add custom response headers
- Extend request validation

Example response header:
X-Demo: DevOps


## 6️⃣ Sample User Service APIs

The sample microservice is implemented using **FastAPI**.

## Authentication APIs

| Endpoint | Method | Description |
|--------|--------|--------|
| `/login` | POST | Authenticate user and return JWT |
| `/verify` | GET | Verify JWT token |

## Protected APIs

| Endpoint | Method | Authentication |
|--------|--------|--------|
| `/users` | GET | Required (JWT) |

## Public APIs

| Endpoint | Method | Authentication |
|--------|--------|--------|
| `/health` | GET | Not required |
| `/verify-public` | GET | Not required |

-------------------------------------------------------------------------------

# Deployment Steps

## 1️⃣ Provision Infrastructure

cd terraform/01-eks

terraform init
terraform plan
terraform apply

Creates:

- AWS VPC
- EKS Cluster
- Node Groups

---

## 2️⃣ Configure Kubernetes Components

cd terraform/02-k8s

terraform init
terraform apply

Deploys:

- Kong API Gateway
- CrowdSec
- Kubernetes namespace

---

## 3️⃣ Build Microservice Image

cd microservice

docker build -t <dockerhub-username>/user-service:latest .
docker push <dockerhub-username>/user-service:latest

---

## 4️⃣ Deploy Service Using Helm

cd helm

helm install user-service ./user-service -n api-platform

---

## 5️⃣ Verify Deployment

Check pods:

kubectl get pods -n api-platform

Get Load Balancer URL:

kubectl get svc -n api-platform

---

# Testing APIs

## Public API


GET /health

Expected response:

{"status":"ok"}

---

## Login API

POST /login?username=test&password=test

Response:

{
"access_token": "<JWT_TOKEN>"
}

---

## Protected API

GET /users
Authorization: Bearer <JWT_TOKEN>

---

# Technologies Used

- **AWS EKS**
- **Kubernetes**
- **Terraform**
- **Helm**
- **Kong API Gateway**
- **CrowdSec**
- **Python FastAPI**
- **SQLite**
- **Docker**

---