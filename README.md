# Video Photo Creator

A Python tool for creating videos from static images with music overlay. Perfect for creating slideshows, presentations, or social media content.

## Features

- 🖼️ **Image Compression**: Automatically compresses image height by specified percentage
- 🎵 **Music Overlay**: Adds audio tracks to videos with precise synchronization
- ⚙️ **Flexible Configuration**: Command-line parameters for custom settings
- 🎬 **Multiple Formats**: Supports various image and audio formats
- 🔧 **H.264 Compatible**: Ensures video compatibility across platforms

## Installation

### Prerequisites

- Python 3.7+
- FFmpeg

### Setup

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/video-photo-creator.git
cd video-photo-creator
```

2. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

3. **Install FFmpeg:**

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
Download from [FFmpeg official website](https://ffmpeg.org/download.html)

## Usage

### Basic Usage

```bash
python3 video_creator.py -i <image_file> -a <audio_file>
```

### Examples

```bash
# Create video with default settings (55% compression, full audio duration)
python3 video_creator.py -i photo.jpg -a music.mp3

# Custom compression and output file
python3 video_creator.py -i photo.jpg -a music.mp3 -c 60 -o output.mp4

# Fixed duration video (30 seconds)
python3 video_creator.py -i photo.jpg -a music.mp3 -d 30

# Full customization
python3 video_creator.py -i photo.jpg -a music.mp3 -c 40 -d 60 -o my_video.mp4
```

### Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `-i, --image` | Input image file path | Required |
| `-a, --audio` | Input audio file path | Required |
| `-o, --output` | Output video file path | `final_video_with_music.mp4` |
| `-c, --compression` | Image height compression percentage (0-100) | `55` |
| `-d, --duration` | Video duration in seconds | Audio duration |
| `--temp-dir` | Directory for temporary files | Current directory |

### Run Examples

Execute the provided examples script:

```bash
chmod +x examples.sh
./examples.sh
```

## Supported Formats

### Input Images
- JPEG (.jpg, .jpeg)
- PNG (.png)
- GIF (.gif)
- BMP (.bmp)
- TIFF (.tiff)

### Input Audio
- MP3 (.mp3)
- WAV (.wav)
- FLAC (.flac)
- AAC (.aac)
- OGG (.ogg)
- M4A (.m4a)

### Output Video
- MP4 (.mp4) - H.264 codec

## How It Works

1. **Image Processing**: Resizes image to specified compression ratio while maintaining aspect ratio
2. **Audio Analysis**: Determines audio duration using FFprobe
3. **Video Generation**: Creates video using FFmpeg with image loop and audio overlay
4. **Cleanup**: Removes temporary files automatically

## Output Specifications

- **Video Codec**: H.264
- **Audio Codec**: AAC
- **Frame Rate**: 25 fps
- **Pixel Format**: yuv420p (compatible with most players)
- **Resolution**: Maintains original width, height adjusted by compression percentage

## Error Handling

The script includes comprehensive error handling:
- Validates input file existence
- Checks parameter ranges
- Provides clear error messages
- Cleans up temporary files on errors

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- FFmpeg for video processing capabilities
- Pillow for image manipulation
- Python community for excellent libraries
