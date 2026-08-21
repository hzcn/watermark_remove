"""
Batch processor module - process multiple images at once
"""

import os
import cv2
import json
from pathlib import Path
from typing import List, Dict, Optional
from .core import WatermarkRemover


class BatchProcessor:
    """Process multiple images for watermark removal"""
    
    def __init__(
        self,
        method: str = 'inpainting',
        region_width: int = 200,
        region_height: int = 80,
    ):
        """
        Initialize batch processor
        
        Args:
            method: Removal method
            region_width: Watermark region width
            region_height: Watermark region height
        """
        self.remover = WatermarkRemover(method=method)
        self.region_width = region_width
        self.region_height = region_height
        self.processed_count = 0
        self.failed_count = 0
        self.results = []
    
    def process_directory(
        self,
        input_dir: str,
        output_dir: str,
        extensions: List[str] = None,
        recursive: bool = False,
        save_log: bool = True
    ) -> Dict:
        """
        Process all images in a directory
        
        Args:
            input_dir: Input directory path
            output_dir: Output directory path
            extensions: File extensions to process (default: .jpg, .png, .jpeg, .bmp)
            recursive: Process subdirectories
            save_log: Save processing log to JSON
            
        Returns:
            Dictionary with processing results
        """
        if extensions is None:
            extensions = ['.jpg', '.jpeg', '.png', '.bmp']
        
        # Create output directory
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        # Get image files
        input_path = Path(input_dir)
        
        if recursive:
            image_files = []
            for ext in extensions:
                image_files.extend(input_path.rglob(f'*{ext}'))
                image_files.extend(input_path.rglob(f'*{ext.upper()}'))
        else:
            image_files = []
            for ext in extensions:
                image_files.extend(input_path.glob(f'*{ext}'))
                image_files.extend(input_path.glob(f'*{ext.upper()}'))
        
        image_files = list(set(image_files))  # Remove duplicates
        
        print(f"Found {len(image_files)} images to process")
        
        self.processed_count = 0
        self.failed_count = 0
        self.results = []
        
        for idx, image_path in enumerate(image_files, 1):
            print(f"[{idx}/{len(image_files)}] Processing: {image_path.name}")
            success = self.process_image(
                str(image_path),
                output_dir,
                preserve_structure=recursive
            )
            
            if success:
                self.processed_count += 1
            else:
                self.failed_count += 1
        
        # Save log if requested
        if save_log:
            log_file = os.path.join(output_dir, 'processing_log.json')
            self._save_log(log_file)
        
        return self.get_summary()
    
    def process_image(
        self,
        image_path: str,
        output_dir: str,
        output_filename: Optional[str] = None,
        preserve_structure: bool = False
    ) -> bool:
        """
        Process single image
        
        Args:
            image_path: Path to input image
            output_dir: Output directory
            output_filename: Custom output filename
            preserve_structure: Preserve input directory structure
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Read image
            image = cv2.imread(image_path)
            if image is None:
                raise ValueError(f"Could not read image: {image_path}")
            
            # Remove watermark
            result = self.remover.remove_watermark_from_corner(
                image,
                region_width=self.region_width,
                region_height=self.region_height
            )
            
            # Determine output path
            if output_filename:
                output_path = os.path.join(output_dir, output_filename)
            else:
                input_name = Path(image_path).stem
                input_ext = Path(image_path).suffix
                output_filename = f"{input_name}_removed{input_ext}"
                output_path = os.path.join(output_dir, output_filename)
            
            # Create subdirectories if needed
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            
            # Save result
            cv2.imwrite(output_path, result)
            
            self.results.append({
                'input': image_path,
                'output': output_path,
                'status': 'success'
            })
            
            return True
            
        except Exception as e:
            self.results.append({
                'input': image_path,
                'error': str(e),
                'status': 'failed'
            })
            print(f"  Error: {str(e)}")
            return False
    
    def _save_log(self, log_file: str) -> None:
        """Save processing log to JSON file"""
        log_data = {
            'summary': self.get_summary(),
            'results': self.results
        }
        
        with open(log_file, 'w') as f:
            json.dump(log_data, f, indent=2)
        
        print(f"Log saved to: {log_file}")
    
    def get_summary(self) -> Dict:
        """Get processing summary"""
        return {
            'total': self.processed_count + self.failed_count,
            'processed': self.processed_count,
            'failed': self.failed_count,
            'success_rate': (
                self.processed_count / (self.processed_count + self.failed_count)
                if (self.processed_count + self.failed_count) > 0 else 0
            )
        }
