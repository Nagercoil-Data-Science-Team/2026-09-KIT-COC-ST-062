class SensitiveStateProtection:

    def __init__(self):

        self.protected_addresses = set()

        self.blocked_accesses = 0

        self.allowed_accesses = 0

    def register_sensitive_address(self, address):

        self.protected_addresses.add(address)

    def check_access(self, address, speculative):

        if speculative and address in self.protected_addresses:

            self.blocked_accesses += 1

            return {
                "allowed": False,
                "protected": True
            }

        self.allowed_accesses += 1

        return {
            "allowed": True,
            "protected": address in self.protected_addresses
        }

    def get_statistics(self):

        return {
            "protected_addresses": len(
                self.protected_addresses
            ),
            "blocked_accesses": self.blocked_accesses,
            "allowed_accesses": self.allowed_accesses
        }