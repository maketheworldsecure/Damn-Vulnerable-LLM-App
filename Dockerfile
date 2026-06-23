FROM python:3.12-slim

LABEL maintainer="Deepak Krishnan PR"
LABEL description="Uranium235 — OWASP Top 10 for LLM Applications Security Range"

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py page.py ./

EXPOSE 5000

ENV PYTHONUNBUFFERED=1

CMD ["python", "app.py"]
