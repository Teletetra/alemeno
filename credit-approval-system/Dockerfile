FROM python:3.11

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chmod +x /app/scripts/wait_for_db.sh

CMD ["sh", "/app/scripts/wait_for_db.sh"]