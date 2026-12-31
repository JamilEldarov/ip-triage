import re
from collections import Counter

PATTERN = re.compile(r"Failed password for .* from (\S+) port")


def count_failed_logins(path):
    """Hər IP üçün uğursuz girişləri sayır."""
    counts = Counter()
    with open(path, encoding="utf-8") as f:
        for line in f:
            match = PATTERN.search(line)
            if match:
                counts[match.group(1)] += 1
    return counts


if __name__ == "__main__":
    for ip, count in count_failed_logins("sample_auth.log").most_common():
        print(ip, count)
