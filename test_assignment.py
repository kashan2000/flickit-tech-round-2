"""
Test script for the juggling analysis interview assignment.
This script can generate a simple test video and verify the assignment works.
"""

import cv2
import numpy as np
import os
import argparse

def create_simple_test_video(output_path="test_video.mp4", duration=5, fps=30):
    """
    Create a simple test video with a moving person-like shape and bouncing ball.
    This is just for testing if no real juggling video is available.
    """
    print(f"Creating test video: {output_path}")
    
    width, height = 640, 480
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    total_frames = duration * fps
    
    for frame_num in range(total_frames):
        # Create a blank frame
        frame = np.ones((height, width, 3), dtype=np.uint8) * 50  # Dark gray background
        
        # Add some "floor" lines for perspective
        cv2.line(frame, (0, height-50), (width, height-50), (100, 100, 100), 2)
        cv2.line(frame, (0, height-100), (width, height-100), (80, 80, 80), 1)
        
        # Create a simple "person" (rectangle with head circle)
        person_x = width // 2 + int(20 * np.sin(frame_num * 0.1))  # Slight swaying
        person_y = height - 150
        person_w, person_h = 60, 120
        
        # Person body (rectangle)
        cv2.rectangle(frame, 
                     (person_x - person_w//2, person_y - person_h), 
                     (person_x + person_w//2, person_y), 
                     (0, 150, 0), -1)
        
        # Person head (circle)
        cv2.circle(frame, (person_x, person_y - person_h - 20), 20, (0, 180, 0), -1)
        
        # Create bouncing ball
        ball_progress = (frame_num % 60) / 60.0  # Complete cycle every 2 seconds
        ball_x = person_x + int(30 * np.sin(ball_progress * 4 * np.pi))
        
        # Bouncing motion (parabolic)
        if ball_progress <= 0.5:
            # Going up
            ball_y = person_y - 50 - int(100 * np.sin(ball_progress * np.pi))
        else:
            # Coming down
            ball_y = person_y - 50 - int(100 * np.sin((1 - ball_progress) * np.pi))
        
        # Draw ball
        cv2.circle(frame, (ball_x, ball_y), 15, (0, 100, 255), -1)  # Orange ball
        
        # Add some noise/texture to make it more realistic
        noise = np.random.randint(0, 30, (height, width, 3), dtype=np.uint8)
        frame = cv2.addWeighted(frame, 0.9, noise, 0.1, 0)
        
        out.write(frame)
    
    out.release()
    print(f"Test video created successfully: {output_path}")

def verify_imports():
    """Verify that all required packages can be imported"""
    print("Verifying imports...")
    
    try:
        import cv2
        print("✓ OpenCV imported successfully")
    except ImportError:
        print("✗ OpenCV not found. Install with: pip install opencv-python")
        return False
    
    try:
        from ultralytics import YOLO
        print("✓ Ultralytics imported successfully")
    except ImportError:
        print("✗ Ultralytics not found. Install with: pip install ultralytics")
        return False
    
    try:
        import mediapipe as mp
        print("✓ MediaPipe imported successfully")
    except ImportError:
        print("✗ MediaPipe not found. Install with: pip install mediapipe")
        return False
    
    try:
        import numpy as np
        print("✓ NumPy imported successfully")
    except ImportError:
        print("✗ NumPy not found. Install with: pip install numpy")
        return False
    
    try:
        from scipy.ndimage import gaussian_filter1d
        print("✓ SciPy imported successfully")
    except ImportError:
        print("✗ SciPy not found. Install with: pip install scipy")
        return False
    
    print("All imports successful!")
    return True

def test_yolo_model():
    """Test if YOLO model can be loaded"""
    print("\nTesting YOLO model...")
    try:
        from ultralytics import YOLO
        model = YOLO("yolo11n.pt")
        print("✓ YOLO model loaded successfully")
        return True
    except Exception as e:
        print(f"✗ YOLO model failed to load: {e}")
        return False

def test_working_version(test_video_path):
    """Test the working version of the analyzer"""
    if not os.path.exists("juggling_analyzer.py"):
        print("✗ juggling_analyzer.py not found")
        return False
    
    if not os.path.exists(test_video_path):
        print(f"✗ Test video not found: {test_video_path}")
        return False
    
    print(f"\nTesting working version with {test_video_path}...")
    try:
        # Import and test the working analyzer
        import sys
        sys.path.append('.')
        from juggling_analyzer import JugglingAnalyzer
        
        analyzer = JugglingAnalyzer()
        print("✓ JugglingAnalyzer imported and initialized")
        
        # Test with a few frames
        import cv2
        cap = cv2.VideoCapture(test_video_path)
        ret, frame = cap.read()
        if ret:
            person_center, person_bbox, ball_bboxes = analyzer.detect_objects(frame)
            print(f"✓ Object detection test passed (person: {person_center is not None}, balls: {len(ball_bboxes)})")
        cap.release()
        
        return True
    except Exception as e:
        print(f"✗ Working version test failed: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description='Test the juggling analysis assignment')
    parser.add_argument('--create-video', action='store_true', 
                       help='Create a simple test video')
    parser.add_argument('--test-video', type=str, default='test_video.mp4',
                       help='Path to test video')
    parser.add_argument('--full-test', action='store_true',
                       help='Run full test including model loading')
    
    args = parser.parse_args()
    
    print("=== Juggling Analysis Assignment Test ===\n")
    
    # Verify imports
    if not verify_imports():
        print("\n❌ Some required packages are missing. Please install them first.")
        return 1
    
    # Create test video if requested
    if args.create_video:
        create_simple_test_video(args.test_video)
    
    # Full test if requested
    if args.full_test:
        if not test_yolo_model():
            print("\n❌ YOLO model test failed.")
            return 1
        
        if not test_working_version(args.test_video):
            print("\n❌ Working version test failed.")
            return 1
    
    print("\n✅ All tests passed! Assignment is ready to use.")
    print(f"\nNext steps:")
    print(f"1. Use '{args.test_video}' as test video, or provide your own juggling video")
    print(f"2. Have candidate run: python juggling_analyzer_buggy.py --input_video {args.test_video} --output_video output.mp4")
    print(f"3. Debug and fix the issues they encounter")
    
    return 0

if __name__ == "__main__":
    exit(main()) 