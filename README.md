# Social Media Video Generator

Automate your social media content creation and start earning money with viral videos! This tool helps you generate professional videos for TikTok, Instagram Reels, YouTube Shorts, and more.

## Features

- **Multiple Video Formats**: Support for TikTok (9:16), YouTube (16:9), Instagram Square (1:1)
- **Pre-built Templates**: Top 10 lists, facts videos, tutorials, life hacks, product showcases
- **Text-to-Video**: Create engaging text-based videos with animations
- **Image Slideshows**: Convert images into dynamic videos with zoom effects
- **Viral Hooks**: Attention-grabbing opening sequences
- **Quote Videos**: Motivational content for Instagram
- **Customizable Styles**: Multiple color schemes and text styles
- **Transitions**: Smooth fade effects and Ken Burns zoom
- **Background Music**: Add audio tracks to your videos

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- FFmpeg (for video processing)

### Install FFmpeg

**On Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**On macOS:**
```bash
brew install ffmpeg
```

**On Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH

### Install the Package

```bash
# Clone or navigate to the repository
cd /path/to/automate

# Install dependencies
pip install -r requirements.txt

# Or install in development mode
pip install -e .
```

## Quick Start

### 1. Basic Text Video

Create a simple text-based video for TikTok:

```python
from video_generator import VideoGenerator

generator = VideoGenerator(output_dir="output")

texts = [
    "5 Ways to Make Money Online",
    "1. Start a YouTube Channel",
    "2. Freelance Your Skills",
    "3. Sell Digital Products",
    "4. Affiliate Marketing",
    "5. Create Online Courses",
    "Follow for more tips!"
]

video_path = generator.create_text_video(
    texts=texts,
    duration_per_text=3.0,
    format_type="VERTICAL",  # For TikTok/Reels/Shorts
    output_filename="money_tips.mp4"
)

print(f"Video created: {video_path}")
```

### 2. Using Templates

Use pre-built templates for quick content creation:

```python
from video_generator.templates import SocialMediaTemplate

template = SocialMediaTemplate()

# Create a Top 10 video
video_path = template.create_top_10_list(
    title="Top 10 Side Hustles",
    items=[
        "Freelance Writing",
        "Social Media Management",
        "Dropshipping",
        "Content Creation",
        # ... more items
    ],
    platform="TikTok",
    output_filename="top10_hustles.mp4"
)
```

### 3. Viral Hook Video

Create attention-grabbing content:

```python
generator = VideoGenerator()

video_path = generator.create_viral_hook_video(
    hook_text="This Made Me $10,000!",
    main_content=[
        "I started with $0",
        "Here's what I did:",
        "Step 1: Found a profitable niche",
        "Step 2: Created valuable content",
        "Step 3: Scaled with consistency",
        "You can do this too!"
    ],
    format_type="VERTICAL",
    output_filename="viral_income.mp4"
)
```

## Video Formats

### Vertical (9:16) - TikTok, Instagram Reels, YouTube Shorts
```python
format_type="VERTICAL"  # 1080x1920
```

### Horizontal (16:9) - YouTube, Facebook
```python
format_type="HORIZONTAL"  # 1920x1080
```

### Square (1:1) - Instagram Posts, Twitter
```python
format_type="SQUARE"  # 1080x1080
```

## Available Templates

### 1. Top 10 Lists
Perfect for listicles and ranking videos:
```python
template.create_top_10_list(title, items, platform)
```

### 2. Did You Know? Facts
Educational content that gets views:
```python
template.create_did_you_know(facts, platform)
```

### 3. Tutorials
Step-by-step guides:
```python
template.create_tutorial_steps(title, steps, platform)
```

### 4. Life Hacks
Quick tips and tricks:
```python
template.create_life_hack(hack_title, instructions, platform)
```

### 5. Product Showcases
Perfect for affiliate marketing:
```python
template.create_product_showcase(product_name, benefits, images, platform)
```

### 6. Quote Videos
Motivational content:
```python
generator.create_quote_video(quote, author, format_type)
```

## Monetization Strategies

### 1. TikTok Creator Fund
- Post consistently (3-5 videos daily)
- Focus on viral niches: facts, life hacks, money tips
- Engage with comments and trends
- Reach 10k followers for monetization

