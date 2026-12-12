import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(n for n in os.listdir(in_dir) if not n.startswith("."))
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = list(map(int, f.read().split()))
    if len(data) < 2:
        ans = -1
    else:
        n, m = data[0], data[1]
        if n <= 1:
            ans = 0
        else:
            lim = min(3 * m, len(data) - 2)
            edges = [(data[i + 2], data[i], data[i + 1])
                     for i in range(2, 2 + lim, 3) if data[i] != data[i + 1]]
            edges.sort()
            parent = list(range(n))
            size = [1] * n
            find_parent = parent
            find_size = size

            def find(x):
                while find_parent[x] != x:
                    find_parent[x] = find_parent[find_parent[x]]
                    x = find_parent[x]
                return x

            total = 0
            taken = 0
            for w, u, v in edges:
                ru, rv = find(u), find(v)
                if ru == rv:
                    continue
                if find_size[ru] < find_size[rv]:
                    ru, rv = rv, ru
                find_parent[rv] = ru
                find_size[ru] += find_size[rv]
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
