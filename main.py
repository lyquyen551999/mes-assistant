# Minimal FastAPI app with a single health-check endpoint
from fastapi import FastAPI

# Create the application instance
app = FastAPI()


# Health check: lets clients verify the service is running
@app.get("/health")
def health():
    return {"status": "ok"}
