from fastapi import FastAPI
import uvicorn

# OpenTelemetry Imports
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter,
    SimpleSpanProcessor,
)
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

# 1. Set up OpenTelemetry
# Initialize a TracerProvider
trace.set_tracer_provider(TracerProvider())

# Configure a console exporter to print spans to the console
trace.get_tracer_provider().add_span_processor(
    SimpleSpanProcessor(ConsoleSpanExporter())
)

# Create a FastAPI application instance
app = FastAPI()

# 2. Instrument the FastAPI application
FastAPIInstrumentor.instrument_app(app)

# Define a simple root endpoint
@app.get("/")
async def read_root():
    """A simple endpoint that returns a welcome message."""
    return {"Hello": "World"}

@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    """An endpoint with a path parameter and an optional query parameter."""
    return {"item_id": item_id, "q": q}

# A main block to run the app with uvicorn for easy testing
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)