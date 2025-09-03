from flask import Flask, send_file
import os

CAMERA_FOLDER_PATH = "/home/admin/Documents/python_programs/final_project/photos"
LOG_FILE_NAME = CAMERA_FOLDER_PATH + "/logs.txt"
previous_line_counter = 0

app = Flask(__name__, static_folder=CAMERA_FOLDER_PATH, static_url_path='/photos')

@app.route('/')
def index():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Photo Monitor</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
            .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #333; text-align: center; }
            .button { background-color: #4CAF50; color: white; padding: 15px 32px; text-decoration: none; display: inline-block; font-size: 16px; margin: 4px 2px; cursor: pointer; border-radius: 5px; }
            .button:hover { background-color: #45a049; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📷 Photo Monitor Dashboard</h1>
            <p>Welcome to the photo monitoring system!</p>
            <a href="/check-photos" class="button">Check New Photos</a>
        </div>
    </body>
    </html>
    """

@app.route('/check-photos')
def check_photos():
    global previous_line_counter
    if os.path.exists(LOG_FILE_NAME):
        # count the lines and get the last photo path
        with open(LOG_FILE_NAME, "r") as log_file:
            lines = log_file.readlines()
            line_counter = len(lines)
            diff = line_counter - previous_line_counter
            previous_line_counter = line_counter
            
            # Get the last photo path (last non-empty line)
            last_photo = ""
            if lines:
                last_photo = lines[-1].strip()  # Get last line and remove whitespace
            
            # Extract just the filename for display
            filename = os.path.basename(last_photo) if last_photo else "No photo"
            
            html_response = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Photo Check Results</title>
                <style>
                    body {{ font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }}
                    .container {{ max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
                    h1 {{ color: #333; text-align: center; }}
                    .info-box {{ background-color: #e7f3ff; padding: 20px; border-radius: 5px; margin: 20px 0; }}
                    .photo-container {{ text-align: center; margin: 20px 0; }}
                    .photo {{ max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }}
                    .button {{ background-color: #4CAF50; color: white; padding: 15px 32px; text-decoration: none; display: inline-block; font-size: 16px; margin: 4px 2px; cursor: pointer; border-radius: 5px; }}
                    .button:hover {{ background-color: #45a049; }}
                    .path {{ font-family: monospace; background-color: #f4f4f4; padding: 10px; border-radius: 5px; word-break: break-all; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <h1>📷 Photo Check Results</h1>
                    <div class="info-box">
                        <h3>📊 Statistics</h3>
                        <p><strong>New photos since last check:</strong> {diff}</p>
                        <p><strong>Last photo filename:</strong> {filename}</p>
                        <div class="path">
                            <strong>Full path:</strong> {last_photo}
                        </div>
                    </div>
                    
                    {"<div class='photo-container'><h3>🖼️ Latest Photo</h3><img src='/photos/" + filename + "' class='photo' alt='Latest photo'></div>" if last_photo and os.path.exists(last_photo) else "<p>No photo available to display</p>"}
                    
                    <a href="/" class="button">← Back to Dashboard</a>
                    <a href="/check-photos" class="button">🔄 Refresh</a>
                </div>
            </body>
            </html>
            """
            return html_response
    else:
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <title>No Photos Found</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
                .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                h1 { color: #333; text-align: center; }
                .error { background-color: #ffebee; padding: 20px; border-radius: 5px; color: #c62828; }
                .button { background-color: #4CAF50; color: white; padding: 15px 32px; text-decoration: none; display: inline-block; font-size: 16px; margin: 4px 2px; cursor: pointer; border-radius: 5px; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>❌ No Photos Found</h1>
                <div class="error">
                    <p>The log file was not found. Make sure photos are being taken and logged.</p>
                </div>
                <a href="/" class="button">← Back to Dashboard</a>
            </div>
        </body>
        </html>
        """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)