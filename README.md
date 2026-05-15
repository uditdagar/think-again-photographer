# 📸 Think Again, Photographer

An AI-powered photography critique platform that roasts your photos while also giving meaningful technical feedback.

Upload any image and the AI will:

* 🔥 Roast your photography choices
* 📷 Analyze composition, lighting, framing, and storytelling
* 🛠 Suggest actionable improvements
* 🎨 Compare your style with famous photographers
* 📊 Score different photography aspects
* 🎬 Give a final verdict

Built using multimodal AI with OpenAI Vision APIs.

---

# 🚀 Live Demo

## Frontend (Streamlit)

[https://think-again-photographer.streamlit.app/](https://think-again-photographer.streamlit.app/)

---

## Backend API (Render)

[https://think-again-photographer.onrender.com/](https://think-again-photographer.onrender.com/)

---

## Swagger Documentation

[https://think-again-photographer.onrender.com/docs](https://think-again-photographer.onrender.com/docs)

---

# 🧠 Features

* AI-generated photography roasts
* Technical image analysis
* Photography improvement suggestions
* Famous photographer comparisons
* Multiple roast personalities
* Structured JSON AI responses
* FastAPI backend
* Streamlit frontend
* OpenAI Vision integration

---

# 🏗️ Tech Stack

## Frontend

* Streamlit

## Backend

* FastAPI
* Uvicorn

## AI

* OpenAI Vision API
* GPT-4.1-mini

## Other Libraries

* Python
* Requests
* Pillow
* python-dotenv

---

# 📂 Project Structure

```bash
think-again-photographer/
│
├── app/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   ├── prompts/
│   └── models/
│
├── streamlit_app.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/uditdagar/think-again-photographer.git
cd think-again-photographer
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

## Create `.env`

```env
OPENAI_API_KEY=your_openai_api_key
```

---

# ▶️ Run Locally

## Start Backend

```bash
uvicorn app.main:app --reload
```

Backend runs at:

```text
http://127.0.0.1:8000
```

---

## Start Frontend

```bash
streamlit run streamlit_app.py
```

---

# 📡 API Endpoint

## Analyze Image

```http
POST /analyze
```

### Form Data

| Field | Type   |
| ----- | ------ |
| file  | image  |
| mode  | string |

---

# 🎭 Roast Modes

* Savage
* Friendly
* Professional Critic
* Film Photographer

---

# 📸 Example Output

```json
{
  "roast": "Congratulations, you've mastered the art of taking a photo that looks accidental.",
  "technical_feedback": [
    "Lighting is decent",
    "Composition lacks a focal point"
  ],
  "improvements": [
    "Use rule of thirds",
    "Reduce background clutter"
  ],
  "photographer_comparison": "Reminiscent of candid street photography.",
  "final_verdict": "Potential detected.",
  "scores": {
    "composition": 5,
    "lighting": 7,
    "creativity": 6,
    "storytelling": 4
  }
}
```

---

# 💡 Future Improvements

* EXIF metadata analysis
* AI composition overlays
* Automatic crop suggestions
* AI-generated photo edits
* Photographer style classification
* Image history dashboard
* User authentication
* Save/share critiques

---

# 🧑‍💻 Author

Udit Dagar

GitHub:
[https://github.com/uditdagar](https://github.com/uditdagar)
