class Cache:

    def __init__(self, size=32768, line_size=64, hit_latency=1, miss_latency=50):

        self.size = size

        self.line_size = line_size

        self.hit_latency = hit_latency

        self.miss_latency = miss_latency

        self.cache_lines = set()

        self.hits = 0

        self.misses = 0

    def access(self, address):

        line = address // self.line_size

        if line in self.cache_lines:

            self.hits += 1

            return {"hit": True, "latency": self.hit_latency}

        else:

            self.misses += 1

            if len(self.cache_lines) < self.size // self.line_size:

                self.cache_lines.add(line)

            else:

                self.cache_lines.pop()

                self.cache_lines.add(line)

            return {"hit": False, "latency": self.miss_latency}

    def flush(self, address):

        line = address // self.line_size

        if line in self.cache_lines:

            self.cache_lines.remove(line)

    def miss_rate(self):

        total = self.hits + self.misses

        if total == 0:

            return 0

        return self.misses / total

    def hit_rate(self):

        total = self.hits + self.misses

        if total == 0:

            return 0

        return self.hits / total