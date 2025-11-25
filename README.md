# Anti-Idle: Workforce Monitoring Defense Tool

## 🎯 Project Context

Recent reports reveal that **Cognizant** has begun training executives on **ProHance**, a workforce-management tool that:
- Tracks how long employees stay active on their laptops
- Monitors applications and websites used during work hours
- Logs mouse and keyboard activity to gauge engagement levels
- Marks employees as **"idle" after 5 minutes** of inactivity
- Marks employees as **"away from system" after 15 minutes**

This raises important questions about **employee privacy**, **trust**, and the **future of workplace monitoring**.

## 💡 What This Project Does

This Python program runs in your terminal and simulates natural mouse and keyboard activity to prevent idle detection by monitoring tools like ProHance. It operates within the defined thresholds:

- **Keeps you "active"** by simulating micro-movements every 2-4 minutes
- **Prevents "idle" status** (5-minute threshold)
- **Prevents "away" status** (15-minute threshold)
- **Mimics natural human behavior** with randomized intervals and movements

## ⚙️ Features

- 🖱️ **Smart Mouse Movement**: Subtle, randomized cursor movements
- ⌨️ **Keyboard Activity**: Non-intrusive key presses (Shift key)
- ⏱️ **Configurable Intervals**: Customize activity frequency
- 🛑 **Emergency Stop**: Press ESC to stop the program instantly
- 📊 **Activity Logging**: Track when activities are simulated
- 🎲 **Randomization**: Mimics natural human patterns

## 🚀 Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Usage

```bash
# Run with default settings (activity every 2-4 minutes)
python anti_idle.py

# Run with custom interval (in seconds)
python anti_idle.py --interval 180  # Activity every 3 minutes

# Run with verbose logging
python anti_idle.py --verbose
```

### Emergency Stop
Press **ESC** key at any time to stop the program.

## ⚠️ Disclaimer

This tool is created as:
1. **An educational project** to demonstrate Python automation capabilities
2. **A commentary** on workplace surveillance trends
3. **A discussion starter** about employee privacy and trust

**Use responsibly and in accordance with your company's policies and local laws.**

## 🤔 The Bigger Question

Should companies trust their employees to do their work, or should they monitor every keystroke and mouse movement? This project highlights the cat-and-mouse game between surveillance and privacy.

## 📝 License

MIT License - Use at your own risk

---

*Created as a response to the Cognizant ProHance monitoring news. Let's talk about workplace privacy!*
