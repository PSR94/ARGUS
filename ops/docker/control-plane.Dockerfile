FROM python:3.11-slim
WORKDIR /app
COPY control-plane /app/control-plane
COPY risk-lab /app/risk-lab
COPY datasets /app/datasets
COPY evidence-store /app/evidence-store
RUN pip install --no-cache-dir -e /app/control-plane
CMD ["uvicorn", "argus_api.main:app", "--app-dir", "control-plane", "--host", "0.0.0.0", "--port", "8080"]
