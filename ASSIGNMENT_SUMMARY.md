# Technical Interview Assignment Package

## Overview
This package contains a complete technical interview assignment based on your real-world video processing pipeline. It's designed to test debugging skills, code comprehension, and software engineering practices using computer vision concepts.

## Package Contents

### Core Files
1. **`juggling_analyzer.py`** - Working reference implementation
   - Complete, functional juggling analysis pipeline
   - Can be used to verify expected behavior
   - Serves as solution reference for interviewer

2. **`juggling_analyzer_buggy.py`** - Assignment file with intentional bugs
   - Contains 6 different types of bugs for candidates to find and fix
   - Tests various skill levels from basic syntax to advanced edge cases
   - Main file candidates will work with

### Documentation
3. **`README.md`** - Candidate instructions
   - Complete setup and usage instructions
   - Assignment overview and expectations
   - Tips for success

4. **`INTERVIEWER_GUIDE.md`** - Detailed interviewer guide
   - Complete breakdown of all bugs and solutions
   - Scoring rubric and evaluation criteria
   - Interview flow suggestions and follow-up questions

5. **`ASSIGNMENT_SUMMARY.md`** - This file
   - High-level overview of the entire package

### Support Files
6. **`requirements.txt`** - Python dependencies
   - All required packages with specific versions
   - Easy setup with `pip install -r requirements.txt`

7. **`test_assignment.py`** - Verification and test utility
   - Can generate simple test videos
   - Verifies environment setup
   - Tests that assignment works correctly

## Technical Details

### Pipeline Overview
The juggling analysis pipeline processes video files to:
- Detect people and sports balls using YOLO
- Extract pose keypoints using MediaPipe
- Track balls near the player
- Calculate performance metrics (touches, stability, symmetry)
- Generate annotated output video with overlays
- Save metrics to JSON file

### Bug Categories
The buggy version contains 6 intentional issues:
1. **Runtime Error**: Missing null checks (high severity)
2. **Array Bounds**: Invalid coordinates causing IndexError (medium severity)
3. **Mathematical Edge Case**: Division by zero potential (low severity)
4. **File System**: Directory creation error handling (medium severity)
5. **Resource Management**: Improper cleanup (medium severity)
6. **Logic Error**: Wrong iteration over data structures (high severity)

### Skills Tested
- **Debugging Ability**: Can they systematically identify and fix issues?
- **Error Handling**: Do they consider edge cases and robustness?
- **Code Comprehension**: Do they understand the overall system?
- **Software Engineering**: Do they write maintainable, clean fixes?
- **Computer Vision Knowledge**: Do they understand the CV concepts?

## Usage Instructions

### For Interviewers

#### Setup (5 minutes)
```bash
cd interview_assignment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python test_assignment.py --create-video --full-test
```

#### During Interview (45-60 minutes)
1. **Intro (5 mins)**: Candidate reads README, explains pipeline
2. **Debug Phase (30 mins)**: Candidate runs buggy version, fixes issues
3. **Discussion (15 mins)**: Improvements, production considerations

#### Evaluation
Use the scoring rubric in `INTERVIEWER_GUIDE.md`:
- Bug identification speed and accuracy
- Quality of fixes and explanations  
- Code style and best practices
- System understanding and improvements suggested

### For Candidates

#### Quick Start
```bash
# Setup environment
pip install -r requirements.txt

# Run the buggy version (your task)
python juggling_analyzer_buggy.py --input_video test_video.mp4 --output_video output.mp4

# Fix bugs as you encounter them
# Test your fixes incrementally
```

## Key Advantages

### Realistic Context
- Based on actual production video processing code
- Uses real computer vision libraries and techniques
- Mirrors challenges developers face in practice

### Comprehensive Testing
- Tests multiple skill dimensions simultaneously
- Suitable for various experience levels
- Clear differentiation between candidate abilities

### Practical Focus
- Emphasizes debugging over theoretical knowledge
- Tests real-world software engineering skills
- Provides concrete, measurable outcomes

### Interview Efficiency
- Self-contained and ready to use
- Clear evaluation criteria
- Flexible timing (30-60 minutes)

## Customization Options

### Difficulty Adjustment
- **Easier**: Remove 1-2 subtle bugs, provide more hints
- **Harder**: Add additional bugs, stricter time limits
- **Different Focus**: Adjust bug types (more performance vs. more syntax)

### Domain Adaptation
- Replace juggling with other sports analysis
- Modify metrics calculation for different applications
- Adjust video processing parameters

### Technical Variations  
- Use different ML models (different YOLO versions)
- Add more computer vision techniques
- Include additional data processing steps

## Success Metrics

### Candidate Performance Indicators
- **Excellent**: Finds 5-6 bugs in 15-20 minutes with clean fixes
- **Good**: Finds 4-5 bugs in 25-30 minutes with working solutions
- **Average**: Finds 2-3 obvious bugs with guidance
- **Poor**: Cannot identify or fix basic runtime errors

### Interview Quality Metrics
- Clear differentiation between candidate skill levels
- Engaging and realistic technical challenge
- Efficient use of interview time
- Actionable insights into candidate abilities

## Next Steps
1. Test the assignment in your environment
2. Customize difficulty/focus as needed
3. Brief your interview team on the evaluation criteria
4. Consider creating video recordings of good vs. poor candidate performances for calibration

This assignment package provides a robust, realistic, and efficient way to evaluate technical candidates' debugging and software engineering skills using a practical computer vision application. 