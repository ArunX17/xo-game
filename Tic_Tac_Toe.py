class Board:
    def __init__(self, n):
        self.n = n
        self.grid = [[" " for _ in range(n)] for _ in range(n)]

    def show(self):
        for i in range(self.n):
            row = []
            for j in range(self.n):
                cell = self.grid[i][j]
                row.append(cell if cell != 0 else " ")
            print(" | ".join(row))
            if i < self.n - 1:
                print("--+" * (self.n - 1) + "--")
        print()

    def place(self, r, c, mark):
        if self.grid[r][c] == " ":
            self.grid[r][c] = mark
            return True
        else:
            print("Cell already taken!")
            return False

    def check_win(self, mark):
        n = self.n
        for row in self.grid:
            if all(x == mark for x in row):
                return True
        for c in range(n):
            if all(self.grid[r][c] == mark for r in range(n)):
                return True
        if all(self.grid[i][i] == mark for i in range(n)): return True
        if all(self.grid[i][n - 1 - i] == mark for i in range(n)): return True
        return False

    def draw(self):
        return all(self.grid[r][c] != " " for r in range(self.n) for c in range(self.n))


class Player1:
    def __init__(self, mark="X"):
        self.mark = mark

    def choose(self, n):
        while True:
            try:
                r, c = map(int, input(f"Player 1 ({self.mark}) enter row and col (1-{n}): ").split())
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
                r, c = map(int, input(f"Player 2 ({self.mark}) enter row and col (1-{n}): ").split())
                if 1 <= r <= n and 1 <= c <= n:
                    return r - 1, c - 1
            except:
                pass


n = int(input("Enter the board size: "))
b = Board(n)
p1, p2 = Player1(), Player2()

b.show()
for turn in range(1, n*n + 1):
    current = p1 if turn % 2 else p2
    r, c = current.choose(n)

    if not b.place(r, c, current.mark):
        continue

    b.show()

    if b.check_win(current.mark):
        print(f"{'Player 1' if turn % 2 else 'Player 2'} wins!")
        break

    if b.draw():
        print("Draw")
        break
