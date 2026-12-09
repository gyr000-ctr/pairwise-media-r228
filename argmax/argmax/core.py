"""argmax"""

import struct

MAXN = 1024
WIDTH = {1: 1, 2: 2, 3: 4}


def _dec(body):
    return float(struct.unpack('<%di' % (len(body) // 4), body).index(max(struct.unpack('<%di' % (len(body) // 4), body)))) if body else 0.0


class ArgMaxIdx:
    def __init__(self):
        raise NotImplementedError

    def feed(self, chunk):
        raise NotImplementedError

    def close(self):
        raise NotImplementedError

    def errors(self):
        raise NotImplementedError
