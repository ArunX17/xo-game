import socket

class Board:
    def __init__(self, n):
        self.n = n
        self.grid = [[" " for _ in range(n)] for _ in range(n)]
        self.turn = "X"

    def show(self):
        print(f"\nPlayer {self.turn}'s turn:")
        for i in range(self.n):
            print(" " + " | ".join(self.grid[i]))
            if i < self.n - 1:
                print("---+" * (self.n - 1) + "---")
        print()

    def place(self, r, c):
        if self.grid[r][c] == " ":
            self.grid[r][c] = self.turn
            return True
        return False

    def check_win(self):
        n = self.n
        s = self.turn
        for row in self.grid:
            if all(x == s for x in row):
                return True
        for c in range(n):
            if all(self.grid[r][c] == s for r in range(n)):
                return True
        if all(self.grid[i][i] == s for i in range(n)):
            return True
        if all(self.grid[i][n - 1 - i] == s for i in range(n)):
            return True
        return False

    def draw(self):
        return all(self.grid[r][c] != " " for r in range(self.n) for c in range(self.n))

    def change_turn(self):
        self.turn = "O" if self.turn == "X" else "X"

    def to_text(self):
        rows = [",".join(r) for r in self.grid]
        rows.append(self.turn)
        return "\n".join(rows)

    def from_text(self, data):
        rows = data.strip().split("\n")
        self.grid = [r.split(",") for r in rows[:-1]]
        self.turn = rows[-1]


class Player1:
    def __init__(self, mark="X"):
        self.mark = mark

    def choose(self, n):
        while True:
            try:
                r, c = map(int, input(f"Player 1 ({self.mark}) enter row col (1-{n}): ").split())
                if 1 <= r <= n and 1 <= c <= n:
                    return r - 1, c - 1
            except:
                pass


class Player2:
    def __init__(self, mark="O"):
        self.mark = mark

    def choose(self, n):
        while True:
            try:
                r, c = map(int, input(f"Player 2 ({self.mark}) enter row col (1-{n}): ").split())
                if 1 <= r <= n and 1 <= c <= n:
                    return r - 1, c - 1
            except:
                pass


host, port = "localhost", 2870
n = int(input("Enter board size: "))
board = Board(n)
p1, p2 = Player1(), Player2()

server = socket.socket()
server.bind((host, port))
server.listen()
conn, addr = server.accept()

while True:
    conn.send(board.to_text().encode())

    if board.turn == "O":
        data = conn.recv(4096).decode()
        if not data:
            break
        board.from_text(data)
        board.show()

        if board.check_win():
            print("Player O wins!")
            break
        if board.draw():
            print("Draw!")
            break

        board.change_turn()

    if board.turn == "X":
        board.show()
        while True:
            r, c = p1.choose(n)
            if board.place(r, c):
                break
            print("Invalid move!")

        if board.check_win():
            board.show()
            print("Player X wins!")
            conn.send(board.to_text().encode())
            break
        if board.draw():
            board.show()
            print("Draw!")
            conn.send(board.to_text().encode())
            break

        board.change_turn()

conn.close()
server.close()
