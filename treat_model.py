class Attacker:

    def __init__(self):

        self.privilege_level = "user"

        self.can_train_branch = True

        self.can_trigger_speculation = True

        self.can_measure_cache = True

        self.can_access_shared_memory = True


class Victim:

    def __init__(self):

        self.has_sensitive_data = True

        self.uses_branch_prediction = True

        self.uses_cache = True

        self.allows_speculative_execution = True


class LeakageSource:

    def __init__(self):

        self.branch_predictor = True

        self.speculative_execution = True

        self.cache = True

        self.timing = True


class ThreatModel:

    def __init__(self, attacker, victim, leakage_source):

        self.attacker = attacker

        self.victim = victim

        self.leakage_source = leakage_source


    def display(self):

        print("====================================")

        print("SALDM THREAT MODEL")

        print("====================================")

        print("\nATTACKER DETAILS")

        print("Privilege Level:", self.attacker.privilege_level)

        print("Can Train Branch:", self.attacker.can_train_branch)

        print("Can Trigger Speculation:", self.attacker.can_trigger_speculation)

        print("Can Measure Cache:", self.attacker.can_measure_cache)

        print("Can Access Shared Memory:", self.attacker.can_access_shared_memory)

        print("\nVICTIM DETAILS")

        print("Has Sensitive Data:", self.victim.has_sensitive_data)

        print("Uses Branch Prediction:", self.victim.uses_branch_prediction)

        print("Uses Cache:", self.victim.uses_cache)

        print("Allows Speculative Execution:", self.victim.allows_speculative_execution)

        print("\nLEAKAGE SOURCES")

        print("Branch Predictor Leakage:", self.leakage_source.branch_predictor)

        print("Speculative Execution Leakage:", self.leakage_source.speculative_execution)

        print("Cache Leakage:", self.leakage_source.cache)

        print("Timing Leakage:", self.leakage_source.timing)

        print("\nSECURITY OBJECTIVE")

        print("Detect suspicious speculative execution")

        print("Protect sensitive data")

        print("Reduce cache and timing leakage")

        print("====================================")