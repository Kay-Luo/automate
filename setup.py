from setuptools import setup, find_packages

setup(
    name="social-video-generator",
    version="1.0.0",
    description="Automated video generation tool for social media content",
    author="Your Name",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "moviepy>=1.0.3",
        "pillow>=10.0.0",
        "numpy>=1.24.0",
        "gTTS>=2.3.0",
        "opencv-python>=4.8.0",
        "python-dotenv>=1.0.0",
        "requests>=2.31.0",
        "tqdm>=4.66.0",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "video-gen=video_generator.cli:main",
        ],
    },
)
