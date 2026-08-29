class LeakageDetector:

    def __init__(self, threshold=0.7):

        self.threshold = threshold

        self.detection_count = 0

        self.total_events = 0

    def detect(
        self,
        speculation,
        cache_anomaly,
        branch_anomaly,
        timing_anomaly
    ):

        score = (

            0.35 * speculation +

            0.30 * cache_anomaly +

            0.20 * branch_anomaly +

            0.15 * timing_anomaly

        )

        detected = score >= self.threshold

        self.total_events += 1

        if detected:

            self.detection_count += 1

        return detected, score

    def detection_rate(self):

        if self.total_events == 0:

            return 0

        return self.detection_count / self.total_events