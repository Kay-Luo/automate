"""
Create a viral hook video to grab attention on social media
"""

from video_generator import VideoGenerator

def main():
    generator = VideoGenerator(output_dir="output")

    # Create attention-grabbing content
    hook = "This Changed My Life!"

    content = [
        "I discovered these 5 secrets",
        "And my income doubled",
        "Here's what I learned:",
        "1. Wake up early",
        "2. Read daily",
        "3. Network constantly",
        "4. Invest wisely",
        "5. Stay consistent",
        "Which one will you try first?",
        "Follow for more!"
    ]

    print("Creating viral video...")
    video_path = generator.create_viral_hook_video(
        hook_text=hook,
        main_content=content,
        format_type="VERTICAL",
        output_filename="viral_secrets.mp4"
    )

    print(f"Viral video created: {video_path}")
    print("This format is perfect for high engagement!")

if __name__ == "__main__":
    main()
