FROM python:3.11.9-alpine
ENV PYTHONUNBUFFERED=1

WORKDIR /usr/src/keylabs_test_task
COPY . .
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

RUN adduser --disabled-password --no-create-home app
USER app

CMD ["python", "-m", "src.main"]