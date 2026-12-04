
const boardElement = document.getElementById("board");

let currentBoard = [];
let selectedCells = [];
let foundWords = new Set();
let playerScore = 0;
let gameStarted = false;

async function callApi(url, body = {}) {
    const response = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.detail || "Something went wrong");
    }

    return data;
}

function showMessage(message) {
    const element = document.getElementById("message");
    if (element) element.textContent = message;
}

function createBoard() {
    if (!boardElement) return;

    boardElement.innerHTML = "";

    for (let row = 0; row < 4; row++) {
        for (let col = 0; col < 4; col++) {
            const index = row * 4 + col;
            const cell = document.createElement("button");

            cell.className = "cell";
            cell.type = "button";
            cell.dataset.index = index;
            cell.textContent = currentBoard[row]?.[col] || "";
            cell.onclick = () => selectCell(index);

            boardElement.appendChild(cell);
        }
    }
}

function areNeighbours(a, b) {
    const rowA = Math.floor(a / 4);
    const colA = a % 4;
    const rowB = Math.floor(b / 4);
    const colB = b % 4;

    return Math.abs(rowA - rowB) <= 1 &&
           Math.abs(colA - colB) <= 1 &&
           a !== b;
}

function selectCell(index) {
    if (!gameStarted) {
        showMessage("Click Start Game first.");
        return;
    }

    if (selectedCells.includes(index)) return;

    if (
        selectedCells.length > 0 &&
        !areNeighbours(selectedCells[selectedCells.length - 1], index)
    ) {
        showMessage("Select a neighbouring letter.");
        return;
    }

    selectedCells.push(index);
    updateSelectedWord();
}

function updateSelectedWord() {
    const word = selectedCells.map(index => {
        return currentBoard[Math.floor(index / 4)][index % 4];
    }).join("");

    const element = document.getElementById("selectedWord");
    if (element) element.textContent = word.toUpperCase();

    document.querySelectorAll(".cell").forEach(cell => {
        cell.classList.toggle(
            "selected",
            selectedCells.includes(Number(cell.dataset.index))
        );
    });
}

function clearSelection() {
    selectedCells = [];
    updateSelectedWord();
}

function updatePlayerResults() {
    const score = document.getElementById("playerScore");
    const count = document.getElementById("playerWordCount");
    const words = document.getElementById("playerWords");
    const progress = document.getElementById("progress");

    if (score) score.textContent = playerScore;
    if (count) count.textContent = foundWords.size;

    if (words) {
        words.innerHTML = "";
        foundWords.forEach(word => {
            const item = document.createElement("li");
            item.textContent = word.toUpperCase();
            words.appendChild(item);
        });
    }

    if (progress) {
        progress.textContent = `${foundWords.size} words found`;
    }
}

function resetGameState() {
    selectedCells = [];
    foundWords.clear();
    playerScore = 0;
    gameStarted = false;

    updatePlayerResults();

    const selected = document.getElementById("selectedWord");
    if (selected) selected.textContent = "";

    document.querySelectorAll(".cell").forEach(cell => {
        cell.classList.remove("selected", "found-path");
    });
}

function showNewBoard(data) {
    currentBoard = data.board;
    resetGameState();
    createBoard();

    const count = document.getElementById("wordCount");
    if (count) count.textContent = data.total_words;

    const lengths = document.getElementById("hints");
    if (lengths) {
        lengths.textContent = `Hidden words: ${data.lengths.join(", ")} letters`;
    }

    showMessage("Board generated. Click Start Game!");
}

async function generateBoard() {
    try {
        const selector = document.getElementById("minimum");
        const count = selector ? Number(selector.value) : 3;

        showMessage("Generating board...");

        const data = await callApi("/api/generate", {
            word_count: count
        });

        showNewBoard(data);
    } catch (error) {
        showMessage(error.message);
        console.error(error);
    }
}

function startGame() {
    if (!currentBoard.length) {
        showMessage("Generate a board first.");
        return;
    }

    resetGameState();
    gameStarted = true;
    showMessage("Game started! Find the hidden words.");
}

async function submitWord() {
    if (!gameStarted) {
        showMessage("Start the game first.");
        return;
    }

    if (!selectedCells.length) {
        showMessage("Select some letters first.");
        return;
    }

    try {
        const data = await callApi("/api/check-word", {
            board: currentBoard,
            path: selectedCells
        });

        if (data.valid) {
            if (!foundWords.has(data.word)) {
                foundWords.add(data.word);
                playerScore += data.score;
            }

            showMessage(`Correct! ${data.word.toUpperCase()}`);
            updatePlayerResults();

            if (foundWords.size >= data.total_words && data.total_words) {
                finishGame();
            }
        } else {
            showMessage("Not a hidden word. Try again!");
        }

        clearSelection();
    } catch (error) {
        showMessage(error.message);
        console.error(error);
    }
}

function finishGame() {
    gameStarted = false;
    showMessage("Congratulations! You found all the hidden words!");
}

async function solveBoard() {
    if (!currentBoard.length) {
        showMessage("Generate a board first.");
        return;
    }

    try {
        const data = await callApi("/api/solve", {
            board: currentBoard
        });

        const wordList = document.getElementById("wordList");
        const count = document.getElementById("wordCount");
        const score = document.getElementById("score");

        if (count) count.textContent = data.total_words;
        if (score) score.textContent = data.score;

        if (wordList) {
            wordList.innerHTML = "";

            data.words.forEach(item => {
                const li = document.createElement("li");
                li.textContent = `${item.word.toUpperCase()} — ${item.score} points`;
                wordList.appendChild(li);
            });
        }

        showMessage(`Found ${data.total_words} hidden words.`);
    } catch (error) {
        showMessage(error.message);
        console.error(error);
    }
}

createBoard();
updatePlayerResults();
