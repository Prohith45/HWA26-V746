import pyautogui
import time

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1

# Let Paint come to focus
time.sleep(1.5)

# Focus the Paint window by clicking its title bar area
pyautogui.click(960, 10)

# Give it a moment to foreground
time.sleep(0.3)

# Paint canvas occupies roughly x:24..1895, y:113..1016.
# Draw a circle: center near (960, 560), radius ~180 px.
# Drag from top-left of circle bbox to bottom-right so Paint draws an ellipse = circle.
cx, cy, r = 960, 560, 180
pyautogui.moveTo(cx - r, cy - r, duration=0.2)
pyautogui.dragTo(cx + r, cy + r, duration=0.5, button="left")

print("Circle drawn in Paint.")
