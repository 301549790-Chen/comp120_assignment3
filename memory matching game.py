from abc import ABC, abstractmethod
import tkinter as tk
import random

class GameCard(ABC):
    @abstractmethod
    def flip(self):
        pass

    @abstractmethod
    def is_match(self, other):
        pass

class Card(GameCard):
    def __init__(self, canvas, x, y, symbol):
        self._canvas = canvas
        self.x = x
        self.y = y
        self.width = 60
        self.height = 80
        self.symbol = symbol
        self.revealed = False
        self.item_rect = self._canvas.create_rectangle(
            x, y, x+self.width, y+self.height, fill="#4488dd"
        )
        self.item_text = self._canvas.create_text(
            x+self.width/2, y+self.height/2, text="?", font=("Arial",24), fill="white"
        )

    def flip(self):
        self.revealed = not self.revealed
        if self.revealed:
            self._canvas.itemconfig(self.item_rect, fill="white")
            self._canvas.itemconfig(self.item_text, text=self.symbol, fill="black")
        else:
            self._canvas.itemconfig(self.item_rect, fill="#4488dd")
            self._canvas.itemconfig(self.item_text, text="?")

    def is_match(self, other):
        return self.symbol == other.symbol

    def get_bounds(self):
        return (self.x, self.y, self.x+self.width, self.y+self.height)

class GameManager:
    def __init__(self, root):
        self.window = root
        self.window.title("Memory Matching Game")
        self.canvas = tk.Canvas(root, width=300, height=400)
        self.canvas.pack()

        self.__matches_found = 0
        self.__total_pairs = 4

        self.cards = []
        self.opened_cards = []
        self.block_click = False

        self.create_cards()
        self.canvas.bind("<Button-1>", self.on_click)
        self.status_text = self.canvas.create_text(150, 350, text="Click cards to match!", font=("Arial",14))

    def create_cards(self):
        symbols = ["A", "B", "C", "D", "A", "B", "C", "D"]
        random.shuffle(symbols)
        positions = [
            (10,10), (80,10), (150,10), (220,10),
            (10,110), (80,110), (150,110), (220,110)
        ]
        for pos, sym in zip(positions, symbols):
            c = Card(self.canvas, pos[0], pos[1], sym)
            self.cards.append(c)

    def get_matches(self):
        return self.__matches_found

    def add_match(self):
        self.__matches_found +=1

    def on_click(self, event):
        if self.block_click:
            return
        for card in self.cards:
            x1,y1,x2,y2 = card.get_bounds()
            if x1 <= event.x <= x2 and y1 <= event.y <= y2:
                if card.revealed:
                    return
                card.flip()
                self.opened_cards.append(card)

                if len(self.opened_cards) ==2:
                    self.block_click = True
                    c1, c2 = self.opened_cards
                    if c1.is_match(c2):
                        self.add_match()
                        self.opened_cards.clear()
                        self.block_click = False
                        if self.get_matches() >= self.__total_pairs:
                            self.canvas.itemconfig(self.status_text, text="YOU WIN! Game Complete!")
                    else:
                        def flip_back():
                            c1.flip()
                            c2.flip()
                            self.opened_cards.clear()
                            self.block_click = False
                        self.window.after(800, flip_back)
                break


if __name__ == "__main__":
    main_window = tk.Tk()
    app = GameManager(main_window)
    main_window.mainloop()
