class PrimeProbeSimulation:

    def __init__(self, cache):

        self.cache = cache

        self.prime_latency = 0

        self.probe_latency = 0

        self.evicted_cache_lines = 0

        self.leakage_score = 0

    def prime(self, addresses):

        self.prime_latency = 0

        for address in addresses:

            result = self.cache.access(address)

            self.prime_latency += result["latency"]

    def victim_access(self, address):

        result = self.cache.access(address)

        return result

    def probe(self, addresses):

        self.probe_latency = 0

        self.evicted_cache_lines = 0

        for address in addresses:

            result = self.cache.access(address)

            self.probe_latency += result["latency"]

            if not result["hit"]:

                self.evicted_cache_lines += 1

        total = len(addresses)

        if total > 0:

            self.leakage_score = self.evicted_cache_lines / total

        else:

            self.leakage_score = 0

        return {
            "prime_latency": self.prime_latency,
            "probe_latency": self.probe_latency,
            "evicted_cache_lines": self.evicted_cache_lines,
            "leakage_score": self.leakage_score
        }