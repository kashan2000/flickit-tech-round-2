# Quick Start Guide

## Clone and Setup (2 minutes)

```bash
# Clone the repository
git clone <your-repo-url>
cd interview_assignment

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Test Your Setup

```bash
# Generate a test video and verify everything works
python test_assignment.py --create-video --full-test
```

## Start the Assignment

```bash
# Run the buggy version (your task)
python juggling_analyzer_buggy.py --input_video test_video.mp4 --output_video output.mp4
```

## What to Expect

1. **First run will fail** - that's expected! You need to debug and fix the issues
2. **Read the error messages carefully** - they'll guide you to the problems
3. **Fix one bug at a time** and test your changes
4. **Check README.md** for detailed instructions and tips

## Success Criteria

When working correctly, you should get:
- ✅ An output video with overlays showing person detection, ball tracking, and pose keypoints
- ✅ Console output showing metrics (ball touches, player stability, etc.)
- ✅ A JSON file with detailed metrics

## Need Help?

- Check `README.md` for complete instructions
- The working version (`juggling_analyzer.py`) is available as reference
- Focus on understanding the error messages and fixing them systematically

Good luck! 🚀 