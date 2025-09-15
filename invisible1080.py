# Import necessary libraries
import cv2
import numpy as np
import time

# --- Main Program ---

def create_invisibility_cloak():
    """
    Creates a Harry Potter-style invisibility cloak effect using a webcam.
    It detects a specific color (red) and replaces it with a static background.
    """
    print("Starting Invisibility Cloak...")
    print("Please move out of the frame to capture a clean background.")
    
    # Initialize the webcam
    cap = cv2.VideoCapture(0)
    
    # --- CHANGE: Set the camera resolution to 1080p (1920x1080) ---
    # Note: This is a request. The actual resolution depends on the webcam's capabilities.
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
    
    # Check if the webcam is opened correctly
    if not cap.isOpened():
        print("Error: Could not open video stream.")
        return

    # Give the system 3 seconds to warm up and for you to move out of the frame
    time.sleep(3)

    # Capture a single frame for the background
    # This background will be used to replace the red cloak area.
    ret, background = cap.read()
    if not ret:
        print("Error: Could not read background frame.")
        cap.release()
        return
        
    print("Background captured! You can now come back into the frame with your red cloak.")
    print("Press 'q' to quit the program.")

    # Main loop to process video frames
    while cap.isOpened():
        # Read a new frame from the webcam
        ret, frame = cap.read()
        if not ret:
            break

        # 1. Convert the frame from BGR to HSV color space
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # 2. Define the HSV range for the color red
        # Lower range for red
        lower_red = np.array([0, 120, 70])
        upper_red = np.array([10, 255, 255])
        mask1 = cv2.inRange(hsv, lower_red, upper_red)

        # Upper range for red
        lower_red = np.array([170, 120, 70])
        upper_red = np.array([180, 255, 255])
        mask2 = cv2.inRange(hsv, lower_red, upper_red)

        # Combine both masks to get the final mask for the red color
        red_mask = mask1 + mask2

        # 3. Refine the mask to remove small noise/dots
        red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8), iterations=2)
        red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_DILATE, np.ones((3, 3), np.uint8), iterations=1)

        # 4. Create an inverted mask to select everything *except* the red cloak
        mask_inv = cv2.bitwise_not(red_mask)

        # 5. Segment the image to create the invisibility effect
        # This keeps the parts of the image we want to see (e.g., you, the room)
        res1 = cv2.bitwise_and(frame, frame, mask=mask_inv)

        # This gets the background that will be revealed "through" the cloak
        res2 = cv2.bitwise_and(background, background, mask=red_mask)

        # 6. Combine the two parts to create the final output
        final_output = cv2.addWeighted(res1, 1, res2, 1, 0)

        # Display the final output in a window
        cv2.imshow("Invisibility Cloak", final_output)

        # Exit condition: break the loop if the 'q' key is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Cleanup: release the webcam and destroy all OpenCV windows
    print("Closing program.")
    cap.release()
    cv2.destroyAllWindows()

# Run the main function
if __name__ == "__main__":
    create_invisibility_cloak()

