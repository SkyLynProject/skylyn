"""Teaching-only model: no actual game, task scheduler, or concurrency guarantee."""
class ReservationModel:
    def __init__(self):
        self.version = 1
        self.claim = None

    def reserve(self, request, grant_version):
        if grant_version != self.version:
            return "STALE"
        if self.claim is None:
            self.claim = request
            return "RESERVED"
        return "RESERVED" if self.claim == request else "BUSY"

    def release(self, request, grant_version):
        if grant_version != self.version or self.claim != request:
            return False
        self.claim = None
        return True

    def revoke(self):
        self.version += 1
        self.claim = None
