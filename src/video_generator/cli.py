"""
Command-line interface for video generation
"""

import argparse
import sys
from pathlib import Path

from .generator import VideoGenerator
from .templates import SocialMediaTemplate


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Generate automated videos for social media"
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Text video command
    text_parser = subparsers.add_parser("text", help="Create a text video")
    text_parser.add_argument("texts", nargs="+", help="Text content for video")
    text_parser.add_argument("--format", default="VERTICAL", choices=["VERTICAL", "HORIZONTAL", "SQUARE"])
    text_parser.add_argument("--output", default="text_video.mp4", help="Output filename")
    text_parser.add_argument("--duration", type=float, default=3.0, help="Duration per text (seconds)")

    # Top 10 template
    top10_parser = subparsers.add_parser("top10", help="Create a Top 10 list video")
    top10_parser.add_argument("title", help="Video title")
    top10_parser.add_argument("items", nargs="+", help="List items")
    top10_parser.add_argument("--platform", default="TikTok", help="Target platform")
    top10_parser.add_argument("--output", default="top10_video.mp4", help="Output filename")

    # Facts video template
    facts_parser = subparsers.add_parser("facts", help="Create a 'Did You Know?' video")
    facts_parser.add_argument("facts", nargs="+", help="List of facts")
    facts_parser.add_argument("--platform", default="TikTok", help="Target platform")
    facts_parser.add_argument("--output", default="facts_video.mp4", help="Output filename")

    # Quote video
    quote_parser = subparsers.add_parser("quote", help="Create a quote video")
    quote_parser.add_argument("quote", help="Quote text")
    quote_parser.add_argument("author", help="Quote author")
    quote_parser.add_argument("--format", default="SQUARE", choices=["VERTICAL", "HORIZONTAL", "SQUARE"])
    quote_parser.add_argument("--output", default="quote_video.mp4", help="Output filename")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Execute command
    generator = VideoGenerator(output_dir="output")
    template = SocialMediaTemplate(generator)

    try:
        if args.command == "text":
            print(f"Creating text video with {len(args.texts)} slides...")
            video_path = generator.create_text_video(
                texts=args.texts,
                duration_per_text=args.duration,
                format_type=args.format,
                output_filename=args.output
            )
            print(f"Video created: {video_path}")

        elif args.command == "top10":
            print(f"Creating Top 10 video: {args.title}")
            video_path = template.create_top_10_list(
                title=args.title,
                items=args.items,
                platform=args.platform,
                output_filename=args.output
            )
            print(f"Video created: {video_path}")

        elif args.command == "facts":
            print(f"Creating facts video with {len(args.facts)} facts...")
            video_path = template.create_did_you_know(
                facts=args.facts,
                platform=args.platform,
                output_filename=args.output
            )
            print(f"Video created: {video_path}")

        elif args.command == "quote":
            print(f"Creating quote video: {args.quote}")
            video_path = generator.create_quote_video(
                quote=args.quote,
                author=args.author,
                format_type=args.format,
                output_filename=args.output
            )
            print(f"Video created: {video_path}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
