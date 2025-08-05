# Technical Interview Assignment: Juggling Video Analysis Pipeline

## Overview
This assignment tests your debugging skills and understanding of computer vision pipelines. You'll be working with a simplified version of a real-world video processing system that analyzes juggling performance using YOLO object detection and MediaPipe pose estimation.

## Assignment Structure
- `juggling_analyzer.py` - Working reference implementation
- `juggling_analyzer_buggy.py` - Version with intentional bugs (YOUR TASK)
- `requirements.txt` - Python dependencies
- `sample_video.mp4` - Test video (if provided)

## Your Task
1. **Run the buggy version** and identify what errors occur
2. **Debug and fix** each issue you encounter
3. **Document your findings** - explain what each bug was and why it caused problems
4. **Test your fixes** to ensure the pipeline works correctly
5. **Discuss optimizations** - what would you improve for production use?

## What We're Testing
- **Debugging skills**: Can you identify and fix different types of errors?
- **Code understanding**: Do you understand how the pipeline works?
- **Error handling**: Can you make the code more robust?
- **Performance awareness**: Do you notice efficiency issues?
- **Best practices**: Do you follow good coding practices in your fixes?

## Expected Bugs (Don't read this until you've tried!)
<details>
<summary>Click to reveal bug types (spoiler alert!)</summary>

The buggy version contains approximately 6 different types of issues:
1. **Runtime Error**: Missing null/bounds checking
2. **Logic Error**: Incorrect data structure usage  
3. **Edge Case**: Division by zero potential
4. **Resource Management**: Improper cleanup
5. **Performance Issue**: Inefficient operations
6. **Error Handling**: Missing error checking

</details>

## Setup Instructions

### 1. Environment Setup
```bash
# Create virtual environment
python -m venv juggling_env
source juggling_env/bin/activate  # On Windows: juggling_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Download Models
The YOLO model will be downloaded automatically on first run. Ensure you have internet connection.

### 3. Test Video
You can use any video with a person juggling a ball. Some suggestions:
- Record a short video on your phone
- Find juggling videos online
- Use the provided sample video if available

## Usage

### Working Version (Reference)
```bash
python juggling_analyzer.py --input_video sample_video.mp4 --output_video output_working.mp4
```

### Buggy Version (Your Task)
```bash
python juggling_analyzer_buggy.py --input_video sample_video.mp4 --output_video output_buggy.mp4
```

## Expected Output
When working correctly, the pipeline should:
1. Process the input video frame by frame
2. Detect the person and any sports balls
3. Extract pose keypoints from the person
4. Track balls near the player
5. Generate an output video with overlays showing:
   - Person bounding box and center point
   - Detected balls with tracking info
   - Key pose points (shoulders, hips, knees, ankles)
   - Frame counter
6. Calculate and display basic metrics:
   - Duration and frame count
   - Ball touches detected
   - Average ball height
   - Player stability score
   - Body symmetry score
7. Save metrics to a JSON file

## Technical Details

### Pipeline Architecture
1. **Model Initialization**: YOLO for object detection, MediaPipe for pose estimation
2. **Frame Processing Loop**:
   - Object detection (person, sports balls)
   - Pose keypoint extraction
   - Ball tracking based on proximity to player
   - Overlay generation
   - Metrics calculation
3. **Results Output**: Annotated video + metrics JSON

### Key Functions
- `detect_objects()`: YOLO-based person and ball detection
- `get_pose_keypoints()`: MediaPipe pose estimation
- `track_balls()`: Simple proximity-based ball tracking
- `calculate_basic_metrics()`: Performance metrics computation
- `draw_overlay()`: Video annotation
- `process_video()`: Main pipeline orchestration

## Evaluation Criteria
- **Problem Identification**: How quickly can you spot the issues?
- **Fix Quality**: Are your solutions robust and well-thought-out?
- **Code Style**: Do you maintain good coding practices?
- **Testing**: Do you verify your fixes work correctly?
- **Documentation**: Can you clearly explain what was wrong?
- **Performance Awareness**: Do you consider efficiency implications?

## Time Allocation Suggestion
- 10-15 minutes: Initial code review and understanding
- 20-30 minutes: Running code, identifying and fixing bugs
- 10-15 minutes: Testing fixes and discussing improvements
- 5-10 minutes: Code style and optimization discussion

## Tips for Success
1. **Read error messages carefully** - they often point to the exact problem
2. **Test incrementally** - fix one bug at a time and test
3. **Think about edge cases** - what happens with empty/invalid data?
4. **Consider the user experience** - what would happen in production?
5. **Ask questions** - if something isn't clear, ask!

## Advanced Discussion Topics
After fixing the bugs, we might discuss:
- Scalability: How would this handle longer videos or real-time processing?
- Accuracy: How could we improve detection and tracking accuracy?
- Robustness: What additional error handling would you add?
- Performance: What optimizations would you implement?
- Testing: How would you write unit tests for this pipeline?
- Production: What changes would be needed for a production deployment?

Good luck with the assignment! 