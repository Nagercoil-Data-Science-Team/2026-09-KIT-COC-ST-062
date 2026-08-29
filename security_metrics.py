def attack_success_rate(successful, total):
    if total == 0:
        return 0
    return (successful / total) * 100


def leakage_reduction(baseline, defence):
    if baseline == 0:
        return 0
    return ((baseline - defence) / baseline) * 100


def detection_rate(true_positive, false_negative):
    total = true_positive + false_negative
    if total == 0:
        return 0
    return (true_positive / total) * 100


def false_positive_rate(false_positive, true_negative):
    total = false_positive + true_negative
    if total == 0:
        return 0
    return (false_positive / total) * 100