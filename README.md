# Game Title: Memory Matching Game
## Group Members
Chen, Ibraheem, Thomas

### Game Description
Simple memory matching card game built with tkinter. There are 8 cards (4 pairs). Click cards to flip them and find matching symbol pairs.
### Game Objective
Find all four matching card pairs to win the game.
### Game Rules
1. Click any face‑down card to flip it and show its symbol.
2. You can open maximum two cards at one time.
3. If two opened cards have same symbol, they stay open as matched pair.
4. If symbols do not match, cards will flip back automatically after short delay.
5. Game finishes when all four pairs are matched.

### Controls
Mouse Left‑Click: flip card

### How to run
1. Python 3 (tkinter included by default).
2. Run command: `python memory_match.py`

### Main Classes Responsibility
1. GameCard(ABC): Abstract base class, defines abstract methods flip() and is_match() for all cards.
2. Card(GameCard): Concrete card class, draws card, flip logic, compare symbols for matching.
3. GameManager: Main game controller, manages game state, private match counter, mouse click events, win condition, card generation logic and click‑blocking logic.

## OOP principles explanation
1. **Encapsulation**: In GameManager, `__matches_found` and `__total_pairs` are private attributes. Data can only be read or changed via get_matches() and add_match(). Cannot modify directly from outside.
2. **Inheritance**: Class Card inherits from abstract parent class GameCard. Reuses the interface defined in parent.
3. **Polymorphism**: Abstract parent declares flip() and is_match(). Card provides its own concrete implementation. We can create other different card subclasses overriding these same methods.
4. **Abstraction**: GameCard is abstract class imported from abc module. `@abstractmethod` enforces child classes must implement flip() and is_match(), hiding internal drawing details.

### Python libraries used
tkinter, random, abc

### Group Member Contribution
Chen: Coded the abstract base class `GameCard` and the `Card` class. Implemented Abstraction, Inheritance and Polymorphism OOP features. Wrote card drawing, flip logic，is‑match comparison functions and organized files for GitHub upload.

Ibraheem: Developed core parts of `GameManager` class. Implemented encapsulation with private match‑count attributes, getter and modifier methods, mouse‑click event callback, and win‑condition checking logic.

Thomas: Implemented card creation & shuffle logic, click‑block lock mechanism and delayed flip‑back logic inside GameManager. Performed code testing, bug fixes, prepared README documentation.

GitHub URL: 301549790-Chen/comp120_assignment3: COMP120_versioncontrol
