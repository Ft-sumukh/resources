# ☸️ Kubernetes (K8s) & Container Orchestration

> **"Kubernetes automates deployment, scaling, healing, and traffic routing for containerized workloads across node clusters."**

---

## 📖 Official Learning Resources & Interactive Labs
- **[Kubernetes.io Official Docs](https://kubernetes.io/docs/)**: Architecture, Control Plane, Pods, Deployments, Services, Ingress, CRDs.
- **[Kubernetes the Hard Way (Kelsey Hightower)](https://github.com/kelseyhightower/kubernetes-the-hard-way)**: Bootstrap a cluster from scratch without automated tools to truly understand every component.
- **[Minikube](https://minikube.sigs.k8s.io)** & **[Kind (Kubernetes in Docker)](https://kind.sigs.k8s.io)**: Local K8s testing environments.

---

## 🏗️ Core Architecture Components
- **Control Plane**: `kube-apiserver`, `etcd`, `kube-scheduler`, `kube-controller-manager`.
- **Worker Node**: `kubelet`, `kube-proxy`, Container Runtime (`containerd`).
- **Objects**: Pods, ReplicaSets, Deployments, StatefulSets, DaemonSets, ConfigMaps, Secrets, Ingress Controllers, PersistentVolumes.
- Last Verified: `2026-09-01`
