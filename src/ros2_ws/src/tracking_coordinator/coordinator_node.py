"""
Dual-Arm Tracking Coordinator Node
Partitions arena into Left Zone, Overlap Zone, and Right Zone.
Executes handoff state machine to transition target between Arm 1 and Arm 2.
"""
class TrackingCoordinator:
    def __init__(self, overlap_width: float = 0.2):
        self.overlap_width = overlap_width
        self.active_arm = None

    def decide_arm_assignment(self, target_x: float) -> int:
        if target_x < -0.1:
            return 1 # Arm 1 (Left)
        elif target_x > 0.1:
            return 2 # Arm 2 (Right)
        else:
            return self.active_arm or 1 # Retain current in overlap to prevent thrashing
