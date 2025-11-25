#!/usr/bin/env python3
"""
Anti-Idle: Workforce Monitoring Defense Tool

This program simulates mouse and keyboard activity to prevent idle detection
by workforce monitoring tools like Cognizant's ProHance.

Key Thresholds:
- Idle after 5 minutes of inactivity
- Away after 15 minutes of inactivity

Strategy: Simulate activity every 2-4 minutes (randomized to appear natural)
"""

import pyautogui
import time
import random
import argparse
import logging
from datetime import datetime
from pynput import keyboard

# Disable PyAutoGUI fail-safe (we'll use ESC key instead)
pyautogui.FAILSAFE = False

# Global flag for graceful shutdown
running = True


def setup_logging(verbose=False):
    """Configure logging with timestamps and activity tracking."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )


def on_press(key):
    """Handle keyboard events for emergency stop."""
    global running
    try:
        if key == keyboard.Key.esc:
            logging.warning("ESC pressed - Stopping anti-idle program...")
            running = False
            return False  # Stop listener
    except AttributeError:
        pass


def move_mouse_slightly():
    """
    Simulate subtle mouse movement to mimic natural user activity.
    Moves cursor by a small random amount.
    """
    try:
        # Get current mouse position
        current_x, current_y = pyautogui.position()
        
        # Generate small random movement (-50 to +50 pixels for visibility)
        delta_x = random.randint(-50, 50)
        delta_y = random.randint(-50, 50)
        
        # Calculate new position
        new_x = current_x + delta_x
        new_y = current_y + delta_y
        
        # Move mouse smoothly over 0.5 seconds
        pyautogui.moveTo(new_x, new_y, duration=0.5)
        
        logging.info(f"🖱️  Mouse moved: ({current_x}, {current_y}) -> ({new_x}, {new_y}) [Δx={delta_x:+d}, Δy={delta_y:+d}]")
        return True
    except Exception as e:
        logging.error(f"Mouse movement failed: {e}")
        return False


def press_shift_key():
    """
    Simulate a keyboard activity by pressing the Shift key.
    Shift is chosen because it's non-intrusive (doesn't type anything).
    """
    try:
        pyautogui.press('shift')
        logging.info("⌨️  Shift key pressed")
        return True
    except Exception as e:
        logging.error(f"Keyboard activity failed: {e}")
        return False


def simulate_activity():
    """
    Simulate both mouse and keyboard activity.
    Always performs both actions for maximum effectiveness.
    """
    # Always do both mouse and keyboard for better visibility
    move_mouse_slightly()
    time.sleep(random.uniform(0.5, 1.5))
    press_shift_key()


def calculate_next_interval(base_interval):
    """
    Calculate next activity interval with randomization.
    
    Args:
        base_interval: Base interval in seconds (default 180 = 3 minutes)
    
    Returns:
        Randomized interval between base_interval and base_interval + 60 seconds
    """
    # Add randomness: ±30 seconds from base interval
    variation = random.randint(-30, 30)
    interval = max(60, base_interval + variation)  # Minimum 60 seconds
    return interval


def print_banner():
    """Display program banner with information."""
    banner = """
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
    """
    print(banner)


def main():
    """Main program loop."""
    global running
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='Anti-Idle: Prevent workforce monitoring idle detection'
    )
    parser.add_argument(
        '--interval',
        type=int,
        default=180,
        help='Base interval between activities in seconds (default: 180 = 3 minutes)'
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose logging'
    )
    
    args = parser.parse_args()
    
    # Setup
    setup_logging(args.verbose)
    print_banner()
    
    # Validate interval
    if args.interval < 60:
        logging.warning("Interval too short! Minimum is 60 seconds. Using 60.")
        args.interval = 60
    elif args.interval >= 300:
        logging.warning("Interval >= 5 minutes! You might get marked as idle. Consider shorter intervals.")
    
    logging.info(f"Starting anti-idle program with base interval: {args.interval} seconds")
    logging.info("Press ESC to stop the program")
    
    # Start keyboard listener in background thread
    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    
    # Wait a bit before starting
    time.sleep(2)
    
    activity_count = 0
    
    try:
        while running:
            # Calculate next interval with randomization
            next_interval = calculate_next_interval(args.interval)
            
            # Display countdown
            logging.info(f"Next activity in {next_interval} seconds ({next_interval/60:.1f} minutes)")
            
            # Wait with periodic checks for ESC key
            start_time = time.time()
            while time.time() - start_time < next_interval and running:
                time.sleep(1)  # Check every second
            
            if not running:
                break
            
            # Simulate activity
            activity_count += 1
            logging.info(f"=== Activity #{activity_count} ===")
            simulate_activity()
            
    except KeyboardInterrupt:
        logging.warning("\nCtrl+C pressed - Stopping program...")
    finally:
        running = False
        listener.stop()
        logging.info(f"Program stopped. Total activities simulated: {activity_count}")
        logging.info("Stay safe and remember: trust > surveillance!")


if __name__ == "__main__":
    main()
