
# **StoryStudio AI – Intelligent Multi-Scene Story Generator**

StoryStudio AI is an end-to-end application that generates structured, multi-scene stories based on a user-provided character description and genre.
The system is built with a **FastAPI backend**, a **Gemini 2.5 Flash–powered AI story engine**, and a **custom HTML/CSS frontend**.

The project demonstrates a complete modern AI application architecture: prompt engineering, model orchestration, backend API design, and UI integration.

---

## **Project Structure**

```
project/
├── backend/
│   ├── .env                 # Environment variables (Gemini API Key)
│   ├── main.py              # FastAPI backend serving API + frontend
│   └── story_generator.py   # Gemini-based story and scene generator
└── frontend/
    └── index.html           # Standalone HTML/CSS/JS frontend
```

---

## **Features**

### **AI-Powered Story Generation**

* Creates a detailed character profile based on the user description.
* Generates structured multi-scene stories (2–4 scenes).
* Ensures character consistency across scenes.
* Produces story text in a predictable, parser-friendly format.

### **Clear API–Frontend Separation**

* Backend exposes a single `/generate-story` POST endpoint.
* Frontend communicates using simple `fetch()` calls.
* Output is rendered into a responsive, styled UI.

### **Stable and Maintainable Architecture**

* `story_generator.py` isolates all AI logic.
* `main.py` handles web routing, CORS, and serving static files.
* Frontend logic is modular and contained within the browser.

---

## **Tech Stack**

* **Backend:** FastAPI, uvicorn
* **AI Engine:** Google Gemini 2.5 Flash
* **Frontend:** HTML, CSS, vanilla JavaScript
* **Config:** Python-dotenv for environment management

---

## **Backend Overview**

The backend provides two main responsibilities:

### **1. Serve the Frontend**

`main.py` serves `index.html` at the root `/` route.

### **2. Provide the Story Generation API**

`POST /generate-story`

Request format:

```json
{
  "character_description": "string",
  "genre": "string",
  "num_scenes": 3
}
```

Response format:

```json
{
  "character_profile": "...",
  "story": "...",
  "scenes": [
    {
      "title": "Scene 1",
      "text": "Description...",
      "image_url": "..."
    }
  ]
}
```

The API endpoint is defined in `main.py`, which delegates the entire generation process to `story_generator.py`.

---

## **Story Generator Overview**

`story_generator.py` handles:

* Loading the Gemini API Key from `.env`
* Creating the character profile prompt
* Generating the multi-scene story
* Parsing scene titles and text
* Enforcing the required number of scenes
* Adding placeholder image URLs for each scene

This separation ensures reproducibility and simplifies future improvements (e.g., upgrading to real image generation).

---

## **Environment Setup**

Inside `backend/.env`:

```
GEMINI_API_KEY=your_key_here
```

---

## **Installation & Setup**

### **1. Create a virtual environment**

```
cd project/backend
python -m venv venv
```

Activate it:

* Windows: `.\venv\Scripts\activate`
* Mac/Linux: `source venv/bin/activate`

### **2. Install backend dependencies**

```
pip install fastapi uvicorn python-dotenv google-generativeai
```

---

## **Running the Backend**

In the `backend/` directory:

```sh
uvicorn main:app --port 8000
```

Backend will be available at:

```
http://127.0.0.1:8000
```

Visiting this URL loads the frontend automatically because `main.py` serves `index.html`.

---

## **Running the Frontend**

If you prefer running the frontend manually:

```
Open project/frontend/index.html in your browser
```

However, in the final version, the backend already serves the UI.

---

## **API Usage**

Example request (via JavaScript):

```js
fetch("http://127.0.0.1:8000/generate-story", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    character_description: "A calm swordsman with silver eyes",
    genre: "fantasy",
    num_scenes: 3
  })
});
```

---

## **Potential Extensions**

* Integrate an actual image-generation model
* Add downloadable story PDFs
* Add user accounts with saved story history
* Convert frontend to React or Next.js for production
* Deploy backend to Render/Railway
* Deploy frontend to Vercel

---

## **License**

This project is open-source and free for personal or educational use.

---
