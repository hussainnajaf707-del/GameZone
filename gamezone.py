from flask import Flask, render_template_string, request, jsonify
import random

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Game Zone - Tic Tac Toe</title>

    <style>
    background: #101827;
            color: white;
            font-family: Arial, sans-serif;
            text-align: center;
        }

        .container {
            max-width: 700px;
            margin: auto;
            padding: 30px 20px;
        }

        h1 {
            font-size: 48px;
            margin-bottom: 5px;
        }

        h2 {
            margin: 15px;
        }

        button {
            background: #2563eb;
            color: white;
            border: none;
            padding: 14px 25px;
            margin: 8px;
            border-radius: 8px;
            font-size: 17px;
            cursor: pointer;
        }

        button:hover {
            background: #1d4ed8;
        }

        .hidden {
            display: none;
        }

        .board {
            display: grid;
            grid-template-columns: repeat(3, 110px);
            gap: 10px;
            justify-content: center;
            margin: 25px auto;
        }

        .cell {
            width: 110px;
            height: 110px;
            background: #1e293b;
            border: 3px solid #38bdf8;
            border-radius: 12px;
            font-size: 55px;
            font-weight: bold;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
        }

        .cell:hover {
            background: #334155;
        }

        .score {
            font-size: 18px;
            margin: 15px;
        }

        .difficulty button {
            padding: 12px 20px;
        }

        .back {
            background: #475569;
        }

        .message {
            font-size: 22px;
            min-height: 30px;
            margin: 10px;
        }
    </style>
</head>

<body>

<div class="container">

    <!-- MAIN MENU -->
    <div id="menu">

        <h1>🎮 GAME ZONE 🎮</h1>
        <h2>Choose Game Mode</h2>

        <button onclick="computerMode()">🤖 Play vs Computer</button>
        <button onclick="friendMode()">👥 Play with Friend</button>

    </div>


    <!-- DIFFICULTY -->
    <div id="difficulty" class="hidden">

        <h1>🎮 GAME ZONE 🎮</h1>
        <h2>Choose Difficulty</h2>

        <button onclick="startComputer('easy')">🟢 Easy</button>
        <button onclick="startComputer('medium')">🟡 Medium</button>
        <button onclick="startComputer('hard')">🔴 Hard</button>

        <br>

        <button class="back" onclick="backToMenu()">🔙 Back</button>

    </div>


    <!-- GAME -->
    <div id="game" class="hidden">

        <h1>🎮 GAME ZONE 🎮</h1>

        <h2 id="modeTitle"></h2>

        <div class="message" id="message"></div>

        <div class="board">

            <div class="cell" onclick="move(0)"></div>
            <div class="cell" onclick="move(1)"></div>
            <div class="cell" onclick="move(2)"></div>

            <div class="cell" onclick="move(3)"></div>
            <div class="cell" onclick="move(4)"></div>
            <div class="cell" onclick="move(5)"></div>

            <div class="cell" onclick="move(6)"></div>
            <div class="cell" onclick="move(7)"></div>
            <div class="cell" onclick="move(8)"></div>

        </div>

        <button onclick="newGame()">🔄 New Game</button>

        <button class="back" onclick="backToMenu()">🔙 Main Menu</button>

        <div class="score">
            🏆 You/X Wins: <span id="xScore">0</span>
            &nbsp;&nbsp; | &nbsp;&nbsp;
            O Wins: <span id="oScore">0</span>
        </div>

    </div>

</div>


<script>

let board = ["","","","","","","","",""];

let currentPlayer = "X";

let mode = "";
let difficulty = "";

let xScore = 0;
let oScore = 0;

let gameOver = false;


function computerMode() {

    document.getElementById("menu").classList.add("hidden");

    document.getElementById("difficulty").classList.remove("hidden");
}


function friendMode() {

    mode = "friend";

    document.getElementById("menu").classList.add("hidden");

    document.getElementById("game").classList.remove("hidden");

    document.getElementById("modeTitle").innerText =
        "👥 Player X vs Player O";

    newGame();
}


