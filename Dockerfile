FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt /app
RUN pip3 install -r requirements.txt

COPY load_test_api.py /app

ENTRYPOINT ["python3", "load_test_api.py"]