FROM python:3.12-slim
WORKDIR /app
COPY envios.csv /app/envios.csv
COPY src /app/src
RUN pip install --no-cache-dir "fastapi==0.115.*" "uvicorn[standard]==0.30.*"
EXPOSE 8080
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8080"]
