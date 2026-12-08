FROM python:3

WORKDIR /code

# Copy `requirements.txt`
COPY requirements.txt .

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

RUN useradd --system --no-create-home app
USER app

# serve para documentar a porta que a aplicação irá utilizar
# EXPOSE 8000 
# CMD ["sh", "-c", "uvicorn app.exemplo:app --host 0.0.0.0 --port 8000 --reload"]
# CMD ["sh", "-c", "fastapi dev exemplo.py --host 0.0.0.0 --port 8000"]
