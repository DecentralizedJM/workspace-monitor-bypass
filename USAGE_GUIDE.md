# Anti-Idle Usage Guide

## How It Works

### The Problem
Workforce monitoring tools like Cognizant's ProHance track employee activity by monitoring:
- Mouse movements
- Keyboard activity
- Application focus
- Time spent idle

**Detection Thresholds:**
- **5 minutes** of inactivity → Marked as "IDLE"
- **15 minutes** of inactivity → Marked as "AWAY FROM SYSTEM"

### The Solution
This program simulates natural human activity patterns to prevent idle detection by:
1. Moving the mouse cursor slightly (±10 pixels)
2. Pressing non-intrusive keys (Shift)
3. Randomizing timing (2-4 minutes by default)
4. Logging all activities with timestamps

## Installation

### Step 1: Install Python
Make sure you have Python 3.7+ installed:
```bash
python --version
```

### Step 2: Clone/Download Project
```bash
# If using git
git clone <your-repo-url>
cd anti-idle

# Or download and extract ZIP
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- `pyautogui` - For mouse/keyboard control
- `pynput` - For keyboard event listening

## Basic Usage

### Run with Default Settings
```bash
python anti_idle.py
```

This will:
- Simulate activity every **2-4 minutes** (randomized)
- Keep you marked as "active"
- Run until you press ESC or Ctrl+C

### Expected Output
```
╔══════════════════════════════════════════════════════════╗
║        🖱️  Anti-Idle: Monitoring Defense Tool  ⌨️        ║
╠══════════════════════════════════════════════════════════╣
║  Prevents idle detection by monitoring tools             ║
║  Target: ProHance & similar workforce trackers           ║
║                                                          ║
║  Thresholds:                                            ║
║    • Idle: 5 minutes                                    ║
║    • Away: 15 minutes                                   ║
║                                                          ║
║  Press ESC at any time to stop                          ║
╚══════════════════════════════════════════════════════════╝

2025-11-26 09:30:00 - INFO - Starting anti-idle program with base interval: 180 seconds
2025-11-26 09:30:00 - INFO - Press ESC to stop the program
2025-11-26 09:30:00 - INFO - Next activity in 195 seconds (3.2 minutes)
2025-11-26 09:33:15 - INFO - === Activity #1 ===
2025-11-26 09:33:15 - INFO - Mouse moved: (1024, 768) -> (1019, 775)
2025-11-26 09:33:15 - INFO - Next activity in 172 seconds (2.9 minutes)
...
```

## Advanced Usage

### Custom Activity Interval

**Every 2 minutes (120 seconds):**
```bash
python anti_idle.py --interval 120
```

**Every 4 minutes (240 seconds):**
```bash
python anti_idle.py --interval 240
```

⚠️ **Important:** Don't set intervals >= 300 seconds (5 minutes) or you'll get marked as idle!

### Verbose Logging

See detailed debug information:
```bash
python anti_idle.py --verbose
```

### Combine Options
```bash
python anti_idle.py --interval 150 --verbose
```

## Running in Background

### macOS/Linux

**Using nohup (keeps running after terminal closes):**
```bash
nohup python anti_idle.py > anti_idle.log 2>&1 &
```

**Using screen (reattachable session):**
```bash
screen -S anti-idle
python anti_idle.py
# Press Ctrl+A then D to detach
# Reattach with: screen -r anti-idle
```

**Using tmux:**
```bash
tmux new -s anti-idle
python anti_idle.py
# Press Ctrl+B then D to detach
# Reattach with: tmux attach -t anti-idle
```

### Windows

**Using start (runs in new window):**
```cmd
start python anti_idle.py
```

**Background with pythonw:**
```cmd
pythonw anti_idle.py
```

## Stopping the Program

### Method 1: ESC Key (Recommended)
Simply press the **ESC** key while the terminal is in focus.

### Method 2: Ctrl+C
Press **Ctrl+C** in the terminal.

### Method 3: Kill Process
```bash
# Find the process
ps aux | grep anti_idle.py

