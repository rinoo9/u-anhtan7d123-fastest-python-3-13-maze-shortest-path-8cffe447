import os

_WALL_TABLE = bytes(1 if i == 35 else 0 for i in range(256))
_INF = 1 << 30


def solve_block(block):
    rows = block.split(b"\n")
    cols = len(rows[0])
    width = cols + 2
    border = b"#" * width
    grid = border + b"".join(b"#" + row + b"#" for row in rows) + border
    wall = bytearray(grid.translate(_WALL_TABLE))
    stride = cols + 1
    s_row, s_col = divmod(block.find(b"S"), stride)
    e_row, e_col = divmod(block.find(b"E"), stride)
    start = (s_row + 1) * width + s_col + 1
    goal = (e_row + 1) * width + e_col + 1
    # Signed distance map: positive means reached from S with value
    # distance + 1, negative means reached from E with value
    # -(distance + 1), and zero means not reached yet.
    dist = [0] * len(grid)
    dist[start] = 1
    dist[goal] = -1
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    best = _INF
    while front_a and front_b and depth_a + depth_b < best:
        if len(front_a) <= len(front_b):
            nxt = []
            append = nxt.append
            mark = depth_a + 2
            for cell in front_a:
                for nb in (cell - 1, cell + 1, cell - width, cell + width):
                    if wall[nb]:
                        continue
                    seen = dist[nb]
                    if seen == 0:
                        dist[nb] = mark
                        append(nb)
                    elif seen < 0:
                        cand = depth_a - seen
                        if cand < best:
                            best = cand
            front_a = nxt
            depth_a += 1
        else:
            nxt = []
            append = nxt.append
            mark = -(depth_b + 2)
            for cell in front_b:
                for nb in (cell - 1, cell + 1, cell - width, cell + width):
                    if wall[nb]:
                        continue
                    seen = dist[nb]
                    if seen == 0:
                        dist[nb] = mark
                        append(nb)
                    elif seen > 0:
                        cand = depth_b + seen
                        if cand < best:
                            best = cand
            front_b = nxt
            depth_b += 1
    return -1 if best == _INF else best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(in_dir):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read().strip(b"\n")
        answers = [str(solve_block(block)) for block in data.split(b"\n\n")]
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as fh:
            fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
