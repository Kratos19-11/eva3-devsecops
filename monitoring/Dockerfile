FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt prometheus-flask-exporter==0.23.2
COPY app.py .
COPY monitoring/wsgi.py .
EXPOSE 5000
CMD ["flask", "--app", "wsgi", "run", "--host=0.0.0.0", "--port=5000"]
