from flask import Flask, render_template, request, jsonify
from downloader import get_reel_link

app = Flask(__name__)

# This route serves your homepage
@app.route('/')
def index():
    return render_template('index.html')

# This route handles the actual download request
@app.route('/download', methods=['POST'])
def download():
    # Get the URL the user pasted into the input box
    data = request.json
    video_url = data.get('url')
    
    if not video_url:
        return jsonify({"error": "Please provide a valid URL"}), 400

    # Call your "Brain" script to get the link
    result = get_reel_link(video_url)
    
    return jsonify(result)

if __name__ == '__main__':
    # Run the app locally on port 5000
    app.run(debug=True)