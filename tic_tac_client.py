import socket

host = input("Server IP: ")
port = 2870

client = socket.socket()
client.connect((host, port))

while True:
    data = client.recv(4096).decode()
    rows = data.strip().split("\n")
    board = rows[:-1]
    design = [r.split(",") for r in board]
    turn = rows[-1]
    n = len(board)

    print(f"\nPlayer {turn}'s turn:")
    for i in range(n):
        print(" " + " | ".join(design[i]))
        if i < n - 1:
            print("---+" * (n - 1) + "---")

    if turn == "O":
        while True:
            try:
                r, c = map(int, input(f"Player 2 (O) enter row col (1-{n}): ").split())
                if 1 <= r <= n and 1 <= c <= n:
                    if design[r - 1][c - 1] == " ":
                        design[r - 1][c - 1] = "O"
                        break
            except:
                pass
            print("Invalid move!")

        client.send(("\n".join([",".join(row) for row in design]) + "\nX").encode())

client.close()
