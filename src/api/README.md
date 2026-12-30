## Intructions to build Container Image for this FastAPI App 

Create the Dockerfile in the root of the source code (`house-prcice-predictor`). 

Following is all the information you would need to start building the container image for this app 


  * Base Image : `python:3.15.3-slim`
  * To install dependencies: `pip install requirements.txt`
  * Port: `8000`
  * Launch Command : `uvicorn main:app --host 0.0.0.0 --port 8000`

Directory structure inside the container should look like this 

## Build image from Dockerfile using docker or podman

```
-build
podman image build -t fastapi .

-list
podman images
podman tag localhost/fastapi:latest docker.io/alanchc/mlops:fastapi

-run locally
podman run -idtP alanchc/mlops:fastapi
podman ps

-logs
podman logs 4b0fe646d694

--verify
curl -X POST "http://localhost:34525/predict" \
-H "Content-Type: application/json" \
-d '{"sqft": 1500, "bedrooms": 3, "bathrooms": 2, "location": "suburban", "year_built": 2000, "condition": "fair"}'
```

```
/app
  main.py
  schemas.py
  inference.py
  requirements.txt
  /models
     /trained
         house_price_model.pkl
         preprocessor.pkl
```

