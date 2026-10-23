def numLeaves(self):
    result = 0
    i = len(self._data)-1
    ch_pos = 2*i + 1
    while ch_pos > len(self._data) - 1:
        ch_pos=2*i+1
        result += 1
        i -= 1
    return result