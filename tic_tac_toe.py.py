# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox
import random
import os

try:
    import winsound
    SOUND = True
except:
    SOUND = False

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe - Sakshi")
        try:
            self.root.state('zoomed')
        except:
            w = self.root.winfo_screenwidth()
            h = self.root.winfo_screenheight()
            self.root.geometry(f"{w}x{h}+0+0")
        self.root.bind("<F11>", lambda e: self.root.attributes("-fullscreen", True))
        self.root.bind("<Escape>", lambda e: self.root.attributes("-fullscreen", False))
        self.root.resizable(True, True)

        self.theme = "light"
        self.colors = {
            "light": {"bg": "#F5F5DC", "board": "#FFFFFF", "text": "#8B4513", "btn1": "#D2B48C", "btn2": "#A0522D", "btn_inactive": "#E8DCC3"},
            "dark": {"bg": "#3E2723", "board": "#5D4037", "text": "#F5F5DC", "btn1": "#8D6E63", "btn2": "#A1887F", "btn_inactive": "#6D4C41"}
        }

        self.current_player = "X"
        self.board = [""] * 9
        self.mode = "2P"
        self.ai_level = "Easy"
        self.scores = {"X": 0, "O": 0, "Draw": 0}
        self.winning_combo = None
        self.confetti_running = False
        self.player1 = "Player 1"
        self.player2 = "Player 2"
        self.leaderboard_file = "scores.txt"
        self.load_scores()

        self.welcome_frame = tk.Frame(root)
        self.game_frame = tk.Frame(root)
        self.create_welcome()
        self.create_game()
        self.apply_theme()

    def play_click(self):
        if not SOUND: return
        try: winsound.Beep(600, 50)
        except: pass
    def play_draw_sound(self):
        if not SOUND: return
        try: winsound.Beep(400, 200)
        except: pass

    def apply_theme(self):
        c = self.colors[self.theme]
        self.root.configure(bg=c["bg"])
        self.welcome_frame.configure(bg=c["bg"])
        self.game_frame.configure(bg=c["bg"])

    def toggle_theme(self):
        self.theme = "dark" if self.theme == "light" else "light"
        self.apply_theme()
        self.create_welcome()
        self.create_game()
        if not self.game_frame.winfo_ismapped():
            self.welcome_frame.pack(fill="both", expand=True)

    def load_scores(self):
        if os.path.exists(self.leaderboard_file):
            try:
                with open(self.leaderboard_file, "r") as f:
                    lines = f.readlines()
                    if len(lines) >= 3:
                        self.scores["X"] = int(lines[0])
                        self.scores["O"] = int(lines[1])
                        self.scores["Draw"] = int(lines[2])
            except: pass

    def save_scores(self):
        with open(self.leaderboard_file, "w") as f:
            f.write(str(self.scores["X"]) + "\n")
            f.write(str(self.scores["O"]) + "\n")
            f.write(str(self.scores["Draw"]) + "\n")

    def create_welcome(self):
        for widget in self.welcome_frame.winfo_children():
            widget.destroy()
        c = self.colors[self.theme]
        center = tk.Frame(self.welcome_frame, bg=c["bg"])
        center.place(relx=0.5, rely=0.45, anchor="center")
        tk.Label(center, text="WELCOME", font=("Arial", 22, "bold"), bg=c["bg"], fg=c["text"]).pack(pady=(0,5))
        tk.Label(center, text="TIC-TAC-TOE", font=("Arial", 55, "bold"), bg=c["bg"], fg=c["btn2"]).pack()
        tk.Label(center, text="Play Smart, Win Big", font=("Arial", 16, "italic"), bg=c["bg"], fg=c["text"]).pack(pady=5)
        tk.Label(center, text="Player 1 Name:", font=("Arial", 14, "bold"), bg=c["bg"], fg=c["text"]).pack(pady=(25,5))
        self.p1_entry = tk.Entry(center, font=("Arial", 18), width=22, justify="center")
        self.p1_entry.insert(0, "")
        self.p1_entry.pack(ipady=8)
        tk.Label(center, text="Player 2 Name:", font=("Arial", 14, "bold"), bg=c["bg"], fg=c["text"]).pack(pady=(12,5))
        self.p2_entry = tk.Entry(center, font=("Arial", 18), width=22, justify="center")
        self.p2_entry.insert(0, "")
        self.p2_entry.pack(ipady=8)
        tk.Button(center, text="START GAME", font=("Arial", 20, "bold"), bg=c["btn2"], fg="white", width=20, command=self.start_game).pack(pady=30, ipady=10)
        tk.Button(center, text="Change Theme", font=("Arial", 12), command=self.toggle_theme).pack()
        tk.Label(self.welcome_frame, text="Say Hi to Bunny!  |  F11 = Fullscreen  |  Esc = Exit", font=("Arial", 11, "italic"), bg=c["bg"], fg=c["text"]).place(relx=0.5, rely=0.95, anchor="center")
        self.bunny_canvas = tk.Canvas(self.welcome_frame, width=220, height=220, bg=c["bg"], highlightthickness=0)
        self.bunny_canvas.place(relx=0.02, rely=0.98, anchor="sw")
        self.draw_bunny(self.bunny_canvas, mood="happy", size="big")
        self.animate_bunny()
        self.welcome_frame.pack(fill="both", expand=True)

    # ---------- BUNNY - HAPPY / SAD / POKER ----------
    def draw_bunny(self, canvas, mood="happy", size="big"):
        canvas.delete("all")
        if mood == "sad":
            canvas.create_oval(40, 20, 70, 80, fill="#FFFFFF", outline="#8B4513", width=3)
            canvas.create_oval(140, 20, 170, 80, fill="#FFFFFF", outline="#8B4513", width=3)
        else:
            canvas.create_oval(60, 5, 90, 70, fill="#FFFFFF", outline="#8B4513", width=3)
            canvas.create_oval(130, 5, 160, 70, fill="#FFFFFF", outline="#8B4513", width=3)
        canvas.create_oval(70, 18, 82, 58, fill="#FFC0CB", outline="")
        canvas.create_oval(138, 18, 150, 58, fill="#FFC0CB", outline="")
        canvas.create_oval(40, 60, 180, 180, fill="#FFFFFF", outline="#8B4513", width=3)

        if mood == "happy":
            canvas.create_oval(48, 130, 75, 150, fill="#FFD6D6", outline="")
            canvas.create_oval(145, 130, 172, 150, fill="#FFD6D6", outline="")
            canvas.create_oval(80, 95, 98, 113, fill="black", tags="eye")
            canvas.create_oval(122, 95, 140, 113, fill="black", tags="eye")
            canvas.create_oval(92, 96, 97, 101, fill="white", tags="eye")
            canvas.create_oval(134, 96, 139, 101, fill="white", tags="eye")
            canvas.create_polygon(102, 125, 118, 125, 110, 135, fill="#FF69B4", outline="")
            canvas.create_arc(88, 135, 110, 155, start=180, extent=90, outline="#8B4513", width=2)
            canvas.create_arc(110, 135, 132, 155, start=270, extent=90, outline="#8B4513", width=2)
        elif mood == "sad":
            canvas.create_oval(48, 130, 75, 150, fill="#D3D3D3", outline="")
            canvas.create_oval(145, 130, 172, 150, fill="#D3D3D3", outline="")
            canvas.create_oval(80, 100, 98, 118, fill="black", tags="eye")
            canvas.create_oval(122, 100, 140, 118, fill="black", tags="eye")
            canvas.create_oval(84, 118, 92, 132, fill="#87CEEB", outline="")
            canvas.create_oval(128, 118, 136, 132, fill="#87CEEB", outline="")
            canvas.create_arc(88, 145, 132, 165, start=0, extent=180, outline="#8B4513", width=2)
        else: 
            canvas.create_oval(48, 130, 75, 150, fill="#F5F5DC", outline="")
            canvas.create_oval(145, 130, 172, 150, fill="#F5F5DC", outline="")
            canvas.create_oval(82, 98, 96, 112, fill="black", tags="eye")
            canvas.create_oval(124, 98, 138, 112, fill="black", tags="eye")
            canvas.create_polygon(103, 126, 117, 126, 110, 133, fill="#FF69B4", outline="")
            canvas.create_line(85, 148, 135, 148, fill="#8B4513", width=3)

        canvas.create_oval(75, 175, 145, 210, fill="#FFF0F5", outline="#8B4513", width=2)
        canvas.create_text(110, 195, text="Bunny", font=("Arial", 10, "bold"), fill="#8B4513")

    def animate_bunny(self):
        def blink():
            if not self.welcome_frame.winfo_exists(): return
            try:
                self.bunny_canvas.itemconfig("eye", state="hidden")
                self.bunny_canvas.after(150, lambda: self.bunny_canvas.itemconfig("eye", state="normal"))
                self.bunny_canvas.after(2500, blink)
            except: pass
        def hop():
            if not self.welcome_frame.winfo_exists(): return
            try:
                self.bunny_canvas.place(rely=0.96)
                self.bunny_canvas.after(180, lambda: self.bunny_canvas.place(rely=0.98))
                self.bunny_canvas.after(1800, hop)
            except: pass
        blink()
        hop()

    def create_game(self):
        for widget in self.game_frame.winfo_children():
            widget.destroy()
        c = self.colors[self.theme]
        top = tk.Frame(self.game_frame, bg=c["bg"])
        top.pack(fill="x", pady=(15,0), padx=20)
        tk.Label(top, text="TIC-TAC-TOE", font=("Arial", 36, "bold"), bg=c["bg"], fg=c["btn2"]).pack(side="left")
        tk.Button(top, text="Change Theme", font=("Arial", 11), command=self.toggle_theme).pack(side="right", padx=5)
        tk.Button(top, text="Back to Home", font=("Arial", 11), command=self.back_to_welcome).pack(side="right", padx=5)
        center = tk.Frame(self.game_frame, bg=c["bg"])
        center.place(relx=0.5, rely=0.52, anchor="center")
        self.name_label = tk.Label(center, text="Hello!", font=("Arial", 14, "italic"), bg=c["bg"], fg=c["text"])
        self.name_label.pack()
        mode_frame = tk.Frame(center, bg=c["bg"])
        mode_frame.pack(pady=10)
        bg_2p = "#A0522D" if self.mode == "2P" else "#E8DCC3"
        fg_2p = "white" if self.mode == "2P" else "#8B4513"
        self.btn_2p = tk.Button(mode_frame, text="2 Player", font=("Arial", 13, "bold"), bg=bg_2p, fg=fg_2p, width=12, relief="flat", command=lambda: self.set_mode("2P"))
        self.btn_2p.pack(side="left", padx=5)
        bg_ai = "#A0522D" if self.mode == "AI" else "#E8DCC3"
        fg_ai = "white" if self.mode == "AI" else "#8B4513"
        self.btn_ai = tk.Button(mode_frame, text="Vs Computer", font=("Arial", 13, "bold"), bg=bg_ai, fg=fg_ai, width=12, relief="flat", command=lambda: self.set_mode("AI"))
        self.btn_ai.pack(side="left", padx=5)
        if self.mode == "AI":
            level_frame = tk.Frame(center, bg=c["bg"])
            level_frame.pack(pady=(0,5))
            tk.Label(level_frame, text="Difficulty:", font=("Arial", 11, "bold"), bg=c["bg"], fg=c["text"]).pack(side="left", padx=5)
            easy_bg = "#A0522D" if self.ai_level == "Easy" else "#F5F5DC"
            easy_fg = "white" if self.ai_level == "Easy" else "#8B4513"
            self.btn_easy = tk.Button(level_frame, text="Easy", font=("Arial", 12, "bold"), bg=easy_bg, fg=easy_fg, width=10, relief="solid", bd=2, activebackground="#D2B48C", cursor="hand2", command=lambda: self.set_ai_level("Easy"))
            self.btn_easy.pack(side="left", padx=5, ipady=2)
            hard_bg = "#5D4037" if self.ai_level == "Hard" else "#F5F5DC"
            hard_fg = "white" if self.ai_level == "Hard" else "#8B4513"
            self.btn_hard = tk.Button(level_frame, text="Hard", font=("Arial", 12, "bold"), bg=hard_bg, fg=hard_fg, width=10, relief="solid", bd=2, activebackground="#D2B48C", cursor="hand2", command=lambda: self.set_ai_level("Hard"))
            self.btn_hard.pack(side="left", padx=5, ipady=2)
            tk.Label(level_frame, text="Easy = Chill  |  Hard = Pro", font=("Arial", 9, "italic"), bg=c["bg"], fg=c["text"]).pack(side="left", padx=5)
        self.turn_label = tk.Label(center, text="X's Turn", font=("Arial", 18, "bold"), bg=c["bg"], fg=c["text"])
        self.turn_label.pack(pady=10)
        board_frame = tk.Frame(center, bg=c["bg"])
        board_frame.pack()
        self.buttons = []
        for i in range(9):
            btn = tk.Button(board_frame, text="", font=("Arial", 44, "bold"), width=5, height=2, bg=c["board"], fg=c["text"], command=lambda i=i: self.make_move(i))
            btn.grid(row=i // 3, column=i % 3, padx=8, pady=8)
            self.buttons.append(btn)
        self.score_label = tk.Label(center, text="X: 0 | O: 0 | Draw: 0", font=("Arial", 14, "bold"), bg=c["bg"], fg=c["text"])
        self.score_label.pack(pady=12)
        tk.Button(center, text="Reset Game", font=("Arial", 13, "bold"), bg=c["btn1"], command=self.reset_game).pack()
        self.update_score()

    def start_game(self):
        self.player1 = self.p1_entry.get() or "Player 1"
        self.player2 = self.p2_entry.get() or "Player 2"
        self.name_label.config(text="Hello, " + self.player1 + " & " + self.player2 + "!")
        self.welcome_frame.pack_forget()
        self.game_frame.pack(fill="both", expand=True)
        self.reset_game()

    def back_to_welcome(self):
        self.game_frame.pack_forget()
        self.create_welcome()
        self.welcome_frame.pack(fill="both", expand=True)

    def set_mode(self, mode):
        self.mode = mode
        if mode == "2P":
            self.player2 = self.p2_entry.get() or "Player 2"
        else:
            self.player2 = "Computer"
        self.create_game()
        self.game_frame.pack(fill="both", expand=True)
        self.reset_game()

    def set_ai_level(self, level):
        self.ai_level = level
        self.create_game()
        self.game_frame.pack(fill="both", expand=True)
        self.reset_game()

    def make_move(self, i):
        if self.board[i] != "": return
        self.play_click()
        self.board[i] = self.current_player
        color = "#00d2ff" if self.current_player == "X" else "#ff6b81"
        self.buttons[i].config(text=self.current_player, fg=color)
        winner = self.check_winner()
        if winner:
            if winner == "Draw":
                self.scores["Draw"] += 1
                self.play_draw_sound()
                self.save_scores()
                self.update_score()
                self.show_draw_screen()
            else:
                if self.winning_combo:
                    for idx in self.winning_combo: self.buttons[idx].config(bg="#55efc8")
                self.scores[winner] += 1
                self.save_scores()
                self.update_score()
                winner_name = self.player1 if winner == "X" else self.player2
                if self.mode == "AI" and winner == "O":
                    self.show_sad_bunny_screen(winner_name)
                else:
                    self.show_happy_bunny_confetti(winner_name)
            return
        self.current_player = "O" if self.current_player == "X" else "X"
        self.turn_label.config(text=self.get_player_name(self.current_player) + "'s Turn")
        if self.mode == "AI" and self.current_player == "O":
            self.root.after(500, self.ai_move)

    def get_player_name(self, p):
        return self.player1 if p == "X" else self.player2

    def ai_move(self):
        empty = [i for i, v in enumerate(self.board) if v == ""]
        if not empty: return
        if self.ai_level == "Easy":
            if random.random() < 0.5:
                self.make_move(random.choice(empty))
                return
        else:
            winning_move = self.find_winning_move("O")
            if winning_move is not None:
                self.make_move(winning_move)
                return
            block_move = self.find_winning_move("X")
            if block_move is not None:
                if random.random() < 0.8:
                    self.make_move(block_move)
                    return
                pass
            else:
                if random.random() < 0.30:
                    self.make_move(random.choice(empty))
                    return
            best_score = -1000
            best_move = empty[0]
            for i in empty:
                self.board[i] = "O"
                score = self.minimax(0, False)
                self.board[i] = ""
                if score > best_score:
                    best_score = score
                    best_move = i
            self.make_move(best_move)
            return
        best_score = -1000
        best_move = empty[0]
        for i in empty:
            self.board[i] = "O"
            score = self.minimax(0, False)
            self.board[i] = ""
            if score > best_score:
                best_score = score
                best_move = i
        self.make_move(best_move)

    def find_winning_move(self, player):
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = player
                if self.check_winner() == player:
                    self.board[i] = ""
                    return i
                self.board[i] = ""
        return None

    def minimax(self, depth, is_max):
        winner = self.check_winner()
        if winner == "O": return 10 - depth
        if winner == "X": return depth - 10
        if winner == "Draw": return 0
        if is_max:
            best = -1000
            for i in range(9):
                if self.board[i] == "":
                    self.board[i] = "O"
                    best = max(best, self.minimax(depth+1, False))
                    self.board[i] = ""
            return best
        else:
            best = 1000
            for i in range(9):
                if self.board[i] == "":
                    self.board[i] = "X"
                    best = min(best, self.minimax(depth+1, True))
                    self.board[i] = ""
            return best

    def check_winner(self):
        wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        for a,b,c in wins:
            if self.board[a] != "" and self.board[a] == self.board[b] == self.board[c]:
                self.winning_combo = (a,b,c)
                return self.board[a]
        if "" not in self.board: return "Draw"
        return None

    def update_score(self):
        self.score_label.config(text=self.player1 + ": " + str(self.scores['X']) + " | " + self.player2 + ": " + str(self.scores['O']) + " | Draw: " + str(self.scores['Draw']))

    def reset_board(self):
        self.board = [""] * 9
        self.current_player = "X"
        self.winning_combo = None
        c = self.colors[self.theme]
        for btn in self.buttons:
            btn.config(text="", bg=c["board"])
        self.turn_label.config(text=self.player1 + "'s Turn")

    def reset_game(self):
        self.reset_board()
        self.scores = {"X": 0, "O": 0, "Draw": 0}
        self.save_scores()
        self.update_score()

    # ---------- HAPPY BUNNY + FULL SCREEN CONFETTI ----------
    def show_happy_bunny_confetti(self, winner_name):
        popup = tk.Toplevel(self.root)
        popup.title("Winner!")
        sw = popup.winfo_screenwidth()
        sh = popup.winfo_screenheight()
        popup.geometry(f"{sw}x{sh}+0+0")
        popup.configure(bg="#F5F5DC")
        popup.attributes("-topmost", True)
        canvas = tk.Canvas(popup, width=sw, height=sh, bg="#F5F5DC", highlightthickness=0)
        canvas.place(x=0, y=0)
        canvas.create_text(sw//2, sh//2 - 220, text="YOU WIN!", font=("Arial", 60, "bold"), fill="#A0522D")
        canvas.create_text(sw//2, sh//2 - 140, text=winner_name + " Wins!", font=("Arial", 32, "bold"), fill="#8B4513")
        canvas.create_text(sw//2, sh//2 - 90, text="Bunny is so happy for you!", font=("Arial", 16, "italic"), fill="#8B4513")
        bunny_canvas = tk.Canvas(popup, width=220, height=220, bg="#F5F5DC", highlightthickness=0)
        bunny_canvas.place(relx=0.5, rely=0.68, anchor="center")
        self.draw_bunny(bunny_canvas, mood="happy", size="big")
        colors = ["#ff6b81", "#00d2ff", "#fdcb6e", "#55efc8", "#a29bfe", "#e84393", "#8B4513", "#FFD700"]
        pieces = []
        for _ in range(300):
            x = random.randint(0, sw)
            y = random.randint(-300, 0)
            size = random.randint(8, 18)
            color = random.choice(colors)
            speed = random.randint(5, 12)
            shape = random.choice(["rect", "circle", "line"])
            if shape == "rect":
                item = canvas.create_rectangle(x, y, x+size, y+size, fill=color, outline="")
            elif shape == "circle":
                item = canvas.create_oval(x, y, x+size, y+size, fill=color, outline="")
            else:
                item = canvas.create_line(x, y, x+size, y+size, fill=color, width=4)
            pieces.append((item, speed))
        self.confetti_running = True
        def animate():
            if not self.confetti_running: return
            if not popup.winfo_exists(): return
            try:
                for item, speed in pieces:
                    canvas.move(item, random.randint(-3, 3), speed)
                    coords = canvas.coords(item)
                    if coords and coords[1] > sh:
                        canvas.move(item, 0, -sh - 100)
                canvas.after(25, animate)
            except: return
        animate()
        def close_popup():
            self.confetti_running = False
            popup.destroy()
            self.reset_board()
        tk.Button(popup, text="Play Again", font=("Arial", 20, "bold"), bg="#A0522D", fg="white", width=20, relief="flat", command=close_popup).place(relx=0.5, rely=0.88, anchor="center")
        popup.protocol("WM_DELETE_WINDOW", close_popup)
        popup.bind("<Escape>", lambda e: close_popup())

    # ---------- SAD BUNNY - COMPUTER WINS ----------
    def show_sad_bunny_screen(self, winner_name):
        popup = tk.Toplevel(self.root)
        popup.title("Better Luck Next Time")
        sw = popup.winfo_screenwidth()
        sh = popup.winfo_screenheight()
        popup.geometry(f"{sw}x{sh}+0+0")
        popup.configure(bg="#E8DCC3")
        popup.attributes("-topmost", True)
        tk.Label(popup, text="COMPUTER WINS!", font=("Arial", 50, "bold"), bg="#E8DCC3", fg="#5D4037").place(relx=0.5, rely=0.22, anchor="center")
        tk.Label(popup, text="Better Luck Next Time, " + self.player1 + "!", font=("Arial", 24, "bold"), bg="#E8DCC3", fg="#8B4513").place(relx=0.5, rely=0.30, anchor="center")
        tk.Label(popup, text="Don't give up! Bunny believes in you.", font=("Arial", 16, "italic"), bg="#E8DCC3", fg="#8B4513").place(relx=0.5, rely=0.35, anchor="center")
        bunny_canvas = tk.Canvas(popup, width=280, height=280, bg="#E8DCC3", highlightthickness=0)
        bunny_canvas.place(relx=0.5, rely=0.58, anchor="center")
        self.draw_bunny(bunny_canvas, mood="sad", size="big")
        tk.Label(popup, text="Try Again - You can beat Hard mode!", font=("Arial", 12), bg="#E8DCC3", fg="#5D4037").place(relx=0.5, rely=0.80, anchor="center")
        def close_popup():
            popup.destroy()
            self.reset_board()
        tk.Button(popup, text="Try Again", font=("Arial", 20, "bold"), bg="#8B4513", fg="white", width=20, relief="flat", command=close_popup).place(relx=0.5, rely=0.88, anchor="center")
        popup.protocol("WM_DELETE_WINDOW", close_popup)
        popup.bind("<Escape>", lambda e: close_popup())

    # ---------- DRAW - POKER FACE BUNNY ----------
    def show_draw_screen(self):
        popup = tk.Toplevel(self.root)
        popup.title("It's a Draw!")
        sw = popup.winfo_screenwidth()
        sh = popup.winfo_screenheight()
        popup.geometry(f"{sw}x{sh}+0+0")
        popup.configure(bg="#F5F5DC")
        popup.attributes("-topmost", True)

        tk.Label(popup, text="IT'S A DRAW!", font=("Arial", 55, "bold"), bg="#F5F5DC", fg="#8B4513").place(relx=0.5, rely=0.22, anchor="center")
        tk.Label(popup, text="No one wins this time!", font=("Arial", 22, "bold"), bg="#F5F5DC", fg="#A0522D").place(relx=0.5, rely=0.30, anchor="center")

        # Poker Face Bunny - Center
        bunny_canvas = tk.Canvas(popup, width=280, height=280, bg="#F5F5DC", highlightthickness=0)
        bunny_canvas.place(relx=0.5, rely=0.58, anchor="center")
        self.draw_bunny(bunny_canvas, mood="poker", size="big")

        tk.Label(popup, text="Both played equally well!", font=("Arial", 12), bg="#F5F5DC", fg="#5D4037").place(relx=0.5, rely=0.80, anchor="center")

        def close_popup():
            popup.destroy()
            self.reset_board()
        tk.Button(popup, text="Play Again", font=("Arial", 20, "bold"), bg="#A0522D", fg="white", width=20, relief="flat", command=close_popup).place(relx=0.5, rely=0.88, anchor="center")
        popup.protocol("WM_DELETE_WINDOW", close_popup)
        popup.bind("<Escape>", lambda e: close_popup())

if __name__ == "__main__":
    root = tk.Tk()
app = TicTacToe(root)
root.mainloop()
