import time

TTL = 600


class Mgr:
    def __init__(self, db):
        self.db = db

    def proc(self, data, flag=False):
        res = []
        for d in data:
            if time.time() - d["t"] > TTL:
                if flag:
                    self.db.delete(d["id"])
                res.append(d["id"])
        return res
