"""
Configuration for social media video formats and templates
"""

class VideoConfig:
    """Standard video configurations for different social media platforms"""

    # TikTok / Instagram Reels / YouTube Shorts (Vertical)
    VERTICAL = {
        "width": 1080,
        "height": 1920,
        "fps": 30,
        "aspect_ratio": "9:16",
        "platforms": ["TikTok", "Instagram Reels", "YouTube Shorts"]
    }

    # YouTube / Facebook (Horizontal)
    HORIZONTAL = {
        "width": 1920,
        "height": 1080,
        "fps": 30,
        "aspect_ratio": "16:9",
        "platforms": ["YouTube", "Facebook"]
    }

    # Instagram Post (Square)
    SQUARE = {
        "width": 1080,
        "height": 1080,
        "fps": 30,
        "aspect_ratio": "1:1",
        "platforms": ["Instagram Post", "Twitter"]
    }

    # Recommended durations for different platforms
    DURATIONS = {
        "TikTok": (15, 60),  # 15-60 seconds optimal
        "Instagram Reels": (15, 90),  # 15-90 seconds
        "YouTube Shorts": (15, 60),  # Up to 60 seconds
        "YouTube": (60, 600),  # 1-10 minutes optimal
    }

class TextStyles:
    """Text styling configurations for video overlays"""

    BOLD_TITLE = {
        "fontsize": 70,
        "color": "white",
        "font": "Arial-Bold",
        "stroke_color": "black",
        "stroke_width": 3,
        "method": "caption"
    }

    SUBTITLE = {
        "fontsize": 50,
        "color": "white",
        "font": "Arial",
        "stroke_color": "black",
        "stroke_width": 2,
        "method": "caption"
    }

    VIRAL_HOOK = {
        "fontsize": 80,
        "color": "yellow",
        "font": "Arial-Bold",
        "stroke_color": "red",
        "stroke_width": 4,
        "method": "caption"
    }

class ColorSchemes:
    """Popular color schemes for social media videos"""

    VIBRANT = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A", "#98D8C8"]
    DARK_MODE = ["#1a1a2e", "#16213e", "#0f3460", "#e94560", "#f39c12"]
    PASTEL = ["#FFB6C1", "#B0E0E6", "#DDA0DD", "#F0E68C", "#E0BBE4"]
    NEON = ["#FF00FF", "#00FFFF", "#FFFF00", "#FF1493", "#00FF00"]
    PROFESSIONAL = ["#2C3E50", "#3498DB", "#E74C3C", "#ECF0F1", "#95A5A6"]
