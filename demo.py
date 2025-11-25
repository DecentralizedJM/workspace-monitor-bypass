#!/usr/bin/env python3
"""
Quick demo of the anti-idle program.
This will run for 30 seconds and show 2 activity simulations.
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("\n" + "="*60)
print("ANTI-IDLE DEMO - Running for 30 seconds")
print("="*60)
print("\nThis demo will:")
print("  1. Wait 10 seconds")
print("  2. Simulate activity #1")
print("  3. Wait 10 seconds")
print("  4. Simulate activity #2")
print("  5. Stop")
print("\nWatch your mouse cursor and terminal output!")
print("="*60 + "\n")

import time
import pyautogui
import random

def demo_activity(num):
    """Perform one demo activity."""
    print(f"\n{'='*50}")
    print(f"ACTIVITY #{num} - Simulating mouse movement...")
    
    # Get current position
    x, y = pyautogui.position()
    print(f"Current position: ({x}, {y})")
    
    # Move slightly
    delta_x = random.randint(-20, 20)
    delta_y = random.randint(-20, 20)
    new_x = x + delta_x
    new_y = y + delta_y
    
    pyautogui.moveTo(new_x, new_y, duration=0.5)
    print(f"Moved to: ({new_x}, {new_y})")
    
    time.sleep(0.5)
    
    # Press shift
    print("Pressing Shift key...")
    pyautogui.press('shift')
    
    print(f"✅ Activity #{num} completed!")
    print('='*50)

# Countdown
for i in range(10, 0, -1):
    print(f"Starting first activity in {i} seconds...", end='\r')
    time.sleep(1)

demo_activity(1)

# Wait
for i in range(10, 0, -1):
    print(f"Next activity in {i} seconds...     ", end='\r')
    time.sleep(1)

demo_activity(2)

print("\n\n" + "="*60)
print("✅ DEMO COMPLETE!")
print("="*60)
print("\nThe program successfully:")
print("  ✓ Moved the mouse cursor slightly")
print("  ✓ Pressed the Shift key")
print("  ✓ Would prevent idle detection (< 5 min threshold)")
print("\nTo run the full program:")
print("  python anti_idle.py")
print("\nTo customize interval (e.g., 2 minutes):")
print("  python anti_idle.py --interval 120")
print("="*60 + "\n")
