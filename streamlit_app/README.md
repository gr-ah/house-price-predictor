## Instructions to build a Container Image 

  * Base Image : `python:3.9-slim`
  * Copy over everything in the build context (streamlit_app) path
  * Installing Dependencies : `pip install -r requirements.txt`
  * Port: 8501 
  * Launch Command : `streamlit run app.py --server.address=0.0.0.0`

## Dockerfile for streamlit_app on same folder
./Dockerfile

## Build image from Dockerfile using docker or podman

```
-build
podman image build -t streamlit:v1 .

-list
podman images
podman tag localhost/streamlit:v1 docker.io/alanchc/mlops:streamlit

-run locally
podman run -idtP alanchc/mlops:streamlit
podman ps

-logs
podman logs 2e13d0ef6580

--verify ui browser
http://localhost:33963/

--verify cli
curl -vk "http://localhost:33963"
```