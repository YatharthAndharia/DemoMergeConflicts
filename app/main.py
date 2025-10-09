from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="FastAPI Health Check API",
    description="A simple FastAPI server with health check endpoint",
    version="1.0.0"
)

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Welcome to FastAPI Server"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return JSONResponse(
        status_code=200,
        content={
            "status": "healthy",
            "service": "FastAPI Server",
            "message": "Service is running successfully"
        }
    )

@app.get('/greetings')
async def greetings():
    """Greetings endpoint"""
    return {"message": "Hello, welcome to the FastAPI Server!"}

# add endponit to return server time
@app.get("/time")
async def server_time():
    """Endpoint to return server time"""
    from datetime import datetime
    return {"server_time": datetime.now().isoformat() + "Z"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
