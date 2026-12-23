"""
Render the 9:16 short-form edition (120 s).

    python render_vertical.py                     preview (fast, low resolution)
    python render_vertical.py --quality final     1080x1920, 30 fps
    python render_vertical.py --sections p3       partial render of one section
"""
import sys

from render_tools import main

if __name__ == "__main__":
    main("vertical", sys.argv[1:])
