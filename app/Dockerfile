# --- Этап 1: сборка зависимостей ---
  FROM python:3.12-slim AS builder

  WORKDIR /build
  
  RUN python -m venv /opt/venv
  ENV PATH="/opt/venv/bin:$PATH"
  
  COPY requirements.txt .
  RUN pip install --no-cache-dir -r requirements.txt
  
  
  # --- Этап 2: финальный образ ---
  FROM python:3.12-slim
  
  ENV PYTHONDONTWRITEBYTECODE=1 \
      PYTHONUNBUFFERED=1 \
      PATH="/opt/venv/bin:$PATH"

      RUN apt-get update && \
    apt-get upgrade -y --no-install-recommends && \
    rm -rf /var/lib/apt/lists/*
  
  # Создаём системного пользователя без root-прав
  RUN groupadd --system appgroup && \
      useradd --system --gid appgroup --no-create-home appuser
  
  WORKDIR /app
  
  # Копируем только готовое виртуальное окружение и код
  COPY --from=builder /opt/venv /opt/venv
  COPY main.py .
  
  RUN chown -R appuser:appgroup /app
  
  USER appuser
  
  EXPOSE 8000
  
  CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]