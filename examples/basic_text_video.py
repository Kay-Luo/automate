"""
Basic example: Create a simple text-based video for TikTok
"""

from video_generator import VideoGenerator

def main():
    # Initialize the generator
    generator = VideoGenerator(output_dir="output")

    # Create a simple motivational video
    texts = [
        "3 Steps to Success",
        "1. Set Clear Goals",
        "2. Take Consistent Action",
        "3. Never Give Up",
        "Follow for more tips!"
    ]

    print("Generating video...")
    video_path = generator.create_text_video(
        texts=texts,
        duration_per_text=3.0,
        format_type="VERTICAL",  # Perfect for TikTok/Reels/Shorts
        background_color="#1a1a2e",
        text_style="BOLD_TITLE",
        output_filename="success_tips.mp4",
        add_transitions=True
    )

    print(f"Video created successfully: {video_path}")
    print("Upload this to TikTok, Instagram Reels, or YouTube Shorts!")

if __name__ == "__main__":
    main()
