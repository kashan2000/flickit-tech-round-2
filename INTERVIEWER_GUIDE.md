# Interviewer Guide: Juggling Video Analysis Debug Challenge

## Overview
This technical interview assignment tests debugging skills, code comprehension, and software engineering best practices using a realistic computer vision pipeline.

## Assignment Bugs & Solutions

### Bug 1: Missing Null Check (Line ~42)
**Location**: `detect_objects()` method
**Issue**: Code assumes `result.boxes` exists without checking
```python
# BUGGY CODE:
boxes = result.boxes
for box in boxes:

# SHOULD BE:
if result.boxes is None:
    continue
boxes = result.boxes
for box in boxes:
```
**Skills Tested**: Basic error handling, defensive programming
**Severity**: High (causes AttributeError crash)

### Bug 2: Array Bounds Validation (Line ~68)
**Location**: `get_pose_keypoints()` method
**Issue**: No validation of bbox coordinates before array slicing
```python
# BUGGY CODE:
person_crop = frame[y1:y2, x1:x2]

# SHOULD BE:
# Validate and clamp coordinates
y1 = max(0, y1)
x1 = max(0, x1)
y2 = min(frame.shape[0], y2)
x2 = min(frame.shape[1], x2)
person_crop = frame[y1:y2, x1:x2]
```
**Skills Tested**: Edge case handling, array bounds checking
**Severity**: Medium (causes IndexError with invalid detections)

### Bug 3: Division by Zero (Line ~150)
**Location**: `calculate_basic_metrics()` method
**Issue**: Potential division by zero when calculating player stability
```python
# BUGGY CODE:
metrics['player_stability'] = 100 - min(100, np.std(x_positions) / 10)

# SHOULD BE:
std_dev = np.std(x_positions)
if std_dev == 0:
    metrics['player_stability'] = 100
else:
    metrics['player_stability'] = 100 - min(100, std_dev / 10)
```
**Skills Tested**: Mathematical edge cases, robust calculations
**Severity**: Low (rare but possible runtime error)

### Bug 4: Directory Creation Error Handling (Line ~178)
**Location**: `process_video()` method
**Issue**: Not checking if directory creation was successful
```python
# BUGGY CODE:
os.makedirs(os.path.dirname(output_path), exist_ok=True)

# SHOULD BE:
output_dir = os.path.dirname(output_path)
if output_dir:  # Check if not empty string
    os.makedirs(output_dir, exist_ok=True)
# Or add try/except for permission errors
```
**Skills Tested**: File system operations, error handling
**Severity**: Medium (could cause issues in restricted environments)

### Bug 5: Resource Cleanup (Line ~240)
**Location**: `process_video()` method
**Issue**: Resources not released in case of exceptions
```python
# BUGGY CODE:
cap.release()
out.release()

# SHOULD BE:
try:
    # ... video processing ...
finally:
    cap.release()
    out.release()
```
**Skills Tested**: Resource management, exception handling
**Severity**: Medium (resource leaks)

### Bug 6: Logic Error in Metrics (Line ~145)
**Location**: `calculate_basic_metrics()` method
**Issue**: Iterating over wrong range for ball_positions
```python
# BUGGY CODE:
for frame_idx in range(len(ball_positions)):

# SHOULD BE:
for frame_idx in ball_positions.keys():
# OR
for frame_idx in range(max(ball_positions.keys()) + 1):
```
**Skills Tested**: Data structure understanding, iteration logic
**Severity**: High (incorrect metrics calculation)

## What to Look For in Candidates

### Excellent Candidates (Top 10%)
- Identifies most bugs within 10-15 minutes
- Provides robust, well-thought-out fixes
- Explains the root cause and impact of each bug
- Suggests additional improvements (logging, type hints, etc.)
- Considers performance implications
- Writes clean, maintainable fixes

### Good Candidates (Top 25%)
- Identifies 4-5 bugs within 20-25 minutes
- Provides working fixes with minimal guidance
- Understands the purpose of each function
- Shows awareness of edge cases
- Can explain their debugging process

### Average Candidates (Top 50%)
- Identifies 2-3 obvious bugs (runtime errors)
- Needs some guidance for more subtle issues
- Fixes work but may not be optimal
- Basic understanding of the pipeline
- Limited consideration of edge cases

### Below Average Candidates
- Struggles to identify bugs without significant help
- Fixes may introduce new bugs
- Poor understanding of the overall system
- Little consideration for robustness or maintainability

## Interview Flow Suggestions

### Phase 1: Code Review (5-10 minutes)
- Give candidate time to read through the code
- Ask them to explain what the pipeline does
- Look for understanding of computer vision concepts

### Phase 2: Bug Discovery (15-25 minutes)
- Have them run the buggy version
- Guide them through fixing bugs as they find them
- Ask them to explain each fix

### Phase 3: Discussion (10-15 minutes)
- What additional improvements would they make?
- How would they test this code?
- What would change for production deployment?
- Performance considerations?

## Red Flags
- Cannot identify obvious runtime errors (null pointer, array bounds)
- Fixes bugs by commenting out code instead of proper handling
- No consideration for edge cases or error conditions
- Cannot explain what their fixes do
- Introduces new bugs while fixing existing ones

## Green Flags
- Systematic debugging approach
- Considers user experience and edge cases
- Writes readable, maintainable code
- Asks good questions about requirements
- Suggests testing strategies
- Shows awareness of performance implications

## Follow-up Questions

### Technical Depth
- "How would you optimize this for real-time processing?"
- "What if the video is very long and doesn't fit in memory?"
- "How would you improve the accuracy of ball tracking?"
- "What additional error handling would you add?"

### Software Engineering
- "How would you structure this code for a team environment?"
- "What unit tests would you write?"
- "How would you handle different video formats/resolutions?"
- "What logging would you add for production?"

### Computer Vision
- "What are the limitations of this tracking approach?"
- "How could you improve the pose estimation accuracy?"
- "What other metrics might be useful for juggling analysis?"
- "How would you handle multiple people in the frame?"

## Scoring Rubric

| Criteria | Weight | Excellent (4) | Good (3) | Average (2) | Poor (1) |
|----------|--------|---------------|----------|-------------|----------|
| Bug Identification | 25% | Finds 5-6 bugs quickly | Finds 4-5 bugs | Finds 2-3 bugs | Finds <2 bugs |
| Fix Quality | 25% | Robust, elegant solutions | Working fixes | Basic fixes that work | Fixes don't work/break things |
| Code Understanding | 20% | Deep pipeline comprehension | Good understanding | Basic understanding | Limited understanding |
| Problem Solving | 15% | Systematic, efficient approach | Good debugging process | Trial and error | Random attempts |
| Communication | 10% | Clear explanations | Adequate explanations | Unclear explanations | Cannot explain |
| Improvements | 5% | Suggests meaningful enhancements | Some good ideas | Basic suggestions | No improvements |

## Time Guidelines
- Allow 45-60 minutes total
- Don't let candidates get stuck for more than 5 minutes on any single bug
- Provide hints if needed to keep things moving
- Focus on their thought process, not just getting the right answer

## Additional Notes
- The working version (`juggling_analyzer.py`) serves as a reference
- Consider the candidate's experience level when evaluating
- Some bugs may not manifest with certain test videos
- Be prepared to provide a suitable test video if needed 