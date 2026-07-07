from app.computer_vision.pose_detector import PoseDetector
import cv2

def main():
    video = cv2.VideoCapture(0)
    detector = PoseDetector(detection_con=0.5, tracking_con=0.5)

    while True:
        ret, image = video.read()
        if not ret:
            print("Не удалось получить кадр с камеры.")
            break
        image = cv2.flip(image, 1)

        results = detector.process_frame(image)
        image = detector.draw_landmarks(image, results)

        cv2.imshow("AsymFit - Test Case", image)
        key = cv2.waitKey(1)
        if key == ord("s"):
            break


if __name__ == "__main__":
    main()