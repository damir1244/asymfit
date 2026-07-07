import mediapipe as mp
import cv2

class PoseDetector:
    def __init__(self, static_mode=False, complexity=1,detection_con=0.5, tracking_con=0.5):
        self.mp_draw = mp.solutions.drawing_utils
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=static_mode,
            model_complexity=complexity,
            min_detection_confidence=detection_con,
            min_tracking_confidence=tracking_con
            )

    def process_frame(self, frame):
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image.flags.writeable = False
        results = self.pose.process(image)
        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        return results

    def draw_landmarks(self, frame, results):
        if results.pose_landmarks:
            self.mp_draw.draw_landmarks(
                frame, 
                results.pose_landmarks, 
                self.mp_pose.POSE_CONNECTIONS)
        return frame
    
    def find_positions(self, results, img_shape):
        lm_list = {}
        h, w, c = img_shape
        if results.pose_landmarks:
            for id, point in enumerate(results.pose_landmarks.landmarks):
                px, py, pz = int(point.x * w), int(point.y * h), int(point.z * w)
                