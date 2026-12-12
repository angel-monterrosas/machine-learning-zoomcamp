# Notas de Ejecución - Tarea 10 (Español)

**Configuración del Entorno:**
*   Sistema Operativo: Windows con WSL 2 (Ubuntu).
*   Herramientas instaladas: Docker (v29.1.3), `kubectl` (Client Version v1.37.4, Kustomize v5.8.1) y `kind` (v0.33.0).

**Flujo de Ejecución:**
1.  **Prueba Local (P1):** 
    *   Me moví al directorio `hw5` y construí la imagen de Docker: `docker build -t zoomcamp-model:2026-hw10 .`
    *   Ejecuté el contenedor localmente y corrí `python3 ../hw5/q6_test.py`.
    *   Resultado: `0.769799` (redondeado a `0.770`).

2.  **Creación del Clúster (P2-P5):** 
    *   Creé el clúster con `kind`: `kind create cluster --name mlzoomcamp-2026`.
    *   Cargué la imagen de Docker local al clúster usando `kind load docker-image zoomcamp-model:2026-hw10 --name mlzoomcamp-2026`.
    *   Verifiqué las primitivas: `Pod` es la unidad más pequeña y el servicio por defecto es `ClusterIP`.

3.  **Despliegue e Inspección (P6-P8):** 
    *   Navegué a la carpeta `hw10` y apliqué los manifiestos: `kubectl apply -f deployment.yaml -f service.yaml -f hpa.yaml`.
    *   Usé `grep` para inspeccionar los archivos YAML directamente:
        *   Puerto del contenedor: `9696`
        *   Selector del servicio: `app: subscription`
        *   maxReplicas del HPA: `3`

4.  **Port Forwarding y Validación:** 
    *   Expuse el servicio usando `kubectl port-forward service/subscription 9696:80 --context kind-mlzoomcamp-2026`.
    *   Corrí el script de prueba de nuevo desde otra terminal; la probabilidad coincidió con la prueba local (0.769799).

5.  **Limpieza:** 
    *   Eliminé el clúster para liberar recursos: `kind delete cluster --name mlzoomcamp-2026`.