"""
Social Media Video Generator
Automated video creation tool for TikTok, Instagram Reels, YouTube Shorts, and more
"""

from .generator import VideoGenerator
from .templates import SocialMediaTemplate

__version__ = "1.0.0"
__all__ = ["VideoGenerator", "SocialMediaTemplate"]
