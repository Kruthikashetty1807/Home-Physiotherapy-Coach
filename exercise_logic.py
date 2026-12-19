
import numpy as np


def calculate_angle(a, b, c):
    """Calculate the angle at point B."""

    a = np.array(a, dtype=float)
    b = np.array(b, dtype=float)
    c = np.array(c, dtype=float)

    ba = a - b
    bc = c - b

    dot_product = np.dot(ba, bc)

    cross_product = (
        ba[0] * bc[1] - ba[1] * bc[0]
    )

    angle = abs(np.arctan2(
        cross_product, dot_product
    ))

    return np.degrees(angle)


def average_angle(left_angle, right_angle):
    return (left_angle + right_angle) / 2


class ExerciseCounter:

    def __init__(self, exercise):

        self.exercise = exercise
        self.reps = 0
        self.state = "START"

        # Arm Circles tracking
        self.previous_arm_angle = None
        self.total_rotation = 0

    def update(self, angle):

        if angle is None:
            return self.reps, self.state

        # Squats
        if self.exercise == "Squats":

            if angle < 110:
                self.state = "DOWN"

            elif angle > 160 and self.state == "DOWN":
                self.state = "UP"
                self.reps += 1

        # Shoulder Raises
        elif self.exercise == "Shoulder Raises":

            if angle > 60:
                self.state = "UP"

            elif angle < 20 and self.state == "UP":
                self.state = "DOWN"
                self.reps += 1

        # Seated Knee Extensions
        elif self.exercise == "Seated Knee Extensions":

            if angle > 155:
                self.state = "UP"

            elif angle < 115 and self.state == "UP":
                self.state = "DOWN"
                self.reps += 1

        # Bicep Curls
        elif self.exercise == "Bicep Curls":

            if angle < 60:
                self.state = "UP"

            elif angle > 150 and self.state == "UP":
                self.state = "DOWN"
                self.reps += 1

        # Wall Push-ups
        elif self.exercise == "Wall Push-ups":

            if angle < 100:
                self.state = "BENT"

            elif angle > 150 and self.state == "BENT":
                self.state = "EXTENDED"
                self.reps += 1

        return self.reps, self.state

    # ---------------- ARM CIRCLES ----------------

    def update_arm_circle(self, current_angle):

        if current_angle is None:
            return self.reps, self.state

        if self.previous_arm_angle is None:

            self.previous_arm_angle = current_angle
            self.total_rotation = 0

            return self.reps, self.state

        difference = (
            current_angle - self.previous_arm_angle
        )

        if difference > 180:
            difference -= 360

        elif difference < -180:
            difference += 360

        self.total_rotation += difference
        self.previous_arm_angle = current_angle

        if (
            self.total_rotation >= 300
            or self.total_rotation <= -300
        ):

            self.reps += 1
            self.total_rotation = 0
            self.state = "COMPLETED"

        else:
            self.state = "MOVING"

        return self.reps, self.state


def get_form_feedback(exercise, angle, state):

    if angle is None:
        return "Move into camera view"

    # Squats
    if exercise == "Squats":

        if angle < 110:
            return "Good squat depth - within demo range"

        elif angle > 160:
            return "Stand straight"

        return "Continue your squat movement"

    # Shoulder Raises
    elif exercise == "Shoulder Raises":

        if angle > 60:
            return "Arms raised"

        elif angle < 20:
            return "Lower your arms"

        return "Continue raising your arms"

    # Seated Knee Extensions
    elif exercise == "Seated Knee Extensions":

        if angle > 155:
            return "Knee extended comfortably"

        elif angle < 115:
            return "Bend your knee comfortably"

        return "Continue extending your knee"

    # Bicep Curls
    elif exercise == "Bicep Curls":

        if angle < 60:
            return "Good curl! Slowly lower your arm"

        elif angle > 150:
            return "Extend your arm comfortably"

        return "Continue bending your elbow"

    # Arm Circles
    elif exercise == "Arm Circles":

        if state == "COMPLETED":
            return "Good! One circle completed"

        return "Continue making controlled arm circles"

    # Wall Push-ups
    elif exercise == "Wall Push-ups":

        if angle < 100:
            return "Good! Bend your elbows comfortably"

        elif angle > 150:
            return "Push back and extend your arms"

        return "Continue your wall push-up movement"

    return "Unknown exercise"
