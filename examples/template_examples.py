"""
Examples using pre-built templates for quick video creation
"""

from video_generator import VideoGenerator
from video_generator.templates import SocialMediaTemplate

def create_top_10_video():
    """Create a Top 10 list video"""
    template = SocialMediaTemplate()

    video_path = template.create_top_10_list(
        title="Top 10 Side Hustles in 2024",
        items=[
            "Freelance Writing",
            "Social Media Management",
            "Online Tutoring",
            "Dropshipping",
            "Affiliate Marketing",
            "Content Creation",
            "Virtual Assistant",
            "Print on Demand",
            "Stock Photography",
            "YouTube Channel"
        ],
        platform="TikTok",
        output_filename="top10_side_hustles.mp4"
    )

    print(f"Top 10 video created: {video_path}")

def create_facts_video():
    """Create a 'Did You Know?' facts video"""
    template = SocialMediaTemplate()

    facts = [
        "Honey never spoils - it's been found in ancient tombs",
        "Octopuses have 3 hearts",
        "Bananas are berries, but strawberries aren't",
        "Venus is the only planet that spins clockwise",
        "A day on Venus is longer than its year"
    ]

    video_path = template.create_did_you_know(
        facts=facts,
        platform="TikTok",
        output_filename="amazing_facts.mp4"
    )

    print(f"Facts video created: {video_path}")

def create_tutorial_video():
    """Create a tutorial video"""
    template = SocialMediaTemplate()

    video_path = template.create_tutorial_steps(
        tutorial_title="How to Go Viral on TikTok",
        steps=[
            "Find trending sounds",
            "Create unique content",
            "Post consistently",
            "Engage with comments",
            "Use trending hashtags",
            "Hook viewers in 3 seconds"
        ],
        platform="YouTube",
        output_filename="tiktok_tutorial.mp4"
    )

    print(f"Tutorial video created: {video_path}")

def create_life_hack_video():
    """Create a life hack video"""
    template = SocialMediaTemplate()

    video_path = template.create_life_hack(
        hack_title="Keep Bananas Fresh Longer",
        instructions=[
            "Separate bananas from the bunch",
            "Wrap the stems in plastic wrap",
            "Store in a cool, dark place",
            "They'll last 3-5 days longer!"
        ],
        platform="TikTok",
        output_filename="banana_hack.mp4"
    )

    print(f"Life hack video created: {video_path}")

def create_product_showcase():
    """Create a product showcase for affiliate marketing"""
    template = SocialMediaTemplate()

    video_path = template.create_product_showcase(
        product_name="Smart Water Bottle",
        benefits=[
            "Tracks your water intake",
            "Glows to remind you to drink",
            "Syncs with your phone",
            "BPA-free and eco-friendly",
            "30-day money-back guarantee"
        ],
        product_images=[],  # Add actual product images here
        platform="TikTok",
        output_filename="product_showcase.mp4"
    )

    print(f"Product showcase created: {video_path}")

def main():
    """Run all template examples"""
    print("Creating videos from templates...\n")

    print("1. Creating Top 10 video...")
    create_top_10_video()

    print("\n2. Creating facts video...")
    create_facts_video()

    print("\n3. Creating tutorial video...")
    create_tutorial_video()

    print("\n4. Creating life hack video...")
    create_life_hack_video()

    print("\n5. Creating product showcase...")
    create_product_showcase()

    print("\nAll videos created successfully!")
    print("Check the 'output' folder for your videos.")

if __name__ == "__main__":
    main()
