import os
import time
from functools import wraps

is_debug = os.environ.get("DEBUG", 0)


def debug_timing(f):
    @wraps(f)
    def wrap(*args, **kw):
        ts = time.time()
        result = f(*args, **kw)
        te = time.time()
        if is_debug:
            print(f'func:{f.__name__}  took: {te-ts} sec')
        return result
    return wrap
