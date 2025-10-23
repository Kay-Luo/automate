"""
Create motivational quote videos for Instagram
"""

from video_generator import VideoGenerator

def main():
    generator = VideoGenerator(output_dir="output")

    # List of motivational quotes
    quotes = [
        {
            "quote": "The only way to do great work is to love what you do",
            "author": "Steve Jobs"
        },
        {
            "quote": "Success is not final, failure is not fatal: it is the courage to continue that counts",
            "author": "Winston Churchill"
        },
        {
            "quote": "Believe you can and you're halfway there",
            "author": "Theodore Roosevelt"
        }
    ]

    print("Creating quote videos...\n")

    for i, quote_data in enumerate(quotes, 1):
        video_path = generator.create_quote_video(
            quote=quote_data["quote"],
            author=quote_data["author"],
            format_type="SQUARE",  # Perfect for Instagram
            output_filename=f"quote_{i}.mp4",
            duration=6.0
        )
        print(f"Quote video {i} created: {video_path}")

    print("\nAll quote videos created successfully!")
    print("Perfect for Instagram posts and stories!")

if __name__ == "__main__":
    main()
