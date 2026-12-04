# Start from the official slim Python 3.13 base image
FROM python:3.13-slim

# Set /app as the working directory inside the container
WORKDIR /app

# Copy the dependency list into the working directory
COPY requirements.txt .

# Install the Python dependencies without keeping pip's download cache
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code, SOP document and home page into the working directory
COPY main.py mes_tools.py mes_data.py rag.py sop.md index.html ./

# Start the FastAPI app with uvicorn, listening on all interfaces at port 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
