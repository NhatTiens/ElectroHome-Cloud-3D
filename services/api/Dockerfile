FROM python:3.13-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY requirements.lock.txt .
RUN pip install --no-cache-dir --require-hashes -r requirements.lock.txt && useradd --system --uid 10001 appuser
COPY app app
COPY --from=project_schema electrohome_schema /app/packages/project-schema/electrohome_schema
COPY --from=electrical_core electrohome_graph /app/packages/electrical-core/electrohome_graph
ENV PYTHONPATH=/app/packages/project-schema:/app/packages/electrical-core
COPY alembic.ini .
COPY migrations migrations
USER appuser
EXPOSE 8000
CMD ["sh", "-c", "alembic upgrade head && exec uvicorn app.main:app --host 0.0.0.0 --port 8000"]
