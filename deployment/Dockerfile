dockerfileFROM paddlepaddle/paddle:3.0.0b1-cpu

WORKDIR /app

# Install system deps untuk PaddleOCR + OpenCV
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt.
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py.

EXPOSE 7860

CMD ["streamlit", "run", "app.py", "--server.port=7860", "--server.address=0.0.0.0"]