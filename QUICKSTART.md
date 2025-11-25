# 🚀 Quick Start Guide

Get up and running in 60 seconds!

## Installation (30 seconds)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# That's it! ✅
```

## Run Demo (30 seconds)

```bash
# See it in action (30-second demo)
python demo.py
```

Watch your mouse cursor move slightly and see the activity logs!

## Use for Real (Ongoing)

```bash
# Start the anti-idle program
python anti_idle.py

# Press ESC to stop anytime
```

## What Happens?

Every 2-4 minutes (randomized), the program will:
- 🖱️ Move your mouse slightly (±10 pixels)
- ⌨️ Press the Shift key (no text typed)
- 📝 Log the activity with timestamp

This keeps you marked as "active" in monitoring systems like ProHance.

## Customize Interval

```bash
# Activity every 2 minutes
python anti_idle.py --interval 120

# Activity every 3 minutes (default is ~3 min)
python anti_idle.py --interval 180

# Activity every 4 minutes
python anti_idle.py --interval 240
```

⚠️ **Don't go above 5 minutes (300 seconds)** or you'll be marked idle!

## Pro Tips

✅ **Run during breaks** - Lunch, bathroom, coffee breaks  
✅ **Set interval 2-4 minutes** - Optimal range  
✅ **Monitor the logs** - Make sure it's working  
✅ **Actually deliver work** - This isn't a substitute for productivity  

## Need More Info?

- **Full documentation:** See `USAGE_GUIDE.md`
- **LinkedIn posts:** See `LINKEDIN_POST.md`
- **Code details:** See `anti_idle.py`

## Troubleshooting

### macOS: "Permission denied"
1. System Preferences → Security & Privacy → Privacy
2. Click "Accessibility"
3. Add your Terminal app
4. Restart the program

### Not working?
```bash
# Run with verbose logging to debug
python anti_idle.py --verbose
```

---

**That's it! You're ready to go.** 🎉

Questions? Check `USAGE_GUIDE.md` for detailed help.
