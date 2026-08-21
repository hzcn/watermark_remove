"""
Quick test script for watermark removal
Usage: python test_single_image.py <input_image_path> [output_path]
"""

import sys
import cv2
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.watermark_remover import WatermarkRemover


def test_image(input_path, output_path=None, method='inpainting', width=200, height=80):
    """
    Test watermark removal on a single image
    
    Args:
        input_path: Path to input image
        output_path: Path to save output (default: input_name_removed.ext)
        method: Removal method
        width: Watermark width
        height: Watermark height
    """
    print(f"🔍 Reading image: {input_path}")
    image = cv2.imread(input_path)
    
    if image is None:
        print(f"❌ Error: Could not read image from {input_path}")
        return False
    
    print(f"✓ Image loaded successfully")
    print(f"  Image size: {image.shape[1]}x{image.shape[0]}")
    print(f"  Watermark region: {width}x{height}")
    print(f"  Method: {method}")
    
    print(f"\n🎨 Processing with {method} method...")
    remover = WatermarkRemover(method=method)
    result = remover.remove_watermark_from_corner(image, region_width=width, region_height=height)
    
    if output_path is None:
        stem = Path(input_path).stem
        ext = Path(input_path).suffix
        output_path = f"{stem}_removed{ext}"
    
    print(f"\n💾 Saving result to: {output_path}")
    cv2.imwrite(output_path, result)
    
    print(f"✅ Success! Watermark removed and saved.")
    print(f"\n📊 Comparison:")
    print(f"  Original: {input_path}")
    print(f"  Result:   {output_path}")
    
    return True


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python test_single_image.py <input_image_path> [output_path] [method] [width] [height]")
        print("\nExample:")
        print("  python test_single_image.py halloween.jpg output.jpg inpainting 200 80")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    method = sys.argv[3] if len(sys.argv) > 3 else 'inpainting'
    width = int(sys.argv[4]) if len(sys.argv) > 4 else 200
    height = int(sys.argv[5]) if len(sys.argv) > 5 else 80
    
    test_image(input_path, output_path, method, width, height)
