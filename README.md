
# Travel Planner Chatbot – Mini Project

A simple, fully runnable Flask + HTML/CSS/JavaScript mini chatbot based on the project description:

> Generate a day-wise itinerary from destination, budget, interests and number of days. Show estimated costs and allow text/PDF-ready output.

## Features
- Responsive chatbot-style frontend
- Destination, number of days, budget and interests form
- Day-wise itinerary generation
- Estimated daily and total cost
- Interest-based planning
- Download itinerary as TXT
- Save as PDF using the browser print dialog
- No API key required
- Works with common Indian destinations and has a generic fallback for other destinations

## Folder structure

```text
Travel_Planner_Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── app.js
```

## How to run in VS Code

### 1. Extract the ZIP
Extract the project to a normal folder, for example:

```text
D:\Travel_Planner_Chatbot
```

### 2. Open the folder in VS Code

Open the extracted `Travel_Planner_Chatbot` folder.

### 3. Create a virtual environment

In the VS Code terminal:

```bash
python -m venv venv
```

### 4. Activate it

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use:

```cmd
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run

```bash
python app.py
```

You should see Flask running on:

```text
http://127.0.0.1:5000
```

Open that address in Chrome.

## Demo input

Destination:
`Goa`

Days:
`3`

Budget:
`15000`

Interests:
`beaches, food, history`

Click **Generate My Itinerary**.

## PDF

Click **Save as PDF**. The browser print window will open. Select **Save as PDF**.

## Important project note

This is a mini-project prototype. The estimated costs are generated from a simple local planning algorithm, not live hotel/flight prices.

For a stronger final-year version, the backend can later be connected to:
- Weather API
- Maps/distance API
- Hotel/flight APIs
- Database for saved trips
- Login/signup
- LLM API for more natural chatbot conversations
