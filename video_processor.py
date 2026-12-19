
import cv2
import time
import os
import av
import math
import mediapipe as mp

from streamlit_webrtc import VideoProcessorBase

from exercise_logic import (
    ExerciseCounter,
    calculate_angle,
    average_angle,
    get_form_feedback
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "assets", "pose_landmarker_lite.task"
)


class VideoProcessor(VideoProcessorBase):

    def __init__(
        self,
        exercise="Squats",
        shared_state=None,
        min_angle=None,
        max_angle=None
    ):

        self.exercise = exercise

        self.shared_state = (
            shared_state if shared_state is not None else {}
        )

        self.min_angle = min_angle
        self.max_angle = max_angle

        self.counter = ExerciseCounter(exercise)

        self.feedback = "Move into camera view"
        self.angle = None

        self.last_timestamp = 0

        # Supported live-tracking exercises
        self.supported_exercises = [
            "Squats",
            "Shoulder Raises",
            "Seated Knee Extensions",
            "Bicep Curls",
            "Arm Circles",
            "Wall Push-ups"
        ]

        # MediaPipe initialization
        base_options = mp.tasks.BaseOptions(
            model_asset_path=MODEL_PATH
        )

        options = mp.tasks.vision.PoseLandmarkerOptions(
            base_options=base_options,
            running_mode=mp.tasks.vision.RunningMode.VIDEO,
            num_poses=1
        )

        self.landmarker = (
            mp.tasks.vision.PoseLandmarker.create_from_options(
                options
            )
        )

    # ---------------- JOINT ANGLE ----------------

    def calculate_exercise_angle(self, landmarks):

        # Bicep Curls
        if self.exercise == "Bicep Curls":

            left_points = (11, 13, 15)
            right_points = (12, 14, 16)

        # Shoulder Raises
        elif self.exercise == "Shoulder Raises":

            left_points = (23, 11, 13)
            right_points = (24, 12, 14)

        # Wall Push-ups
        elif self.exercise == "Wall Push-ups":

            left_points = (11, 13, 15)
            right_points = (12, 14, 16)

        # Squats and Seated Knee Extensions
        elif self.exercise in [
            "Squats",
            "Seated Knee Extensions"
        ]:

            left_points = (23, 25, 27)
            right_points = (24, 26, 28)

        else:
            return None

        indices = left_points + right_points

        # Check landmark visibility
        for index in indices:

            if landmarks[index].visibility <= 0.5:
                return None

        # Calculate left elbow/knee angle
        left_angle = calculate_angle(
            (
                landmarks[left_points[0]].x,
                landmarks[left_points[0]].y
            ),

            (
                landmarks[left_points[1]].x,
                landmarks[left_points[1]].y
            ),

            (
                landmarks[left_points[2]].x,
                landmarks[left_points[2]].y
            )
        )

        # Calculate right elbow/knee angle
        right_angle = calculate_angle(
            (
                landmarks[right_points[0]].x,
                landmarks[right_points[0]].y
            ),

            (
                landmarks[right_points[1]].x,
                landmarks[right_points[1]].y
            ),

            (
                landmarks[right_points[2]].x,
                landmarks[right_points[2]].y
            )
        )

        return average_angle(left_angle, right_angle)

    # ---------------- ARM CIRCLE ANGLE ----------------

    def calculate_arm_circle_angle(self, landmarks):

        # Right shoulder, elbow and wrist
        shoulder = landmarks[12]
        elbow = landmarks[14]
        wrist = landmarks[16]

        if (
            shoulder.visibility <= 0.5
            or elbow.visibility <= 0.5
            or wrist.visibility <= 0.5
        ):

            return None

        dx = wrist.x - shoulder.x
        dy = shoulder.y - wrist.y

        angle = math.degrees(
            math.atan2(dy, dx)
        )

        return angle

    # ---------------- DRAW LANDMARKS ----------------

    def draw_landmarks(self, image, landmarks):

        height, width, _ = image.shape

        connections = [
            (11, 12),
            (11, 13), (13, 15),
            (12, 14), (14, 16),
            (11, 23), (12, 24),
            (23, 24),
            (23, 25), (25, 27),
            (24, 26), (26, 28)
        ]

        # Draw skeleton lines
        for start, end in connections:

            p1 = landmarks[start]
            p2 = landmarks[end]

            if (
                p1.visibility > 0.5
                and p2.visibility > 0.5
            ):

                point1 = (
                    int(p1.x * width),
                    int(p1.y * height)
                )

                point2 = (
                    int(p2.x * width),
                    int(p2.y * height)
                )

                cv2.line(
                    image,
                    point1,
                    point2,
                    (0, 255, 0),
                    2
                )

        # Draw landmark points
        for landmark in landmarks:

            if landmark.visibility > 0.5:

                point = (
                    int(landmark.x * width),
                    int(landmark.y * height)
                )

                cv2.circle(
                    image,
                    point,
                    4,
                    (0, 0, 255),
                    -1
                )

    # ---------------- LIVE VIDEO ----------------

    def recv(self, frame):

        image = frame.to_ndarray(format="bgr24")

        rgb_image = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2RGB
        )

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_image
        )

        timestamp = time.monotonic_ns() // 1000000

        if timestamp <= self.last_timestamp:

            timestamp = self.last_timestamp + 1

        self.last_timestamp = timestamp

        results = self.landmarker.detect_for_video(
            mp_image,
            timestamp
        )

        if results.pose_landmarks:

            landmarks = results.pose_landmarks[0]

            self.draw_landmarks(image, landmarks)

            # ---------------- ARM CIRCLES ----------------

            if self.exercise == "Arm Circles":

                self.angle = self.calculate_arm_circle_angle(
                    landmarks
                )

                if self.angle is not None:

                    reps, state = self.counter.update_arm_circle(
                        self.angle
                    )

                    self.feedback = get_form_feedback(
                        self.exercise,
                        self.angle,
                        state
                    )

                else:

                    self.feedback = "Keep your arm visible"

            # ---------------- OTHER EXERCISES ----------------

            elif self.exercise in self.supported_exercises:

                self.angle = self.calculate_exercise_angle(
                    landmarks
                )

                if self.angle is not None:

                    reps, state = self.counter.update(
                        self.angle
                    )

                    self.feedback = get_form_feedback(
                        self.exercise,
                        self.angle,
                        state
                    )

                    # Prescribed angle check
                    if (
                        self.min_angle is not None
                        and self.max_angle is not None
                    ):

                        if self.angle < self.min_angle:

                            self.feedback = (
                                f"Increase angle! Minimum: "
                                f"{self.min_angle} degrees"
                            )

                        elif self.angle > self.max_angle:

                            self.feedback = (
                                f"Reduce angle! Maximum: "
                                f"{self.max_angle} degrees"
                            )

                else:

                    self.feedback = "Keep your body visible"

            else:

                self.angle = None

                self.feedback = (
                    "Live tracking not available yet"
                )

        else:

            self.angle = None
            self.feedback = "No person detected"

        # ---------------- DISPLAY EXERCISE ----------------

        cv2.putText(
            image,
            "Exercise: " + self.exercise,
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        # ---------------- DISPLAY REPS ----------------

        cv2.putText(
            image,
            "Reps: " + str(self.counter.reps),
            (20, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        # ---------------- DISPLAY ANGLE ----------------

        angle_text = (
            "Angle: " + str(round(self.angle, 1))
            if self.angle is not None
            else "Angle: Not available"
        )

        cv2.putText(
            image,
            angle_text,
            (20, 105),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 0),
            2
        )

        # ---------------- DISPLAY FEEDBACK ----------------

        cv2.putText(
            image,
            self.feedback,
            (20, 140),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 255, 255),
            2
        )

        # Update shared state
        self.shared_state.update({
            "reps": self.counter.reps,
            "angle": self.angle,
            "feedback": self.feedback,
            "state": self.counter.state
        })

        return av.VideoFrame.from_ndarray(
            image,
            format="bgr24"
        )

    # ---------------- CLEANUP ----------------

    def close(self):

        if self.landmarker:

            self.landmarker.close()
            self.landmarker = None
