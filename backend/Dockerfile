FROM python:3.12-slim
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install -r requirements.txt
COPY backend/ .
COPY frontend/ /frontend
EXPOSE 3000
CMD ["python", "app.py"]