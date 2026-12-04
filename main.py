
from pathlib import Path
import random
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
WORDS_FILE = BASE_DIR / "words.txt"
COMMON_FILE = BASE_DIR / "common_words.txt"

app = FastAPI(title="Word Hunt")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

dictionary = set()
common_words = []
current_puzzle = None


def load_words(path):
    if not path.exists():
        return set()

    with open(path, "r", encoding="utf-8") as file:
        return {
            line.strip().lower()
            for line in file
            if line.strip().isalpha()
        }


dictionary = load_words(WORDS_FILE)
common_words = sorted(load_words(COMMON_FILE) & dictionary)


class GenerateRequest(BaseModel):
    word_count: int = Field(default=3, ge=1, le=5)


class CheckRequest(BaseModel):
    board: list[list[str]]
    path: list[int]


class SolveRequest(BaseModel):
    board: list[list[str]]


def neighbours(index):
    row, col = divmod(index, 4)
    result = []

    for r in range(max(0, row - 1), min(4, row + 2)):
        for c in range(max(0, col - 1), min(4, col + 2)):
            other = r * 4 + c
            if other != index:
                result.append(other)

    return result


def find_path(board, word):
    flat = [letter for row in board for letter in row]

    def search(index, position, used, path):
        if flat[index] != word[position]:
            return None

        path = path + [index]

        if position == len(word) - 1:
            return path

        used.add(index)

        for next_index in neighbours(index):
            if next_index not in used:
                result = search(
                    next_index, position + 1, used, path
                )
                if result:
                    return result

        used.remove(index)
        return None

    for start in range(16):
        result = search(start, 0, set(), [])
        if result:
            return result

    return None


def make_puzzle(count):
    if len(common_words) < count:
        raise HTTPException(
            status_code=500,
            detail="Not enough common words. Check common_words.txt and words.txt."
        )

    candidates = [
        word for word in common_words
        if 3 <= len(word) <= 8
    ]
    random.shuffle(candidates)

    for _ in range(500):
        board = [["" for _ in range(4)] for _ in range(4)]
        answers = []
        paths = {}

        for word in candidates:
            if len(answers) == count:
                break

            for _ in range(40):
                path = [random.randrange(16)]

                while len(path) < len(word):
                    choices = [
                        cell for cell in neighbours(path[-1])
                        if cell not in path
                        and (
                            board[cell // 4][cell % 4] == ""
                            or board[cell // 4][cell % 4] == word[len(path)]
                        )
                    ]

                    if not choices:
                        break

                    path.append(random.choice(choices))

                if len(path) != len(word):
                    continue

                compatible = all(
                    board[cell // 4][cell % 4] in ("", word[i])
                    for i, cell in enumerate(path)
                )

                if not compatible:
                    continue

                for i, cell in enumerate(path):
                    board[cell // 4][cell % 4] = word[i]

                answers.append(word)
                paths[word] = path
                break

        if len(answers) == count:
            for r in range(4):
                for c in range(4):
                    if board[r][c] == "":
                        board[r][c] = random.choice("abcdefghijklmnopqrstuvwxyz")

            return board, answers, paths

    raise HTTPException(
        status_code=500,
        detail="Could not create the requested board. Try a smaller word count."
    )


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "dictionary_words": len(dictionary),
        "common_words": len(common_words)
    }


@app.post("/api/generate")
def generate(request: GenerateRequest):
    global current_puzzle

    board, answers, paths = make_puzzle(request.word_count)

    current_puzzle = {
        "board": board,
        "answers": answers,
        "paths": paths
    }

    return {
        "board": board,
        "total_words": len(answers),
        "lengths": [len(word) for word in answers],
        "score": sum(len(word) for word in answers)
    }


@app.post("/api/check-word")
def check_word(request: CheckRequest):
    if current_puzzle is None:
        raise HTTPException(status_code=400, detail="Generate a board first.")

    if request.board != current_puzzle["board"]:
        raise HTTPException(status_code=400, detail="This is not the current board.")

    if not 3 <= len(request.path) <= 16:
        raise HTTPException(status_code=400, detail="Select at least three letters.")

    if len(set(request.path)) != len(request.path):
        raise HTTPException(status_code=400, detail="A cell cannot be reused.")

    if any(index < 0 or index >= 16 for index in request.path):
        raise HTTPException(status_code=400, detail="Invalid cell selected.")

    for first, second in zip(request.path, request.path[1:]):
        if second not in neighbours(first):
            raise HTTPException(status_code=400, detail="Choose neighbouring cells.")

    flat = [letter for row in current_puzzle["board"] for letter in row]
    word = "".join(flat[index] for index in request.path)

    valid = (
        word in current_puzzle["answers"]
        and request.path == current_puzzle["paths"][word]
    )

    return {
        "valid": valid,
        "word": word,
        "score": len(word) if valid else 0
    }


@app.post("/api/solve")
def solve_board(request: SolveRequest):
    if current_puzzle is None:
        raise HTTPException(status_code=400, detail="Generate a board first.")

    if request.board != current_puzzle["board"]:
        raise HTTPException(status_code=400, detail="This is not the current board.")

    words = [
        {"word": word, "score": len(word)}
        for word in current_puzzle["answers"]
    ]

    return {
        "words": words,
        "total_words": len(words),
        "score": sum(item["score"] for item in words)
    }
