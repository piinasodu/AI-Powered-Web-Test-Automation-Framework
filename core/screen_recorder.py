import threading
import time
import cv2
import pyautogui
import numpy as np
import os


class ScreenRecorder:
    def __init__(self, fps=10, output_dir="videos"):
        self.fps = fps
        self.output_dir = output_dir
        self.frames = []
        self.recording = False
        self.thread = None

        # Ensure output directory exists
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def _record(self):
        """Internal method to capture screenshots in a loop."""
        while self.recording:
            # Capture screenshot
            screenshot = pyautogui.screenshot()
            # Convert to numpy array (RGB)
            frame = np.array(screenshot)
            # Convert RGB to BGR for OpenCV
            frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
            self.frames.append(frame)
            # Sleep to achieve desired FPS
            time.sleep(1 / self.fps)

    def start_recording(self):
        """Start recording in a background thread."""
        if not self.recording:
            self.recording = True
            self.thread = threading.Thread(target=self._record)
            self.thread.start()
            print("Screen recording started.")

    def stop_recording(self):
        """Stop the recording."""
        if self.recording:
            self.recording = False
            self.thread.join()
            print("Screen recording stopped.")

    def save_video(self, filename):
        """Save the recorded frames to a video file."""
        if not self.frames:
            print("No frames to save.")
            return

        # Get frame dimensions
        height, width, layers = self.frames[0].shape

        # Define the codec and create VideoWriter object
        fourcc = cv2.VideoWriter_fourcc(*'XVID')  # For .avi format
        video = cv2.VideoWriter(filename, fourcc, self.fps, (width, height))

        for frame in self.frames:
            video.write(frame)

        video.release()
        print(f"Video saved as {filename}")


# Singleton instance for pytest fixture
_recorder_instance = None

def screen_recorder():
    global _recorder_instance
    if _recorder_instance is None:
        _recorder_instance = ScreenRecorder()
    return _recorder_instance
