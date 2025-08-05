"""
Technical Interview Assignment: Juggling Video Analysis Pipeline (BUGGY VERSION)

This version contains intentional bugs that candidates need to identify and fix.
The bugs test different skills:
- Syntax errors
- Logic errors  
- Runtime errors
- Performance issues
- Edge case handling

Instructions for candidate:
1. Run the code and identify what errors occur
2. Fix the bugs one by one
3. Explain what each bug was and why it caused issues
4. Ensure the final version works correctly

Requirements:
- OpenCV (cv2)
- ultralytics (YOLO)
- mediapipe
- numpy
- scipy

Usage:
    python juggling_analyzer_buggy.py --input_video path/to/video.mp4 --output_video path/to/output.mp4
"""

import cv2
import numpy as np
import argparse
import os
from ultralytics import YOLO
import mediapipe as mp
from scipy.ndimage import gaussian_filter1d
import json

class JugglingAnalyzer:
    def __init__(self):
        """Initialize the juggling analyzer with required models"""
        print("Initializing models...")
        # BUG 1: Wrong model name - should be "yolov8n.pt"
        self.yolo_model = YOLO("yolo11n.pt")  
        
        # Initialize MediaPipe Pose
        mp_pose = mp.solutions.pose
        self.pose_detector = mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            enable_segmentation=False,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        # Drawing utilities
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_pose_connections = mp.solutions.pose.POSE_CONNECTIONS
        
        print("Models initialized successfully!")
    
    def detect_objects(self, frame):
        """Detect person and balls in the frame using YOLO"""
        results = self.yolo_model.predict(frame, conf=0.6, verbose=False)
        
        person_bbox = None
        ball_bboxes = []
        max_person_area = 0
        
        for result in results:
            # BUG 2: Missing null check for result.boxes
            boxes = result.boxes
            for box in boxes:
                class_id = int(box.cls[0])
                class_name = self.yolo_model.names[class_id]
                # BUG 7: Index error - accessing wrong index
                x1, y1, x2, y2 = map(int, box.xyxy[1].tolist())
                
                if class_name == "person":
                    area = (x2 - x1) * (y2 - y1)
                    if area > max_person_area:
                        max_person_area = area
                        person_bbox = (x1, y1, x2, y2)
                
                elif class_name == "sports ball":
                    ball_bboxes.append((x1, y1, x2, y2))
        
        # Calculate person center if detected
        person_center = None
        if person_bbox:
            px1, py1, px2, py2 = person_bbox
            person_center = ((px1 + px2) // 2, (py1 + py2) // 2)
        
        return person_center, person_bbox, ball_bboxes
    
    def get_pose_keypoints(self, frame, person_bbox):
        """Extract pose keypoints from the person region"""
        if person_bbox is None:
            return {}
        
        x1, y1, x2, y2 = person_bbox
        # BUG 3: No validation of bbox coordinates within frame bounds
        # BUG 8: Potential negative indexing issue
        person_crop = frame[y1:y2, x1:x2]
        if person_crop.size == 0:  # BUG 9: This check will never work due to numpy behavior
            return {}
        
        # Convert BGR to RGB for MediaPipe
        rgb_crop = cv2.cvtColor(person_crop, cv2.COLOR_BGR2RGB)
        results = self.pose_detector.process(rgb_crop)
        
        keypoints = {}
        if results.pose_landmarks:
            landmarks = results.pose_landmarks.landmark
            crop_h, crop_w = person_crop.shape[:2]
            
            # Convert normalized coordinates to absolute coordinates
            keypoint_mapping = {
                'left_shoulder': 11,
                'right_shoulder': 12,
                'left_hip': 23,
                'right_hip': 24,
                'left_knee': 25,
                'right_knee': 26,
                'left_ankle': 27,
                'right_ankle': 28
            }
            
            for name, idx in keypoint_mapping.items():
                if idx < len(landmarks):
                    landmark = landmarks[idx]
                    if landmark.visibility > 0.5:  # Only use visible keypoints
                        # BUG 10: Type error - mixing int and float operations
                        abs_x = int(x1 + landmark.x * crop_w)
                        abs_y = int(y1 + landmark.y * crop_h)
                        # BUG 11: Potential division by zero if crop_w or crop_h is 0
                        keypoints[name] = (abs_x, abs_y)
        
        return keypoints
    
    def track_balls(self, ball_bboxes, person_center, frame_width):
        """Simple ball tracking based on proximity to player"""
        if not ball_bboxes or person_center is None:
            return []
        
        tracked_balls = []
        for bbox in ball_bboxes:
            x1, y1, x2, y2 = bbox
            ball_center = ((x1 + x2) // 2, (y1 + y2) // 2)
            
            # Calculate distance to player
            # BUG 12: Index error - person_center might be None
            distance = np.sqrt((ball_center[0] - person_center[0])**2 + 
                                 (ball_center[1] - person_center[1])**2)
            
            # Only track balls close to the player (within reasonable juggling range)
            max_distance = frame_width * 0.3  # 30% of frame width
            if distance <= max_distance:
                tracked_balls.append({
                    'center': ball_center,
                    'bbox': bbox,
                    'distance_to_player': distance
                })
        
        # Sort by distance to player (closest first)
        tracked_balls.sort(key=lambda x: x['distance_to_player'])
        return tracked_balls[:2]  # Keep maximum 2 balls
    
    def calculate_basic_metrics(self, player_positions, ball_positions, keypoint_history, fps):
        """Calculate basic juggling performance metrics"""
        metrics = {
            'total_frames': len(player_positions),
            'duration_seconds': len(player_positions) / fps,
            'ball_touches': 0,
            'avg_ball_height': 0,
            'player_stability': 0,
            'body_symmetry': 0
        }
        
        # Ball touch detection (simplified - count when ball is near feet)
        touches = 0
        heights = []
        
        for frame_idx in range(len(ball_positions)):
            if (frame_idx in ball_positions and ball_positions[frame_idx] and
                frame_idx in keypoint_history):
                
                balls = ball_positions[frame_idx]
                keypoints = keypoint_history[frame_idx]
                
                # Check for ball near feet (simplified touch detection)
                for ball in balls:
                    ball_y = ball['center'][1]
                    
                    # Check if ball is near ankle level
                    ankle_positions = []
                    if 'left_ankle' in keypoints:
                        ankle_positions.append(keypoints['left_ankle'][1])
                    if 'right_ankle' in keypoints:
                        ankle_positions.append(keypoints['right_ankle'][1])
                    
                    if ankle_positions:
                        avg_ankle_y = np.mean(ankle_positions)
                        if abs(ball_y - avg_ankle_y) < 50:  # Within 50 pixels of ankle
                            touches += 1
                            heights.append(abs(ball_y - avg_ankle_y))
        
        metrics['ball_touches'] = touches
        metrics['avg_ball_height'] = np.mean(heights) if heights else 0
        
        # Player stability (based on position variance)
        if len(player_positions) > 1:
            x_positions = [pos[0] for pos in player_positions.values()]
            # BUG 4: Potential division by zero - what if std is 0?
            # BUG 13: Index error - accessing wrong index in pos tuple
            metrics['player_stability'] = 100 - min(100, np.std(x_positions) / 10)
        
        # Body symmetry (simplified - based on shoulder/hip alignment)
        symmetry_scores = []
        for keypoints in keypoint_history.values():
            if ('left_shoulder' in keypoints and 'right_shoulder' in keypoints and
                'left_hip' in keypoints and 'right_hip' in keypoints):
                
                left_shoulder = keypoints['left_shoulder']
                right_shoulder = keypoints['right_shoulder']
                left_hip = keypoints['left_hip'] 
                right_hip = keypoints['right_hip']
                
                # Calculate shoulder and hip level differences
                shoulder_diff = abs(left_shoulder[1] - right_shoulder[1])
                hip_diff = abs(left_hip[1] - right_hip[1])
                
                # Convert to symmetry score (0-100)
                symmetry = 100 - min(100, (shoulder_diff + hip_diff) / 4)
                symmetry_scores.append(symmetry)
        
        metrics['body_symmetry'] = np.mean(symmetry_scores) if symmetry_scores else 0
        
        return metrics
    
    def draw_overlay(self, frame, person_center, person_bbox, tracked_balls, keypoints, frame_count):
        """Draw analysis overlays on the frame"""
        overlay = frame.copy()
        
        # Draw person bounding box
        if person_bbox:
            x1, y1, x2, y2 = person_bbox
            cv2.rectangle(overlay, (x1, y1), (x2, y2), (0, 255, 0), 2)
            
        # Draw person center
        if person_center:
            cv2.circle(overlay, person_center, 5, (0, 255, 0), -1)
            cv2.putText(overlay, "Player", (person_center[0]-20, person_center[1]-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        # Draw tracked balls
        for i, ball in enumerate(tracked_balls):
            center = ball['center']
            bbox = ball['bbox']
            
            # Draw ball bounding box and center
            x1, y1, x2, y2 = bbox
            cv2.rectangle(overlay, (x1, y1), (x2, y2), (255, 0, 0), 2)
            cv2.circle(overlay, center, 3, (255, 0, 0), -1)
            cv2.putText(overlay, f"Ball {i+1}", (center[0]-20, center[1]-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 0, 0), 1)
        
        # Draw key pose points
        if keypoints:
            for name, point in keypoints.items():
                cv2.circle(overlay, point, 3, (0, 0, 255), -1)
        
        # Draw frame counter
        # BUG 14: Type error - frame_count might be None
        cv2.putText(overlay, f"Frame: {frame_count}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        return overlay
    
    def process_video(self, input_path, output_path):
        """Main video processing pipeline"""
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"Input video not found: {input_path}")
        
        # Initialize video capture and writer
        cap = cv2.VideoCapture(input_path)
        frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # BUG 5: Missing null check for output directory creation
        # BUG 16: Runtime error - trying to create directory with invalid path
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (frame_width, frame_height))
        
        print(f"Processing video: {input_path}")
        print(f"Resolution: {frame_width}x{frame_height}, FPS: {fps}, Total frames: {total_frames}")
        
        # Data storage for analysis
        player_positions = {}
        ball_positions = {}
        keypoint_history = {}
        
        frame_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Detect objects in frame
            person_center, person_bbox, ball_bboxes = self.detect_objects(frame)
            
            # Get pose keypoints
            keypoints = self.get_pose_keypoints(frame, person_bbox)
            
            # Track balls
            tracked_balls = self.track_balls(ball_bboxes, person_center, frame_width)
            
            # Store data for analysis
            if person_center:
                player_positions[frame_count] = person_center
            
            if tracked_balls:
                ball_positions[frame_count] = tracked_balls
            
            if keypoints:
                keypoint_history[frame_count] = keypoints
            
            # Draw overlays
            output_frame = self.draw_overlay(frame, person_center, person_bbox, 
                                           tracked_balls, keypoints, frame_count)
            
            # Write frame to output video
            out.write(output_frame)
            
            frame_count += 1
            
            # Progress update
            if frame_count % 30 == 0:
                progress = (frame_count / total_frames) * 100
                print(f"Progress: {progress:.1f}% ({frame_count}/{total_frames} frames)")
        
        # BUG 6: Not properly releasing resources in case of error
        cap.release()
        out.release()
        
        # Calculate final metrics
        metrics = self.calculate_basic_metrics(player_positions, ball_positions, 
                                             keypoint_history, fps)
        
        print(f"\n=== Analysis Complete ===")
        print(f"Output video saved: {output_path}")
        print(f"Duration: {metrics['duration_seconds']:.1f} seconds")
        print(f"Ball touches detected: {metrics['ball_touches']}")
        print(f"Average ball height: {metrics['avg_ball_height']:.1f} pixels")
        print(f"Player stability: {metrics['player_stability']:.1f}%")
        print(f"Body symmetry: {metrics['body_symmetry']:.1f}%")
        
        # Save metrics to JSON file
        # BUG 15: File path error - potential issues with path handling
        metrics_path = output_path.replace('.mp4', '_metrics.json')
        with open(metrics_path, 'w') as f:
            json.dump(metrics, f, indent=2)
        print(f"Metrics saved: {metrics_path}")
        
        return metrics

def main():
    parser = argparse.ArgumentParser(description='Juggling Video Analysis Pipeline')
    parser.add_argument('--input_video', type=str, required=True, 
                       help='Path to input video file')
    parser.add_argument('--output_video', type=str, required=True,
                       help='Path for output video file')
    
    args = parser.parse_args()
    
    try:
        analyzer = JugglingAnalyzer()
        metrics = analyzer.process_video(args.input_video, args.output_video)
        print("\nProcessing completed successfully!")
        
    except Exception as e:
        print(f"Error during processing: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main()) 