function startComputer(level) {

    mode = "computer";
    difficulty = level;

    document.getElementById("difficulty").classList.add("hidden");

    document.getElementById("game").classList.remove("hidden");

    document.getElementById("modeTitle").innerText =
        "🤖 You vs Computer - " +
        level.toUpperCase();

    newGame();
}


function backToMenu() {

    document.getElementById("game").classList.add("hidden");

    document.getElementById("difficulty").classList.add("hidden");

    document.getElementById("menu").classList.remove("hidden");

    board = ["","","","","","","","",""];

    gameOver = false;
}


function newGame() {

    board = ["","","","","","","","",""];

    currentPlayer = "X";

    gameOver = false;

    document.getElementById("message").innerText =
        mode === "friend"
        ? "Player X's Turn"
        : "Your Turn (X)";

    updateBoard();
}


function updateBoard() {

    let cells = document.querySelectorAll(".cell");

    cells.forEach((cell, index) => {

        cell.innerText = board[index];

    });

}


function move(index) {

    if (gameOver) return;

    if (board[index] !== "") return;


    if (mode === "computer" && currentPlayer !== "X") {
        return;
    }


    board[index] = currentPlayer;

    updateBoard();

    if (checkGame()) return;


    if (mode === "friend") {

        currentPlayer = currentPlayer === "X" ? "O" : "X";

        document.getElementById("message").innerText =
            "Player " + currentPlayer + "'s Turn";

    }

    else {

        currentPlayer = "O";

        document.getElementById("message").innerText =
            "Computer is thinking...";

        setTimeout(computerMove, 500);
    }
}


function computerMove() {

    if (gameOver) return;


    let moveIndex;


    if (difficulty === "easy") {

        moveIndex = randomMove();

    }

    else if (difficulty === "medium") {

        if (Math.random() < 0.5) {
            moveIndex = winningMove("O");
        }

        if (moveIndex === undefined) {
            moveIndex = randomMove();
        }
    }

    else {

        moveIndex = bestMove();

    }


    if (moveIndex === undefined) {
        moveIndex = randomMove();
    }


    board[moveIndex] = "O";

    currentPlayer = "O";

    updateBoard();

    if (checkGame()) return;

    currentPlayer = "X";

    document.getElementById("message").innerText =
        "Your Turn (X)";
}


function randomMove() {

    let empty = [];

    for (let i = 0; i < 9; i++) {

        if (board[i] === "") {
            empty.push(i);
        }

    }

    if (empty.length === 0) return undefined;

    return empty[Math.floor(Math.random() * empty.length)];
}


function winningMove(player) {

    for (let i = 0; i < 9; i++) {

        if (board[i] === "") {

            board[i] = player;

            if (winner(player)) {

                board[i] = "";

                return i;
            }

            board[i] = "";
        }
    }

    return undefined;
}


function bestMove() {

    let win = winningMove("O");

    if (win !== undefined) return win;


    let block = winningMove("X");

    if (block !== undefined) return block;


    if (board[4] === "") return 4;


    let corners = [0,2,6,8];

    let availableCorners =
        corners.filter(i => board[i] === "");

    if (availableCorners.length > 0) {

        return availableCorners[
            Math.floor(Math.random() * availableCorners.length)
        ];
    }


    return randomMove();
}


function winner(player) {

    const wins = [

        [0,1,2],
        [3,4,5],
        [6,7,8],

        [0,3,6],
        [1,4,7],
        [2,5,8],

        [0,4,8],
        [2,4,6]

    ];


    return wins.some(combo =>

        combo.every(index => board[index] === player)

    );
}


function checkGame() {

    if (winner(currentPlayer)) {

        gameOver = true;

        if (currentPlayer === "X") {

            xScore++;

            document.getElementById("message").innerText =
                "🎉 You Win!";

        }

        else {

            oScore++;

            document.getElementById("message").innerText =
                mode === "computer"
                ? "🤖 Computer Wins!"
                : "🎉 Player O Wins!";
        }


        updateScore();

        return true;
    }


    if (!board.includes("")) {

        gameOver = true;

        document.getElementById("message").innerText =
            "🤝 It's a Draw!";

        return true;
    }


    return false;
}


function updateScore() {

    document.getElementById("xScore").innerText = xScore;

    document.getElementById("oScore").innerText = oScore;
}

</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