# Kill it
kill <PID>
```

## How Effective Is It?

### ✅ What It Prevents
- ❌ "Idle" status (5-minute threshold)
- ❌ "Away from system" status (15-minute threshold)
- ❌ Inactivity flags in monitoring dashboards
- ❌ Low productivity scores based on activity tracking

### ⚠️ What It Doesn't Do
- ❌ Cannot mask which applications you use
- ❌ Cannot hide which websites you visit
- ❌ Cannot fake actual work output
- ❌ Cannot prevent screenshot monitoring (if enabled)

### 🎯 Best Practices

1. **Set interval between 120-240 seconds** (2-4 minutes)
2. **Run during legitimate breaks** (lunch, bathroom, coffee)
3. **Monitor the logs** to ensure it's working
4. **Don't rely solely on this** - actually deliver your work!
5. **Use responsibly** - check your company policies

## Troubleshooting

### "Permission denied" on macOS

macOS requires accessibility permissions for keyboard/mouse automation:

1. Go to **System Preferences** → **Security & Privacy** → **Privacy**
2. Click **Accessibility** in the left sidebar
3. Click the lock icon to make changes
4. Add **Terminal** (or your terminal app) to the list
5. Restart the program

### Mouse not moving

Check if:
- PyAutoGUI is installed correctly: `pip show pyautogui`
- Your screen resolution is detected: `python -c "import pyautogui; print(pyautogui.size())"`
- Accessibility permissions are granted (macOS/Linux)

### Program stops immediately

- Make sure you're not pressing ESC accidentally
- Check for Python errors in the output
- Try running with `--verbose` for more details

### "Module not found" errors

Reinstall dependencies:
```bash
pip install -r requirements.txt --force-reinstall
```

## FAQ

### Q: Is this detectable?
**A:** The movements are small and randomized to appear natural. However, sophisticated monitoring systems with behavioral analysis might detect patterns over time. Use at your own risk.

### Q: Will this get me fired?
**A:** That depends on your company's policies and local laws. This is an educational project. Use responsibly and understand the risks.

### Q: Can I run this on multiple computers?
**A:** Yes, but each instance should have slightly different intervals to avoid synchronized patterns.

### Q: Does this work on Windows/Mac/Linux?
**A:** Yes! Python and the libraries are cross-platform. Some permissions may be needed on macOS/Linux.

### Q: How much CPU/RAM does it use?
**A:** Minimal. The program is idle most of the time, using <1% CPU and ~20-30MB RAM.

### Q: Can monitoring software detect this program running?
**A:** If monitoring software has process monitoring, they could see `python` or `anti_idle.py` running. Consider renaming the script to something innocuous like `backup_script.py`.

## Ethics & Legal Considerations

### ⚖️ Legal Disclaimer
This tool is provided for **educational purposes** only. Using this tool may:
- Violate your employment agreement
- Breach company policies
- Be considered fraud or time theft
- Have legal consequences depending on your jurisdiction

**Always:**
- Read your employment contract
- Understand your company's monitoring policies
- Check local labor laws
- Use at your own risk

### 💭 Ethical Considerations

This project raises important questions:
- Should companies trust employees to do their jobs?
- Is constant surveillance productive or counterproductive?
- What's the balance between oversight and privacy?
- Are we measuring productivity or just presence?

Use this as a conversation starter, not just a technical solution.

## Monitoring Detection - What Employers Can See

Even with this tool running, employers can typically still monitor:
- ✅ Applications used
- ✅ Websites visited
- ✅ Email/chat communications
- ✅ File access patterns
- ✅ Network traffic
- ✅ Screenshots (if enabled)
- ✅ Video feeds (if cameras enabled)
- ✅ Login/logout times

This tool ONLY prevents idle/away status. It's not a complete privacy solution.

## Contributing

Found a bug? Want to add a feature? Contributions welcome!

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

If you found this useful, consider:
- ⭐ Starring the repo
- 🐛 Reporting bugs
- 💡 Suggesting features
- 📢 Sharing on LinkedIn

## Final Thoughts

Remember: The best way to stay "active" at work is to actually be productive and deliver value. This tool is a commentary on surveillance culture, not a replacement for good work.

**Trust > Surveillance**

Stay safe! 🚀
