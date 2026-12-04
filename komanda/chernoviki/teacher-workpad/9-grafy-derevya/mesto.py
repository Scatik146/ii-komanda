# Свободное место для подписи: не задевает отрезки, другие подписи и кружки (учитель 22:19)
def peresek(seg, r, zap=3):
    x1, y1, x2, y2 = seg; a, b, c, d = r[0]-zap, r[1]-zap, r[2]+zap, r[3]+zap
    for k in range(61):
        t = k / 60; x, y = x1 + t*(x2-x1), y1 + t*(y2-y1)
        if a <= x <= c and b <= y <= d: return True
    return False

def nakladka(r1, r2):
    return not (r1[2] < r2[0] or r2[2] < r1[0] or r1[3] < r2[1] or r2[3] < r1[1])

def svobodno(r, otrezki, zanyato, svoj=None):
    return (not any(peresek(q, r) for q in otrezki if q is not svoj)
            and not any(nakladka(r, z) for z in zanyato))

def kruzhok_kak_pryamoug(x, y, rr):
    return (x - rr, y - rr, x + rr, y + rr)
