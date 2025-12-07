from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from story_generator import generate_story_with_images  # Import the real function
import os


app = FastAPI(title="StoryStudio AI Backend")

allowed_origins = [
    "http://localhost:3000",
    "http://localhost:8000",
    "https://your-app.onrender.com",  # Your Render URL
    "https://*.onrender.com",  # Wildcard for all Render apps
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,  # Use the list above
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve HTML at root
@app.get("/")
async def serve_frontend():
    return FileResponse("index.html")

# API endpoint
class StoryRequest(BaseModel):
    character_description: str
    genre: str
    num_scenes: int

@app.post("/generate-story")
async def generate_story(request: StoryRequest):
    try:
        print(f"\nReceived request:")
        print(f"   Character: {request.character_description[:80]}...")
        print(f"   Genre: {request.genre}, Scenes: {request.num_scenes}")
        
        # Call the REAL function from story_generator.py
        story_data = await generate_story_with_images(
            character=request.character_description,
            genre=request.genre,
            num_scenes=request.num_scenes
        )
        
        print("Story generated successfully")
        print(f"   Scenes returned: {len(story_data.get('scenes', []))}")
        
        return story_data
        
    except Exception as e:
        print(f"Error generating story: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Health check endpoint
@app.get("/health")
async def health_check():

    return {"status": "healthy", "service": "story-generator"}

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)

