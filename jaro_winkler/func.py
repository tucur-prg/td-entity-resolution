
# Winkler補正の適応範囲
_DEFAULT_THRESHOLD = 0.7

# 配列参照の定数
_THREE = 3

# Winkler補正の係数
_JW_COEF = 0.1

def similarity(s, t):
    if s == t:
        return 1.0

    mtp = _matches(s, t)
    m = mtp[0] # マッチ数
    if m == 0:
        return 0.0

    # Jaro計算
    j = ((m / len(s) + m / len(t) + (m  - mtp[1]) / m)) / _THREE
    jw = j

    # Winkler補正
    if j > _DEFAULT_THRESHOLD:
        jw = j + min(_JW_COEF, 1.0 / mtp[_THREE]) * mtp[2] * (1 - j)

    return jw

def distance(s, t):
    return 1.0 - similarity(s, t)

def _matches(s, t):
    if len(s) > len(t):
        _max = s
        _min = t
    else:
        _max = t
        _min = s

    # 探索範囲
    _range = max(len(_max) // 2 - 1, 0)

    # 管理配列
    match_indexes = [-1] * len(_min)
    match_flags = [False] * len(_max)

    # マッチ文字探索
    matches = 0
    for mi in range(len(_min)):
        c1 = _min[mi]

        xi_s = max(mi - _range, 0)
        xi_e = min(mi + _range + 1, len(_max))

        for xi in range(xi_s, xi_e):
            if not match_flags[xi] and c1 == _max[xi]:
                match_indexes[mi] = xi
                match_flags[xi] = True
                matches += 1
                break

    # マッチ文字列 MIN側
    ms1 = [''] * matches
    si = 0
    for i in range(len(_min)):
        if match_indexes[i] != -1:
            ms1[si] = _min[i]
            si += 1

    # マッチ文字列 MAX側
    ms2 = [''] * matches
    si = 0
    for i in range(len(_max)):
        if match_flags[i]:
            ms2[si] = _max[i]
            si += 1

    # 転置計算
    transpositions = 0
    for mi in range(len(ms1)):
        if ms1[mi] != ms2[mi]:
            transpositions += 1

    # Prefix計算
    prefix = 0
    for mi in range(len(_min)):
        if s[mi] == t[mi]:
            prefix += 1
        else:
            break

    return [matches, transpositions // 2, prefix, len(_max)]
