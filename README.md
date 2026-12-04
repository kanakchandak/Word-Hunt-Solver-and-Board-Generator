# 🔤 Word Hunt – Solver and Board Generator

An interactive word-search game that generates a 4×4 letter board with hidden words, allows users to find words by selecting adjacent letters, and provides an automatic solver to reveal the hidden answers.

## 📌 Project Overview

**Word Hunt – Solver and Board Generator** is a web-based application developed using Python, FastAPI, HTML, CSS, and JavaScript.

The application generates a letter grid containing a controlled number of hidden words. Players can select neighbouring letters to form words, submit their selections, and earn points for valid answers.

The application also provides an automatic solver that displays the hidden words in the currently generated puzzle.

## 🎯 Problem Statement

Finding words in a letter grid can be an engaging way to improve vocabulary and pattern recognition. However, manually creating valid word-search puzzles and checking answers can be time-consuming.

This project aims to automate puzzle generation and word validation while providing an interactive interface for users to play and explore the generated puzzles.

## ✨ Key Features

- **4×4 Letter Board:** Generates an interactive board containing 16 letters.
- **Controlled Word Generation:** Allows the user to generate a puzzle with 1–5 hidden words.
- **Dictionary-Based Words:** Uses word-list files to select valid words.
- **Adjacent Letter Selection:** Players can select neighbouring cells to form words.
- **Word Validation:** Checks whether the selected letter path forms a valid hidden word.
- **Scoring System:** Awards points based on the length of correctly identified words.
- **Automatic Solver:** Reveals the hidden words belonging to the current puzzle.
- **Game Progress:** Tracks the number of words found and the player's score.
- **Interactive Interface:** Provides a simple frontend for generating and playing puzzles.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming and puzzle logic |
| FastAPI | Creating backend API endpoints |
| HTML5 | Structuring the web application |
| CSS3 | Styling and designing the interface |
| JavaScript | Handling user interactions and frontend logic |
| JSON | Exchanging data between frontend and backend |
| Uvicorn | Running the FastAPI application |
| Git and GitHub | Version control and source-code hosting |

## 📂 Project Structure

```text
Word-Hunt-Solver-and-Board-Generator/
│
├── main.py
│
├── words.txt
├── common_words.txt
│
├── requirements.txt
│
├── static/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Contains the FastAPI application, puzzle generation, word placement, and validation logic. |
| `words.txt` | Contains the main dictionary of valid words. |
| `common_words.txt` | Contains a smaller collection of commonly used words for puzzle generation. |
| `requirements.txt` | Lists the Python dependencies required to run the application. |
| `static/index.html` | Defines the structure and elements of the application. |
| `static/style.css` | Handles the visual appearance and layout. |
| `static/script.js` | Handles board interaction, API requests, word selection, and score updates. |

## ⚙️ How the Application Works

### 1. Board Generation

The user selects the desired number of hidden words and clicks **Generate Board**.

The backend:
- Loads the available word lists.
- Selects valid candidate words.
- Places the selected words along connected neighbouring cells.
- Fills the remaining empty cells with random letters.
- Stores the generated board and its hidden answer list.

### 2. Starting the Game

The user clicks **Start Game** to begin playing with the already-generated board.

The application does not need to generate a new board when the game starts.

### 3. Selecting Words

The player selects letters from neighbouring cells to form a word.

The selection logic checks that:
- The next cell is adjacent to the previous cell.
- A cell is not selected more than once in the same word.
- The selected letters form a valid path.

### 4. Word Validation

When the player submits a word, JavaScript sends the selected board and cell path to the FastAPI backend.

The backend checks whether the selected path forms one of the hidden answers for that puzzle.

### 5. Scoring

Correctly identified words are added to the player's found-word list, and points are awarded according to the word's length.

### 6. Automatic Solver

The user can click **Find Words** to reveal the hidden answers for the current board.

The solver uses the answer list associated with that generated puzzle rather than displaying every possible dictionary match.

## 🔗 Backend API Endpoints

The FastAPI backend provides the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Loads the main application. |
| GET | `/api/health` | Checks application and dictionary status. |
| POST | `/api/generate` | Generates a new word-search puzzle. |
| POST | `/api/check-word` | Validates a selected word path. |
| POST | `/api/solve` | Returns the hidden answers for the current puzzle. |

Interactive API documentation is available through FastAPI Swagger UI at:

`http://127.0.0.1:8000/docs`

## 🚀 Installation and Setup

### Prerequisites

- Python 3.10 or later
- A code editor such as Visual Studio Code
- A web browser

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Word-Hunt-Solver-and-Board-Generator
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python -m uvicorn main:app --reload
```

### Step 7: Open the Application

Visit:

`http://127.0.0.1:8000/`

To access API documentation:

`http://127.0.0.1:8000/docs`

## 🧪 Testing

The application should be tested for:

- Successful generation of a 4×4 board.
- Generation of the requested number of hidden words.
- Correct reuse of the generated board when starting the game.
- Valid and invalid word submissions.
- Prevention of repeated cells in a selected path.
- Correct score updates.
- Accurate automatic solver results.
- Successful communication between the frontend and backend.

## 🌐 Deployment

The application is designed to be deployed on a cloud hosting platform that supports Python and FastAPI.

The deployment process will involve:
1. Hosting the project source code in a GitHub repository.
2. Configuring the Python dependencies.
3. Setting the application start command.
4. Deploying the FastAPI application.
5. Testing the frontend and backend through the public application URL.

**Live Application:** To be added after deployment.

## 🔮 Future Improvements

- Different board sizes and difficulty levels.
- A leaderboard and player profiles.
- More advanced scoring and game modes.
- Improved puzzle-generation strategies.
- Multiplayer gameplay.
- Additional word categories and vocabulary levels.

## 👩‍💻 Project Information

**Project Name:** Word Hunt – Solver and Board Generator

**Project Type:** Web Application / Word Puzzle Game

**Backend:** Python and FastAPI

**Frontend:** HTML, CSS and JavaScript

**Purpose:** To generate interactive word-search puzzles, validate player selections, and automatically reveal hidden words.

---

*Developed as a learning project to explore backend development, frontend integration, API communication, and algorithmic problem-solving.*
