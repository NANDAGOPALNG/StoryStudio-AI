import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("ERROR: GEMINI_API_KEY not found in .env file")
    print("   Create a .env file with: GEMINI_API_KEY=your_key_here")
    raise ValueError("GEMINI_API_KEY is required")

genai.configure(api_key=api_key)

# Use correct Gemini model names
STORY_MODEL = "gemini-2.5-flash"  # Updated model name

async def generate_story_with_images(character: str, genre: str, num_scenes: int = 3):
    """
    Generates a short story using Gemini.
    Note: Gemini doesn't generate images directly, only text.
    We'll return placeholder image URLs.
    """
    
    print(f"Generating {num_scenes}-scene {genre} story with Gemini...")
    
    # Initialize model
    model = genai.GenerativeModel(STORY_MODEL)
    
    # 1. Generate character profile
    character_prompt = f"""
    Create a detailed character profile for a {genre} story:
    Character: {character}
    
    Include:
    1. Physical appearance
    2. Personality traits
    3. Background story
    4. Key attributes that remain consistent
    """
    
    print("   Step 1: Creating character profile...")
    character_response = model.generate_content(character_prompt)
    character_profile = character_response.text
    
    # 2. Generate story with scenes
    story_prompt = f"""
    Write a {num_scenes}-scene {genre} story featuring this character:
    
    Character Profile:
    {character_profile}
    
    Requirements:
    1. Create exactly {num_scenes} scenes
    2. Each scene should be 2-3 sentences
    3. Start each scene with "Scene X:" (e.g., "Scene 1:", "Scene 2:")
    4. Keep the character's appearance and personality consistent
    5. Make it engaging and descriptive
    
    Example format:
    Scene 1: [description]
    Scene 2: [description]
    Scene 3: [description]
    """
    
    print("   Step 2: Writing story scenes...")
    story_response = model.generate_content(story_prompt)
    story_text = story_response.text
    
    # 3. Parse scenes from the story
    scenes = []
    lines = story_text.strip().split('\n')
    current_scene = {"title": "", "text": "", "image_url": ""}
    
    for line in lines:
        line = line.strip()
        if line.lower().startswith("scene") and ':' in line:
            # Save previous scene if exists
            if current_scene["title"]:
                scenes.append(current_scene.copy())
            
            # Start new scene
            parts = line.split(':', 1)
            current_scene = {
                "title": parts[0].strip(),
                "text": parts[1].strip() if len(parts) > 1 else "",
                "image_url": f"https://placehold.co/400x300/4A5568/FFFFFF?text={len(scenes)+1}"  # Placeholder
            }
        elif line and current_scene["title"]:
            # Add to current scene text
            current_scene["text"] += " " + line
    
    # Add the last scene
    if current_scene["title"]:
        scenes.append(current_scene.copy())
    
    # Ensure we have the right number of scenes
    if len(scenes) < num_scenes:
        for i in range(len(scenes), num_scenes):
            scenes.append({
                "title": f"Scene {i+1}",
                "text": f"An exciting moment in the {genre} adventure.",
                "image_url": f"https://placehold.co/400x300/4A5568/FFFFFF?text={i+1}"
            })
    elif len(scenes) > num_scenes:
        scenes = scenes[:num_scenes]
    
    print(f"   Step 3: Generated {len(scenes)} scenes")
    
    # Return the structured data
    return {
        "character_profile": character_profile,
        "story": story_text,
        "scenes": scenes
    }