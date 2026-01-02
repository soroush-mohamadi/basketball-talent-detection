import mediapipe as mp
import cv2

mp_pose = mp.solutions.pose

def analyze_pose(image_path):
    image = cv2.imread(image_path)
    if image is None:
        return None

    with mp_pose.Pose(static_image_mode=True) as pose:
        results = pose.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
        if not results.pose_landmarks:
            return None

        lm = results.pose_landmarks.landmark
        shoulder_width = abs(lm[11].x - lm[12].x)
        height_ratio = abs(lm[0].y - lm[28].y)

        return shoulder_width, height_ratio
