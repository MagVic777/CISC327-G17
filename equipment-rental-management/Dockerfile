FROM python:3.12-slim

<<<<<<< HEAD
WORKDIR /app

COPY requirements.txt ./
=======
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    FLASK_RUN_HOST=0.0.0.0 \
    FLASK_RUN_PORT=5000

WORKDIR /app

COPY requirements.txt .
>>>>>>> main
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

<<<<<<< HEAD
CMD ["python", "-m", "flask", "--app", "run", "run", "--host=0.0.0.0", "--port=5000"]
=======
CMD ["python", "run.py"]
>>>>>>> main
