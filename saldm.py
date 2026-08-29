from speculation_monitor import SpeculationMonitor

from leakage_detector import LeakageDetector

from sensitive_state import SensitiveStateProtection

from selective_mitigation import SelectiveMitigation


class SALDM:

    def __init__(self, threshold=0.7):

        self.monitor = SpeculationMonitor()

        self.detector = LeakageDetector(
            threshold
        )

        self.protection = SensitiveStateProtection()

        self.mitigation = SelectiveMitigation(
            threshold
        )

    def analyze(
        self,
        misprediction,
        speculative_access,
        cache_anomaly,
        branch_anomaly,
        timing_anomaly,
        repeated_training=False,
        sensitive_access=False,
        sensitive_address=None
    ):

        speculation_score = self.monitor.observe(
            misprediction,
            speculative_access,
            repeated_training,
            sensitive_access
        )

        normalized_speculation = min(
            speculation_score / 10,
            1.0
        )

        detected, risk_score = self.detector.detect(
            normalized_speculation,
            cache_anomaly,
            branch_anomaly,
            timing_anomaly
        )

        mitigation_result = self.mitigation.mitigate(
            risk_score
        )

        protection_result = None

        if sensitive_address is not None:

            protection_result = self.protection.check_access(
                sensitive_address,
                speculative_access
            )

        return {
            "speculation_score": speculation_score,
            "risk_score": risk_score,
            "leakage_detected": detected,
            "mitigation": mitigation_result,
            "sensitive_state": protection_result
        }

    def get_statistics(self):

        return {
            "speculation": self.monitor.get_statistics(),
            "detection_rate": self.detector.detection_rate(),
            "protection": self.protection.get_statistics(),
            "mitigation_rate": self.mitigation.mitigation_rate()
        }