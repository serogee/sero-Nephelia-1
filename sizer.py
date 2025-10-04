import os

UNITS_MAPPING = [
    (1<<50, 'pb'),
    (1<<40, 'tb'),
    (1<<30, 'gb'),
    (1<<20, 'mb'),
    (1<<10, 'kb'),
    (1, 'b'),
]

def pretty_size(bytes, units=UNITS_MAPPING):
    for factor, suffix in units:
        if bytes >= factor:
            break
    amount = int(bytes / factor)
    return f"{amount}{suffix}"
    
def get_size(path="db"):
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            if not os.path.islink(fp):
                total_size += os.path.getsize(fp)
    return pretty_size(total_size)
