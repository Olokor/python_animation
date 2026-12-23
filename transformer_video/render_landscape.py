"""
Render the 16:9 YouTube edition (480 s).

    python render_landscape.py                    preview (fast, low resolution)
    python render_landscape.py --quality final    1920x1080, 30 fps
    python render_landscape.py --sections s05,s06 partial render of two sections
"""
import sys

from render_tools import main

if __name__ == "__main__":
    main("landscape", sys.argv[1:])
