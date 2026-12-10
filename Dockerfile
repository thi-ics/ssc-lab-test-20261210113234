FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8080

WORKDIR /app
COPY src/research_agent/ ./research_agent/

RUN useradd --system --uid 10001 --create-home appuser
USER 10001:10001

EXPOSE 8080
CMD ["python", "-m", "research_agent.app"]
