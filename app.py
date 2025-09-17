# app.py
from flask import Flask, render_template, request
import time

app = Flask(__name__)

def mock_analysis(video_file):
    """
    This is a fake analysis function.
    In a real app, this is where your Python AI code would go.
    """
    print(f"Processing video: {video_file.filename}...")
    time.sleep(3) # Simulate the time it takes to process the video

    # Create dummy data to send to the results page
    mock_metrics = {
        "cadence": "102 steps/min",
        "step_length": "0.7 m",
        "asymmetry_ratio": "8%",
        "knee_flexion": "Good"
    }
    mock_feedback = [
        "Cadence is within the optimal range.",
        "Step asymmetry is low, indicating a balanced gait."
    ]
    # Use a publicly available video for the demo
    mock_video_url = "https://storage.googleapis.com/gtv-videos-bucket/sample/ForBiggerFun.mp4"
    
    return mock_metrics, mock_feedback, mock_video_url

@app.route('/')
def home():
    """This function runs when a user goes to the home page."""
    return render_template('index.html')

@app.route('/about')
def about():
    """This function runs when a user goes to the /about page."""
    return render_template('about.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """This function runs when the user uploads a video."""
    if 'video' not in request.files:
        return "No video file found", 400
    
    video_file = request.files['video']
    
    # Run our mock analysis to get the results
    metrics, feedback, video_url = mock_analysis(video_file)
    
    # Render the results.html page and pass the data into it
    return render_template('results.html', 
                           metrics=metrics, 
                           feedback=feedback, 
                           video_url=video_url)

if __name__ == '__main__':
    app.run(debug=True)