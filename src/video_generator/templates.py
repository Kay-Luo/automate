"""
Pre-built templates for popular social media video types
"""

from typing import List, Dict
from .generator import VideoGenerator


class SocialMediaTemplate:
    """Pre-built templates for popular social media content"""

    def __init__(self, generator: VideoGenerator = None):
        """
        Initialize template generator

        Args:
            generator: VideoGenerator instance (creates one if not provided)
        """
        self.generator = generator or VideoGenerator()

    def create_top_10_list(
        self,
        title: str,
        items: List[str],
        platform: str = "TikTok",
        output_filename: str = "top10_video.mp4"
    ) -> str:
        """
        Create a "Top 10" style list video (very popular on social media)

        Args:
            title: Video title/topic
            items: List of 10 items (or fewer)
            platform: Target platform (TikTok, YouTube, Instagram)
            output_filename: Output filename

        Returns:
            Path to generated video
        """
        format_type = "VERTICAL" if platform in ["TikTok", "Instagram Reels", "YouTube Shorts"] else "HORIZONTAL"

        # Create content list
        content = [title]
        for i, item in enumerate(items, 1):
            content.append(f"#{i}: {item}")
        content.append("Follow for more!")

        return self.generator.create_text_video(
            texts=content,
            duration_per_text=3.5,
            format_type=format_type,
            background_color="#1a1a2e",
            output_filename=output_filename
        )

    def create_did_you_know(
        self,
        facts: List[str],
        platform: str = "TikTok",
        output_filename: str = "facts_video.mp4"
    ) -> str:
        """
        Create a "Did You Know?" facts video

        Args:
            facts: List of interesting facts
            platform: Target platform
            output_filename: Output filename

        Returns:
            Path to generated video
        """
        format_type = "VERTICAL" if platform in ["TikTok", "Instagram Reels", "YouTube Shorts"] else "HORIZONTAL"

        content = ["DID YOU KNOW?"]
        for fact in facts:
            content.append(f"{fact}")
        content.append("Like & Follow for more facts!")

        return self.generator.create_viral_hook_video(
            hook_text="DID YOU KNOW?",
            main_content=facts + ["Follow for more amazing facts!"],
            format_type=format_type,
            output_filename=output_filename
        )

    def create_motivation_video(
        self,
        quotes: List[Dict[str, str]],
        platform: str = "Instagram",
        output_filename: str = "motivation_video.mp4"
    ) -> str:
        """
        Create a motivational quotes compilation

        Args:
            quotes: List of dicts with 'quote' and 'author' keys
            platform: Target platform
            output_filename: Output filename

        Returns:
            Path to generated video
        """
        format_type = "SQUARE" if platform == "Instagram" else "VERTICAL"

        # For simplicity, we'll use the first quote
        # In a full implementation, you'd compile multiple quotes
        if quotes:
            first_quote = quotes[0]
            return self.generator.create_quote_video(
                quote=first_quote.get("quote", ""),
                author=first_quote.get("author", "Unknown"),
                format_type=format_type,
                output_filename=output_filename
            )
        return ""

    def create_tutorial_steps(
        self,
        tutorial_title: str,
        steps: List[str],
        platform: str = "YouTube",
        output_filename: str = "tutorial_video.mp4"
    ) -> str:
        """
        Create a step-by-step tutorial video

        Args:
            tutorial_title: Tutorial title
            steps: List of tutorial steps
            platform: Target platform
            output_filename: Output filename

        Returns:
            Path to generated video
        """
        format_type = "HORIZONTAL" if platform == "YouTube" else "VERTICAL"

        content = [tutorial_title, "Here's how:"]
        for i, step in enumerate(steps, 1):
            content.append(f"Step {i}: {step}")
        content.append("That's it! Subscribe for more tutorials!")

        return self.generator.create_text_video(
            texts=content,
            duration_per_text=4.0,
            format_type=format_type,
            background_color="#2C3E50",
            output_filename=output_filename
        )

    def create_before_after(
        self,
        title: str,
        before_image: str,
        after_image: str,
        platform: str = "Instagram",
        output_filename: str = "before_after.mp4"
    ) -> str:
        """
        Create a before/after comparison video

        Args:
            title: Video title
            before_image: Path to "before" image
            after_image: Path to "after" image
            platform: Target platform
            output_filename: Output filename

        Returns:
            Path to generated video
        """
        format_type = "VERTICAL" if platform in ["TikTok", "Instagram Reels"] else "SQUARE"

        return self.generator.create_image_slideshow(
            image_paths=[before_image, after_image],
            duration_per_image=4.0,
            format_type=format_type,
            output_filename=output_filename,
            zoom_effect=True
        )

    def create_product_showcase(
        self,
        product_name: str,
        benefits: List[str],
        product_images: List[str],
        platform: str = "TikTok",
        output_filename: str = "product_video.mp4"
    ) -> str:
        """
        Create a product showcase video for affiliate marketing

        Args:
            product_name: Name of the product
            benefits: List of product benefits
            product_images: List of product image paths
            platform: Target platform
            output_filename: Output filename

        Returns:
            Path to generated video
        """
        format_type = "VERTICAL" if platform in ["TikTok", "Instagram Reels"] else "HORIZONTAL"

        content = [
            f"Introducing {product_name}!",
            "Here's why you need it:"
        ]
        content.extend(benefits)
        content.append("Link in bio!")

        # If we have images, create a slideshow; otherwise text video
        if product_images:
            return self.generator.create_image_slideshow(
                image_paths=product_images,
                duration_per_image=3.0,
                format_type=format_type,
                output_filename=output_filename
            )
        else:
            return self.generator.create_viral_hook_video(
                hook_text=f"Introducing {product_name}!",
                main_content=benefits + ["Get yours now - Link in bio!"],
                format_type=format_type,
                output_filename=output_filename
            )

    def create_life_hack(
        self,
        hack_title: str,
        instructions: List[str],
        platform: str = "TikTok",
        output_filename: str = "life_hack.mp4"
    ) -> str:
        """
        Create a life hack video

        Args:
            hack_title: Title of the life hack
            instructions: Step-by-step instructions
            platform: Target platform
            output_filename: Output filename

        Returns:
            Path to generated video
        """
        format_type = "VERTICAL"

        return self.generator.create_viral_hook_video(
            hook_text=f"LIFE HACK: {hack_title}",
            main_content=instructions + ["Try this and thank me later!"],
            format_type=format_type,
            output_filename=output_filename
        )

    def create_trending_topic(
        self,
        hook: str,
        talking_points: List[str],
        platform: str = "TikTok",
        output_filename: str = "trending_video.mp4"
    ) -> str:
        """
        Create a video about a trending topic

        Args:
            hook: Attention-grabbing hook
            talking_points: Main points to cover
            platform: Target platform
            output_filename: Output filename

        Returns:
            Path to generated video
        """
        format_type = "VERTICAL"

        return self.generator.create_viral_hook_video(
            hook_text=hook,
            main_content=talking_points,
            format_type=format_type,
            output_filename=output_filename
        )
