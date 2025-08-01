FROM python:3.13-slim

WORKDIR /usr/src/app

RUN pip install uv

COPY pyproject.toml uv.lock* ./

RUN uv pip install . --system

COPY . .

CMD ["python", "main.py"]
