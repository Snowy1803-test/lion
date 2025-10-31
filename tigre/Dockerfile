FROM python:latest
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["sh", "-c", "flask run --host=0.0.0.0 --port=5000"]
