FROM python:3.11.10-slim AS prepare
WORKDIR /app
COPY scripts/requirements-nuscenes.txt .
RUN python -m pip install --no-cache-dir -r requirements-nuscenes.txt filelock==3.16.1
COPY scripts/prepare_data.py scripts/prepare_local.py ./
ENTRYPOINT ["python", "/app/prepare_local.py"]

FROM python:3.11.10-slim AS worker
WORKDIR /app
ENV PYTHONUNBUFFERED=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
COPY worker/requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY scripts/prepare_data.py /app/prepare_data.py
COPY worker/ /app/
HEALTHCHECK --interval=5s CMD ["python", "health.py"]
CMD ["python", "main.py"]

# pip install nuscenes-devkit
#python -m pip install --upgrade pip setuptools wheel
#python=3.10 pip -y
