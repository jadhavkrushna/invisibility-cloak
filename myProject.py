# pyrefly: ignore [missing-import]
import cv2
import numpy as np
import time

def find_camera():
    """Auto-detect a working camera by trying multiple indices and backends."""
    backends = [
        (cv2.CAP_DSHOW, "DirectShow"),
        (cv2.CAP_MSMF,  "MSMF"),
        (None,           "Default"),
    ]
    for index in range(3):  # Try camera indices 0, 1, 2
        for backend, name in backends:
            try:
                cap = cv2.VideoCapture(index, backend) if backend is not None else cv2.VideoCapture(index)
                if cap.isOpened():
                    ret, frame = cap.read()
                    if ret and frame is not None and frame.size > 0:
                        print(f"Camera found: index={index}, backend={name}")
                        return cap
                    cap.release()
            except Exception:
                pass
    return None

print("Searching for webcam...")
video = find_camera()

if video is None:
   
    print("Please check:")
    print("  1. Webcam is physically connected to your PC")
    print("  2. Windows Settings > Privacy & Security > Camera — enable camera access")
    print("  3. Close any app using the camera (Teams, Zoom, Skype, Camera app)")
    print("  4. Try unplugging and replugging the webcam")
    exit(1)

print("Capturing background... Please move away from the camera for 2 seconds.")
time.sleep(1)

def capture_background(video):
    bg = None
    for i in range(30):
        ret, frame = video.read()
        if ret:
            bg = frame
    if bg is not None:
        return np.flip(bg, axis=1)
    return None

background = capture_background(video)
if background is None:
    print("ERROR: Failed to capture background image.")
    video.release()
    exit(1)

print("Background captured successfully! Press 'b' anytime to recapture background.")

try:
    while True:
        ret, img = video.read()
        if not ret:
            print("WARNING: Failed to grab frame, skipping...")
            continue
        img = np.flip(img, axis=1)
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        blur = cv2.GaussianBlur(hsv, (11, 11), 0)

        # Blue color range (Hue: ~90 to 130)
        lower_blue = np.array([90, 80, 70])
        upper_blue = np.array([130, 255, 255])
        mask = cv2.inRange(blur, lower_blue, upper_blue)

        kernel = np.ones((7, 7), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.dilate(mask, kernel, iterations=2)

        num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(mask)
        new_mask = np.zeros_like(mask)

        for i in range(1, num_labels):  # Skip background (label 0)
            if stats[i, cv2.CC_STAT_AREA] > 1000:
                new_mask[labels == i] = 255

        mask = new_mask 
#this project is created for learning purpose
        # Replace red area with background frame cleanly
        img = np.where(mask[:, :, None] == 255, background, img)
        img = np.ascontiguousarray(img, dtype=np.uint8)

        # Add helpful instruction overlay text
        cv2.putText(img, "Press 'b': Recapture BG | Press 'q' or 'd': Quit", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        cv2.imshow("Display", img)
            
        k = cv2.waitKey(1) & 0xFF
        # Press 'b' to recapture background
        if k == ord('b'):
            print("Recapturing background... Step out of frame!")
            background = capture_background(video)
            print("Background updated!")
        # Exit on 'd', 'q', Esc (27), or if window X button is clicked
        elif k in (ord('d'), ord('q'), 27) or cv2.getWindowProperty("Display", cv2.WND_PROP_VISIBLE) < 1:
            print("Exiting...")
            break
except KeyboardInterrupt:
    print("\n Program stopped by user (Ctrl+C).")
finally:
    video.release()
    cv2.destroyAllWindows()