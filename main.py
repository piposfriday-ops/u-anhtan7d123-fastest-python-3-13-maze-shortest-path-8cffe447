# SPDX-License-Identifier: MIT
import os

WALL_NL = bytes.maketrans(b'\n', b'#')

def solve(block):
    cols = block.find(b'\n')
    if cols < 0:
        cols = len(block)
    stride = cols + 1
    grid = block.translate(WALL_NL)
    start = grid.find(b'S')
    goal = grid.find(b'E')
    seen = bytearray(len(grid))
    seen[start] = 1
    queue = [start]
    head = 0
    dist = 0
    size = len(grid)
    while head < len(queue):
        dist += 1
        level_end = len(queue)
        while head < level_end:
            cell = queue[head]; head += 1
            for nb in (cell + 1, cell - 1, cell + stride, cell - stride):
                if 0 <= nb < size and not seen[nb] and grid[nb] != 35:
                    if nb == goal:
                        return dist
                    seen[nb] = 1
                    queue.append(nb)
    return -1

def main():
    name = os.listdir('/input')[0]
    data = open('/input/' + name, 'rb').read()
    answers = [str(solve(block)) for block in data.rstrip(b'\n').split(b'\n\n')]
    os.makedirs('/output', exist_ok=True)
    open('/output/' + name[:-3] + '.out', 'w').write('\n'.join(answers) + '\n')

main()
