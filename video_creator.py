#!/usr/bin/env python3
"""
Video Creator Script
Creates video from image with music overlay using command line parameters
"""

import cv2
import numpy as np
from PIL import Image
import os
import subprocess
import sys
import argparse

def compress_image_by_height(image_path, output_path, height_reduction_percent=55):
    """
    Compresses image height by specified percentage and makes dimensions even
    """
    # Open the image
    img = Image.open(image_path)
    
    # Get dimensions
    original_width, original_height = img.size
    
    # Calculate new height (reduce by specified percentage)
    new_height = int(original_height * (1 - height_reduction_percent / 100))
    
    # Make dimensions even (requirement for H.264)
    new_width = original_width if original_width % 2 == 0 else original_width - 1
    new_height = new_height if new_height % 2 == 0 else new_height - 1
    
    # Resize image while preserving proportions
    img_resized = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
    
    # Save compressed image
    img_resized.save(output_path, quality=95)
    
    print(f"Image compressed: {original_width}x{original_height} -> {new_width}x{new_height} pixels")
    return output_path

def get_audio_duration(audio_path):
    """
    Gets the duration of audio file using ffprobe
    """
    cmd = [
        'ffprobe',
        '-v', 'quiet',
        '-show_entries', 'format=duration',
        '-of', 'csv=p=0',
        audio_path
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        duration = float(result.stdout.strip())
        print(f"Audio duration: {duration:.2f} seconds")
        return duration
    except subprocess.CalledProcessError as e:
        print(f"Error getting audio duration: {e}")
        return 10.0  # Default fallback

def create_video_with_ffmpeg(image_path, audio_path, output_path, duration=None):
    """
    Creates video from image with music using ffmpeg
    """
    # Get audio duration if not specified
    if duration is None:
        duration = get_audio_duration(audio_path)
    
    # FFmpeg command to create video
    cmd = [
        'ffmpeg',
        '-loop', '1',  # Loop the image
        '-i', image_path,  # Input image
        '-i', audio_path,  # Input audio file
        '-c:v', 'libx264',  # Video codec
        '-c:a', 'aac',  # Audio codec
        '-shortest',  # Stop when shortest stream ends
        '-pix_fmt', 'yuv420p',  # Pixel format
        '-y',  # Overwrite output file
        output_path
    ]
    
    # Add duration parameter if specified
    if duration is not None:
        cmd.insert(-1, '-t')
        cmd.insert(-1, str(duration))
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(f"Video created: {output_path}")
        return output_path
    except subprocess.CalledProcessError as e:
        print(f"Error creating video: {e}")
        print(f"STDOUT: {e.stdout}")
        print(f"STDERR: {e.stderr}")
        return None

def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(
        description='Create video from image with music overlay',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s -i photo.jpg -a music.mp3
  %(prog)s -i photo.jpg -a music.mp3 -c 60 -o output.mp4
  %(prog)s -i photo.jpg -a music.mp3 -d 30
        """
    )
    
    parser.add_argument(
        '-i', '--image',
        required=True,
        help='Input image file path'
    )
    
    parser.add_argument(
        '-a', '--audio',
        required=True,
        help='Input audio file path'
    )
    
    parser.add_argument(
        '-o', '--output',
        default='final_video_with_music.mp4',
        help='Output video file path (default: final_video_with_music.mp4)'
    )
    
    parser.add_argument(
        '-c', '--compression',
        type=int,
        default=55,
        help='Image height compression percentage (default: 55)'
    )
    
    parser.add_argument(
        '-d', '--duration',
        type=float,
        help='Video duration in seconds (default: audio duration)'
    )
    
    parser.add_argument(
        '--temp-dir',
        default='.',
        help='Directory for temporary files (default: current directory)'
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    # Validate input files
    if not os.path.exists(args.image):
        print(f"Error: Image file '{args.image}' not found")
        sys.exit(1)
    
    if not os.path.exists(args.audio):
        print(f"Error: Audio file '{args.audio}' not found")
        sys.exit(1)
    
    # Validate compression percentage
    if args.compression < 0 or args.compression > 100:
        print("Error: Compression percentage must be between 0 and 100")
        sys.exit(1)
    
    # Validate duration if specified
    if args.duration is not None and args.duration <= 0:
        print("Error: Duration must be positive")
        sys.exit(1)
    
    # Temporary files
    compressed_image = os.path.join(args.temp_dir, "compressed_image.jpg")
    
    try:
        # 1. Compress image height by specified percentage
        print(f"1. Compressing image by {args.compression}%...")
        compress_image_by_height(args.image, compressed_image, args.compression)
        
        # 2. Create video with music
        print("2. Creating video with music...")
        create_video_with_ffmpeg(compressed_image, args.audio, args.output, args.duration)
        
        # Clean up temporary files
        if os.path.exists(compressed_image):
            os.remove(compressed_image)
        
        print(f"\n✅ Done! Final video: {args.output}")
        
    except Exception as e:
        print(f"Error: {e}")
        # Clean up temporary files in case of error
        if os.path.exists(compressed_image):
            os.remove(compressed_image)
        sys.exit(1)

if __name__ == "__main__":
    main()
