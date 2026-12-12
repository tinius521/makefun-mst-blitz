import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = list(map(int, f.read().split()))
    if len(data) < 2:
        ans = -1
    else:
        n, m = data[0], data[1]
        vals = data[2:2 + 3 * m]
        if n <= 1:
            ans = 0
        else:
            edges = []
            for i in range(m):
                u, v, w = vals[3 * i], vals[3 * i + 1], vals[3 * i + 2]
                if u != v:
                    edges.append((w, u, v))
            edges.sort()
            parent = list(range(n))
            size = [1] * n

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            total = 0
            taken = 0
            for w, u, v in edges:
                ru, rv = find(u), find(v)
                if ru == rv:
                    continue
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == n - 1:
                    break
            ans = total if taken == n - 1 else -1
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w", encoding="utf-8") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
