# Homework 10 Run Notes (English)

**Environment Setup:**
*   OS: Windows with WSL 2 (Ubuntu).
*   Tools installed: Docker (v29.1.3), `kubectl` (Client Version v1.37.4, Kustomize v5.8.1), and `kind` (v0.33.0).

**Execution Flow:**
1.  **Local Test (Q1):** 
    *   Moved to the `hw5` directory and built the Docker image: `docker build -t zoomcamp-model:2026-hw10 .`
    *   Ran the container locally and executed `python3 ../hw5/q6_test.py`.
    *   Result: `0.769799` (rounded to `0.770`).

2.  **Cluster Creation (Q2-Q5):** 
    *   Created the `kind` cluster: `kind create cluster --name mlzoomcamp-2026`.
    *   Loaded the local Docker image into the cluster using `kind load docker-image zoomcamp-model:2026-hw10 --name mlzoomcamp-2026`.
    *   Verified primitives: `Pod` is the smallest unit, and the default service type is `ClusterIP`.

3.  **Deployment & Inspection (Q6-Q8):** 
    *   Navigated to the `hw10` folder and applied the manifests: `kubectl apply -f deployment.yaml -f service.yaml -f hpa.yaml`.
    *   Used `grep` to inspect the YAML files directly:
        *   Container port: `9696`
        *   Service selector: `app: subscription`
        *   HPA maxReplicas: `3`

4.  **Port Forwarding & Validation:** 
    *   Exposed the service using `kubectl port-forward service/subscription 9696:80 --context kind-mlzoomcamp-2026`.
    *   Ran the test script again from a separate terminal; the probability matched the local test (0.769799).

5.  **Cleanup:** 
    *   Deleted the cluster to free up resources: `kind delete cluster --name mlzoomcamp-2026`.