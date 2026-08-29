class FlushReloadSimulation:

    def __init__(self, cache, threshold=10):

        self.cache = cache

        self.threshold = threshold

        self.flush_latency = 0

        self.reload_latency = 0

        self.cache_hit = False

        self.victim_accessed = False

    def flush(self, address):

        self.cache.flush(address)

        self.flush_latency = self.cache.miss_latency

    def victim_access(self, address):

        result = self.cache.access(address)

        return result

    def reload(self, address):

        result = self.cache.access(address)

        self.reload_latency = result["latency"]

        if self.reload_latency < self.threshold:

            self.cache_hit = True

            self.victim_accessed = True

        else:

            self.cache_hit = False

            self.victim_accessed = False

        return {
            "reload_latency": self.reload_latency,
            "cache_hit": self.cache_hit,
            "victim_accessed": self.victim_accessed
        }