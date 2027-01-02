# Kubernetes Deployment Code
kubectl create secret docker-registry dockerhub-creds \
  --docker-server=https://index.docker.io/v1/ \
  --docker-username=alanchc \
  --docker-password=<read-only-access-token>

kubectl patch serviceaccount default -n default \
  -p '{"imagePullSecrets":[{"name":"dockerhub-creds"}]}'

kubectl create deployment streamlit --image=alanchc/mlops:streamlit-43e3c16 --port=8501 --dry-run -o yaml

#deployment/kubernetes/streamlit-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: streamlit
  name: streamlit
spec:
  replicas: 1
  selector:
    matchLabels:
      app: streamlit
  strategy: {}
  template:
    metadata:
      labels:
        app: streamlit
    spec:
      imagePullSecrets:
        - name: dockerhub-creds
      containers:
      - image: alanchc/mlops:streamlit-43e3c16
        name: mlops
        ports:
        - containerPort: 8501
        resources: {}

kubectl apply -f deployment/kubernetes/streamlit-deployment.yaml