### 2. YouTube Shorts Partner Program
- Create shorts from your generated videos
- Focus on watch time and engagement
- Monetize with ads once eligible
- Cross-promote long-form content

### 3. Affiliate Marketing
- Use product showcase templates
- Add affiliate links in bio/description
- Promote products relevant to your niche
- Track conversions and optimize

### 4. Instagram Reels
- Build a following with consistent content
- Partner with brands for sponsorships
- Sell your own products/services
- Use "Link in Bio" for affiliate links

### 5. Content Automation Business
- Offer video creation services on Fiverr
- Manage social media for clients
- Create content packages
- Sell video templates

## Best Practices for Going Viral

### Content Strategy
1. **Hook viewers in 3 seconds** - Use viral hooks
2. **Post consistently** - Aim for 2-3 videos daily
3. **Follow trends** - Adapt popular formats
4. **Engage with comments** - Build community
5. **Use trending sounds** - On TikTok/Reels
6. **Add captions** - Increase accessibility
7. **Test different niches** - Find what works

### Optimal Video Length
- **TikTok**: 15-60 seconds
- **Instagram Reels**: 15-90 seconds
- **YouTube Shorts**: 15-60 seconds
- **YouTube**: 8-15 minutes (for long-form)

### Hashtag Strategy
Use 3-5 relevant hashtags:
- Trending hashtags
- Niche-specific tags
- Broad reach tags
- Brand/content tags

## Examples

Run the example scripts to see the tool in action:

```bash
# Basic text video
python examples/basic_text_video.py

# Viral hook video
python examples/viral_hook_video.py

# Multiple templates
python examples/template_examples.py

# Quote videos
python examples/quote_video.py
```

## Customization

### Text Styles
Available in `config.py`:
- `BOLD_TITLE` - Bold, large text
- `SUBTITLE` - Smaller subtitle text
- `VIRAL_HOOK` - Eye-catching yellow/red style

### Color Schemes
- `VIBRANT` - Bright, colorful
- `DARK_MODE` - Dark, modern
- `PASTEL` - Soft, gentle
- `NEON` - Bold, neon colors
- `PROFESSIONAL` - Clean, business-like

## Advanced Features

### Add Background Music
```python
generator.create_image_slideshow(
    image_paths=images,
    background_music="path/to/music.mp3"
)
```

### Ken Burns Zoom Effect
```python
generator.create_image_slideshow(
    image_paths=images,
    zoom_effect=True  # Adds cinematic zoom
)
```

### Custom Transitions
```python
generator.create_text_video(
    texts=texts,
    add_transitions=True  # Fade in/out
)
```

## Troubleshooting

### FFmpeg Not Found
Make sure FFmpeg is installed and in your PATH:
```bash
ffmpeg -version
```

### Memory Issues
Reduce video quality or process fewer clips at once:
```python
# In generator.py, reduce fps or resolution
```

### Slow Rendering
Video rendering is CPU-intensive. Be patient or:
- Use a faster machine
- Reduce video duration
- Lower resolution (not recommended for quality)

## Content Ideas (High Engagement Niches)

1. **Money Making Tips**
   - Side hustles
   - Passive income
   - Investment tips

2. **Life Hacks**
   - Cleaning tips
   - Organization hacks
   - Time-saving tricks

3. **Interesting Facts**
   - Science facts
   - History trivia
   - Psychology facts

4. **Motivation**
   - Success quotes
   - Morning routines
   - Productivity tips

5. **Product Reviews**
   - Tech gadgets
   - Amazon finds
   - Trending products

6. **Tutorials**
   - How-to guides
   - Skill development
   - Software tips

## Legal Considerations

- **Music**: Use royalty-free music or TikTok's library
- **Images**: Use your own or royalty-free stock images
- **Content**: Create original content or properly attribute sources
- **Affiliate Links**: Disclose affiliate relationships (#ad, #affiliate)

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## License

MIT License - Feel free to use this for personal or commercial projects.

## Support

For questions or issues, please open an issue on GitHub.

---

**Ready to start earning?** Generate your first video and post it today!

Remember: Consistency is key. Post daily, engage with your audience, and iterate based on what works.

Good luck with your content creation journey!
