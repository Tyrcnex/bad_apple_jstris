import cv2
import sys

width = 10
height = 8
video_path = "BadApple.mp4"
output_file = "frames.txt"

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video.")
    sys.exit()

frame_count = 0
total = []
while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Resize frame
    resized = cv2.resize(frame, (width, height), interpolation=cv2.INTER_AREA)
    
    # Convert to grayscale
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    
    # Threshold to make it binary (0 or 1)
    _, binary = cv2.threshold(gray, 128, 1, cv2.THRESH_BINARY)  # 1 is set instead of 255
    
    # Flatten and write as string of 0s and 1s
    total.append([int(''.join(map(str, reversed(row))), 2) for row in binary])
    
    frame_count += 1
    if frame_count % 500 == 0:
        print(f"Processed {frame_count} frames...")

cap.release()
open(output_file, "w").write(str(total))
print(f"Done! Processed {frame_count} frames. Saved to {output_file}")