# 🌲 Forest Survival Adventure — Python

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![OOP](https://img.shields.io/badge/OOP-Class%20Based-green?style=for-the-badge&logo=python&logoColor=white)
![Game](https://img.shields.io/badge/Game-Survival-orange?style=for-the-badge)
![CLI](https://img.shields.io/badge/Interface-CLI-black?style=for-the-badge&logo=windowsterminal&logoColor=white)

A survival-based command-line game built with **Python** using **Object-Oriented Programming (OOP)** concepts. Players must survive in a dangerous forest for **7 days** by managing Health, Energy, and Food while facing random events such as animal attacks and forest fires.

---

## 📸 Preview

```text
============================
DAY : 1/7
Health : 100
Energy : 100
Food   : 100
Score  : 0
============================

1. Explore
2. Hunt
3. Rest
4. Eat Food
5. Next Day
6. Exit

Enter choice:
```

---

## ✨ Features

- 🌲 Explore the forest and collect food
- 🏹 Hunt animals for survival
- 🍽 Eat food to recover Health and Energy
- 🛌 Rest to restore Energy
- 🐺 Random animal attacks (Wolf, Bear, Snake)
- 🔥 Forest Fire disaster events
- 📅 7-Day survival challenge
- 🏆 Score tracking system
- 🎲 Randomized gameplay experience
- 💀 Multiple game-over conditions

---

## 🎯 Game Objective

Survive for **7 days** while maintaining:

- ❤️ Health
- ⚡ Energy
- 🍖 Food

If any resource reaches **0**, the game ends.

---

## 🎮 Gameplay Actions

### 🔍 Explore
- Uses Energy
- Finds Food
- Increases Score

### 🏹 Hunt
- Uses Energy
- May succeed or fail
- Rewards Food and Score if successful

### 🍽 Eat Food
- Consumes Food
- Restores Health
- Restores Energy

### 🛌 Rest
- Restores Energy

### 📅 Next Day
- Advances the game timeline
- Triggers random events

---

## ⚠️ Random Events

### 🐺 Animal Attack
Possible enemies:

- Wolf
- Bear
- Snake

Effects:
- Health decreases
- Energy decreases

### 🔥 Forest Fire
Causes:

- Heavy Health damage
- Heavy Energy loss

### 🛡 Safe Night
No damage occurs.

---

## 🏆 Win Condition

```text
🏆 YOU WIN!
Survived 7 Days Successfully!
```

Survive all 7 days.

---

## 💀 Game Over Conditions

```text
💀 GAME OVER!
```

The game ends if:

- Health reaches 0
- Energy reaches 0
- Food reaches 0

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/Forest-Survival-Adventure.git
```

### Open Project Folder

```bash
cd Forest-Survival-Adventure
```

### Run Program

```bash
python f survive.py
```

---

## 🗂️ Project Structure

```text
Forest-Survival-Adventure/
│
├── main.py
├── README.md
│
├── Character (Abstract Class)
├── Player
├── Animal
│   ├── Wolf
│   ├── Bear
│   └── Snake
│
└── ForestSurvivals
```

---

## 📚 OOP Concepts Used

| Concept | Usage |
|----------|--------|
| Abstraction | Character abstract class |
| Inheritance | Player and Animal inherit Character |
| Polymorphism | action() method implementation |
| Encapsulation | Health, Energy, Food, Score |
| Composition | ForestSurvivals contains Player |
| Method Overriding | Child classes override methods |

---

## 🧠 Learning Outcomes

This project demonstrates:

- Object-Oriented Programming
- Class Design
- Inheritance
- Polymorphism
- Encapsulation
- Abstract Classes
- Random Event Simulation
- Resource Management

---

## 🔮 Future Improvements

- [ ] Inventory System
- [ ] Save/Load Feature
- [ ] More Animals
- [ ] Weather System
- [ ] Difficulty Levels
- [ ] GUI Version with Tkinter
- [ ] Achievement System

---

## 👨‍💻 Author

**Zaafir ALi**

Software Engineering Student


---

# 🌲 Survive • Explore • Hunt • Win 🌲
