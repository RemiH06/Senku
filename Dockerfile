# Senku en el Docker del WSL de Pixilate. Solo se copian los .py: .secrets nunca entra a la imagen.
FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY bot.py commands.py ./
USER nobody
CMD ["python", "bot.py"]
