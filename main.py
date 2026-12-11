import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    nl = data.find(b"\n")
    n, m = map(int, data[:nl].split())
    ans = -1
    if n == 1:
        ans = 0
    elif m >= n - 1:
        # Weights have no leading zeros, so (length, bytes) sorts them
        # numerically without converting every weight (up to 19 digits)
        # to int; only accepted tree edges are converted, for the total.
        t = data[nl + 1:].split()
        ws = t[2::3]
        edges = list(zip(map(len, ws), ws, map(int, t[0::3]), map(int, t[1::3])))
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        need = n - 1
        taken = 0
        total = 0
        for _, wb, u, v in edges:
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += int(wb)
                taken += 1
                if taken == need:
                    ans = total
                    break
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-2] + "out", "w") as f:
        f.write(str(ans))


main()
