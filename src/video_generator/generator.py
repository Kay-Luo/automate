"""
Core video generation engine
"""

import os
from typing import List, Tuple, Optional, Dict
from pathlib import Path
import random

from moviepy.editor import (
    VideoClip, ImageClip, TextClip, CompositeVideoClip,
    concatenate_videoclips, ColorClip, AudioFileClip
)
from moviepy.video.fx import fadein, fadeout, resize
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

from .config import VideoConfig, TextStyles, ColorSchemes


class VideoGenerator:
    """Main class for generating automated social media videos"""

    def __init__(self, output_dir: str = "output"):
        """
        Initialize the video generator

        Args:
            output_dir: Directory to save generated videos
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

    def create_text_video(
        self,
        texts: List[str],
        duration_per_text: float = 3.0,
        format_type: str = "VERTICAL",
        background_color: str = "#1a1a2e",
        text_style: str = "BOLD_TITLE",
        output_filename: str = "text_video.mp4",
        add_transitions: bool = True
    ) -> str:
        """
        Create a video with text overlays

        Args:
            texts: List of text strings to display
            duration_per_text: How long each text appears (seconds)
            format_type: Video format (VERTICAL, HORIZONTAL, SQUARE)
            background_color: Background color hex code
            text_style: Text styling preset
            output_filename: Name of output video file
            add_transitions: Whether to add fade transitions

        Returns:
            Path to the generated video
        """
        config = getattr(VideoConfig, format_type)
        width, height = config["width"], config["height"]
        fps = config["fps"]

        clips = []

        for i, text in enumerate(texts):
            # Create background
            bg_clip = ColorClip(
                size=(width, height),
                color=self._hex_to_rgb(background_color),
                duration=duration_per_text
            )

            # Create text clip
            text_clip = TextClip(
                text,
                fontsize=getattr(TextStyles, text_style)["fontsize"],
                color=getattr(TextStyles, text_style)["color"],
                font=getattr(TextStyles, text_style)["font"],
                stroke_color=getattr(TextStyles, text_style).get("stroke_color"),
                stroke_width=getattr(TextStyles, text_style).get("stroke_width", 0),
                size=(width * 0.9, None),
                method='caption',
                align='center'
            ).set_duration(duration_per_text).set_position('center')

            # Composite video
            composite = CompositeVideoClip([bg_clip, text_clip])

            # Add transitions
            if add_transitions:
                composite = composite.fx(fadein, 0.5).fx(fadeout, 0.5)

            clips.append(composite)

        # Concatenate all clips
        final_video = concatenate_videoclips(clips, method="compose")

        # Export video
        output_path = self.output_dir / output_filename
        final_video.write_videofile(
            str(output_path),
            fps=fps,
            codec='libx264',
            audio_codec='aac'
        )

        return str(output_path)

    def create_image_slideshow(
        self,
        image_paths: List[str],
        duration_per_image: float = 3.0,
        format_type: str = "VERTICAL",
        output_filename: str = "slideshow.mp4",
        add_transitions: bool = True,
        zoom_effect: bool = True,
        background_music: Optional[str] = None
    ) -> str:
        """
        Create a slideshow video from images

        Args:
            image_paths: List of paths to images
            duration_per_image: Duration for each image (seconds)
            format_type: Video format (VERTICAL, HORIZONTAL, SQUARE)
            output_filename: Name of output video file
            add_transitions: Whether to add fade transitions
            zoom_effect: Whether to add Ken Burns zoom effect
            background_music: Path to background music file (optional)

        Returns:
            Path to the generated video
        """
        config = getattr(VideoConfig, format_type)
        width, height = config["width"], config["height"]
        fps = config["fps"]

        clips = []

        for img_path in image_paths:
            # Load and resize image to fit
            img_clip = ImageClip(img_path).set_duration(duration_per_image)

            # Resize to fit the frame while maintaining aspect ratio
            img_clip = img_clip.resize(height=height)

            # Center crop if needed
            if img_clip.w > width:
                x_center = img_clip.w / 2
                x1 = x_center - width / 2
                img_clip = img_clip.crop(x1=x1, width=width)

            # Add zoom effect (Ken Burns)
            if zoom_effect:
                img_clip = self._add_zoom_effect(img_clip, duration_per_image)

            # Add transitions
            if add_transitions:
                img_clip = img_clip.fx(fadein, 0.5).fx(fadeout, 0.5)

            clips.append(img_clip)

        # Concatenate all clips
        final_video = concatenate_videoclips(clips, method="compose")

        # Add background music if provided
        if background_music and os.path.exists(background_music):
            audio = AudioFileClip(background_music)
            # Loop audio if it's shorter than video
            if audio.duration < final_video.duration:
                audio = audio.loop(duration=final_video.duration)
            else:
                audio = audio.subclip(0, final_video.duration)
            final_video = final_video.set_audio(audio)

        # Export video
        output_path = self.output_dir / output_filename
        final_video.write_videofile(
            str(output_path),
            fps=fps,
            codec='libx264',
            audio_codec='aac'
        )

        return str(output_path)

    def create_viral_hook_video(
        self,
        hook_text: str,
        main_content: List[str],
        format_type: str = "VERTICAL",
        output_filename: str = "viral_video.mp4"
    ) -> str:
        """
        Create a video with a viral hook followed by content
        Perfect for attention-grabbing social media videos

        Args:
            hook_text: Attention-grabbing opening text
            main_content: List of main content texts
            format_type: Video format
            output_filename: Output filename

        Returns:
            Path to the generated video
        """
        config = getattr(VideoConfig, format_type)
        width, height = config["width"], config["height"]
        fps = config["fps"]

        clips = []

        # Hook clip (3 seconds, eye-catching)
        hook_bg = ColorClip(
            size=(width, height),
            color=self._hex_to_rgb("#FF1493"),  # Hot pink
            duration=3.0
        )

        hook_txt = TextClip(
            hook_text,
            fontsize=90,
            color="yellow",
            font="Arial-Bold",
            stroke_color="black",
            stroke_width=5,
            size=(width * 0.9, None),
            method='caption',
            align='center'
        ).set_duration(3.0).set_position('center')

        hook_composite = CompositeVideoClip([hook_bg, hook_txt])
        clips.append(hook_composite.fx(fadein, 0.3))

        # Content clips
        colors = ColorSchemes.VIBRANT
        for i, text in enumerate(main_content):
            bg_color = colors[i % len(colors)]
            bg_clip = ColorClip(
                size=(width, height),
                color=self._hex_to_rgb(bg_color),
                duration=4.0
            )

            text_clip = TextClip(
                text,
                fontsize=60,
                color="white",
                font="Arial-Bold",
                stroke_color="black",
                stroke_width=3,
                size=(width * 0.9, None),
                method='caption',
                align='center'
            ).set_duration(4.0).set_position('center')

            composite = CompositeVideoClip([bg_clip, text_clip])
            composite = composite.fx(fadein, 0.5).fx(fadeout, 0.5)
            clips.append(composite)

        # Concatenate all clips
        final_video = concatenate_videoclips(clips, method="compose")

        # Export video
        output_path = self.output_dir / output_filename
        final_video.write_videofile(
            str(output_path),
            fps=fps,
            codec='libx264',
            audio_codec='aac'
        )

        return str(output_path)

    def create_quote_video(
        self,
        quote: str,
        author: str,
        background_image: Optional[str] = None,
        format_type: str = "SQUARE",
        output_filename: str = "quote_video.mp4",
        duration: float = 5.0
    ) -> str:
        """
        Create a motivational quote video

        Args:
            quote: The quote text
            author: Quote author
            background_image: Path to background image (optional)
            format_type: Video format
            output_filename: Output filename
            duration: Video duration

        Returns:
            Path to the generated video
        """
        config = getattr(VideoConfig, format_type)
        width, height = config["width"], config["height"]
        fps = config["fps"]

        # Create background
        if background_image and os.path.exists(background_image):
            bg = ImageClip(background_image).set_duration(duration)
            bg = bg.resize(height=height)
            if bg.w > width:
                x_center = bg.w / 2
                x1 = x_center - width / 2
                bg = bg.crop(x1=x1, width=width)
            # Add blur effect for text readability
            bg = bg.fl_image(lambda img: self._blur_image(img))
        else:
            bg = ColorClip(
                size=(width, height),
                color=self._hex_to_rgb("#2C3E50"),
                duration=duration
            )

        # Create quote text
        quote_clip = TextClip(
            f'"{quote}"',
            fontsize=60,
            color="white",
            font="Arial",
            size=(width * 0.85, None),
            method='caption',
            align='center'
        ).set_duration(duration).set_position(('center', height * 0.35))

        # Create author text
        author_clip = TextClip(
            f"- {author}",
            fontsize=40,
            color="lightgray",
            font="Arial-Italic",
        ).set_duration(duration).set_position(('center', height * 0.7))

        # Composite
        final_video = CompositeVideoClip([bg, quote_clip, author_clip])
        final_video = final_video.fx(fadein, 0.5).fx(fadeout, 0.5)

        # Export
        output_path = self.output_dir / output_filename
        final_video.write_videofile(
            str(output_path),
            fps=fps,
            codec='libx264',
            audio_codec='aac'
        )

        return str(output_path)

    # Helper methods
    def _hex_to_rgb(self, hex_color: str) -> Tuple[int, int, int]:
        """Convert hex color to RGB tuple"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def _add_zoom_effect(self, clip, duration: float):
        """Add Ken Burns zoom effect to clip"""
        def zoom(t):
            factor = 1 + 0.1 * (t / duration)  # Zoom from 1.0 to 1.1
            return factor

        return clip.resize(lambda t: zoom(t))

    def _blur_image(self, img):
        """Apply blur effect to numpy array image"""
        pil_img = Image.fromarray(img)
        blurred = pil_img.filter(ImageFilter.GaussianBlur(radius=5))
        # Darken the image
        enhancer = blurred.point(lambda p: p * 0.6)
        return np.array(enhancer)
