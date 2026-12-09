"""qerr"""

import struct

MAXN = 1024
WIDTH = {1: 1, 2: 2, 3: 4}


def _dec(body):
    return float((lambda v: sum(abs(x * 128.0 / 128.0 - x) for x in v))(struct.unpack('<%df' % (len(body) // 4), body)))


class QuantErr:
    def __init__(self):
        raise NotImplementedError

    def feed(self, chunk):
        raise NotImplementedError

    def close(self):
        raise NotImplementedError

    def errors(self):
        raise NotImplementedError
