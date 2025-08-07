from flask import Flask, render_template, request
from youtube_transcript_api import YouTubeTranscriptApi

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        youtube_url = request.form['youtube_url']
        video_id = youtube_url.split('v=')[-1]
        try:
            transcript_list = YouTubeTranscriptApi().fetch(video_id)
            transcript = ' '.join([item.text for item in transcript_list])
            return render_template('index.html', transcript=transcript, youtube_url=youtube_url)
        except Exception as e:
            error_message = f"Could not retrieve transcript. Please check the URL or video's transcript availability. Error: {e}"
            return render_template('index.html', error=error_message, youtube_url=youtube_url)
    return render_template('index.html', transcript=None)

if __name__ == '__main__':
    app.run(debug=True)
