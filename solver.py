"""Core logic: dictionary loading, DFS solver, scoring, path validation, board generation."""
import os
import random

SIZE = 4
CELLS = SIZE * SIZE
# Letters repeated roughly by how common they are in English, so boards are playable.
LETTER_POOL = "EEEEEEEEEEEEAAAAAAAAAIIIIIIIIIOOOOOOOONNNNNNRRRRRRTTTTTTLLLLSSSSUUUUDDDDGGGBBCCMMPPFFHHVVWWYYKJXZ"


def load_dictionary(path):
    """Returns (words, prefixes). `prefixes` holds every proper start of every word,
    so the DFS can stop early when no word begins with the current letters."""
    words, prefixes = set(), set()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                w = line.strip().upper()
                if w.isascii() and w.isalpha() and 3 <= len(w) <= CELLS:
                    words.add(w)
                    for i in range(1, len(w)):
                        prefixes.add(w[:i])
    return words, prefixes


def build_neighbours():
    """For each cell index 0..15, list the (up to 8) adjacent cell indexes."""
    table = []
    for i in range(CELLS):
        row, col = divmod(i, SIZE)
        near = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                r, c = row + dr, col + dc
                if (dr or dc) and 0 <= r < SIZE and 0 <= c < SIZE:
                    near.append(r * SIZE + c)
        table.append(near)
    return table


NEIGHBOURS = build_neighbours()


def score_word(word):
    """Boggle-style scoring: longer words are worth much more."""
    n = len(word)
    if n < 3:
        return 0
    return {3: 1, 4: 1, 5: 2, 6: 3, 7: 5}.get(n, 11)


def find_all_words(board, words, prefixes):
    """DFS + backtracking. Returns {word: path_of_cell_indexes}."""
    found = {}
    visited = [False] * CELLS

    def dfs(cell, current, path):
        visited[cell] = True              # choose
        path.append(cell)
        current += board[cell]
        if current in words and current not in found:
            found[current] = list(path)
        if current in prefixes:           # prune: only go deeper if some word starts this way
            for nxt in NEIGHBOURS[cell]:
                if not visited[nxt]:
                    dfs(nxt, current, path)
        visited[cell] = False             # un-choose (backtrack)
        path.pop()

    for start in range(CELLS):
        dfs(start, "", [])
    return found


def check_path(board, path, words):
    """Validates a player's path. Returns (ok, word, message)."""
    if not isinstance(path, list) or not all(isinstance(i, int) and 0 <= i < CELLS for i in path):
        return False, "", "Path must be a list of cell numbers 0-15."
    if len(path) < 3:
        return False, "", "Words need at least 3 letters."
    if len(set(path)) != len(path):
        return False, "", "A cell cannot be used twice in one word."
    for a, b in zip(path, path[1:]):
        if b not in NEIGHBOURS[a]:
            return False, "", "Letters must be neighbouring cells."
    word = "".join(board[i] for i in path)
    if word not in words:
        return False, word, f"{word} is not in the dictionary."
    return True, word, "Valid word!"


def word_pool(words):
    """Medium-length real words (4-6 letters) used to seed boards."""
    return sorted(w for w in words if 4 <= len(w) <= 6)


def place_word(board, word):
    """Hides `word` on the board along a random connected path of neighbouring cells.
    A cell may already hold the same letter (crossing words). Returns True if placed."""
    def walk(path):
        k = len(path)
        if k == len(word):
            return path
        options = list(range(CELLS)) if k == 0 else list(NEIGHBOURS[path[-1]])
        random.shuffle(options)
        for cell in options:
            if cell not in path and board[cell] in ("", word[k]):
                result = walk(path + [cell])
                if result:
                    return result
        return None

    path = walk([])
    if path:
        for cell, letter in zip(path, word):
            board[cell] = letter
    return path is not None


def random_board(pool=None, plants=3):
    """Board built from real dictionary words: hide a few words, fill the rest randomly.
    Without a pool (empty dictionary) it is just random letters."""
    board = [""] * CELLS
    if pool:
        placed, tries = 0, 0
        while placed < plants and tries < 30:
            tries += 1
            if place_word(board, random.choice(pool)):
                placed += 1
    return "".join(c or random.choice(LETTER_POOL) for c in board)


def generate_board(min_words, words, prefixes, max_attempts=3000, pool=None):
    """Keeps making word-seeded boards until one has >= min_words valid words."""
    for attempt in range(1, max_attempts + 1):
        board = random_board(pool)
        found = find_all_words(board, words, prefixes)
        if len(found) >= min_words:
            return board, found, attempt
    return None, None, max_attempts
