import os


def main():
    in_dir = "/input" if os.path.isdir("/input") else "input"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    # Header first: fewer edges than a spanning tree needs (loops only
    # make it worse) means disconnected, without parsing the rest.
    head = data.split(None, 2)
    n = int(head[0])
    m = int(head[1]) if len(head) > 1 else 0

    if n <= 1:
        ans = "0"
    elif m < n - 1:
        ans = "-1"
    else:
        # Flat parse in C, then strided slices split the columns.
        nums = list(map(int, data.split()))
        del data
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        del nums
        # Sorting edge indices by weight (key lookups in C) beats
        # building and sorting (weight, u, v) tuples, especially when
        # many weights repeat and tuple ties fall through to u and v.
        order = sorted(range(len(ws)), key=ws.__getitem__)

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            ru = us[i]
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = vs[i]
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += ws[i]
                taken += 1
                if taken == need:
                    break
        ans = str(total) if taken == need else "-1"

    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(ans + "\n")


main()
