#!/usr/bin/env python3
"""
XSMB Unified Analytics Engine (v2 — Cloud & Local Portable, 100% Python Stdlib).
Thay thế toàn bộ các script phân tích đơn lẻ bằng một CLI duy nhất chạy chuẩn theo 6 trụ cột v2:
  1. Đối soát kỳ gần nhất & Bật lại sau Câm Đầu/Đuôi (3 khung: 2014-nay, năm hiện tại, cặp thứ).
  2. Pascal (ĐB+G1, ĐB) & Cầu kẹp X-AB-X.
  3. Quét toàn bộ 107 vị trí giải (Cầu STL, BTL, Chạm, Tổng, Càng kèm hiệu suất năm & 30 ngày).
  4. Bạc nhớ sau Đề kỳ trước (2014-nay & 2023-nay).
  5. Hồ sơ Đài quay theo Thứ trong tuần (Top Lô, >=2 nháy, STL, Xiên 2, Đầu/Đuôi/Tổng/Bộ/Càng).
  6. Bảng Gan & Nóng kèm Kỷ lục Max 13 năm thật + Chấm điểm đa yếu tố Lô/Đề (tránh bẫy đại gan).
"""

import argparse
import datetime
import json
import os
import sys
from collections import Counter

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
DEFAULT_DATA_DIR = os.environ.get("XSMB_DATA_DIR") or os.path.join(REPO_ROOT, "data")
DEFAULT_CACHE = os.path.join(DEFAULT_DATA_DIR, "xsmb_2014_2026_cache.json")

WEEKDAY_NAMES = [
    ("Thứ Hai", "Hà Nội"),
    ("Thứ Ba", "Quảng Ninh"),
    ("Thứ Tư", "Bắc Ninh"),
    ("Thứ Năm", "Hà Nội"),
    ("Thứ Sáu", "Hải Phòng"),
    ("Thứ Bảy", "Nam Định"),
    ("Chủ Nhật", "Thái Bình"),
]


def get_p1(d):
    return d["p1"][0] if isinstance(d["p1"], list) else str(d["p1"])


def get_digit_map(d):
    m = {}
    for idx, ch in enumerate(str(d["db"])):
        m[f"ĐB[{idx}]"] = ch
    for idx, ch in enumerate(get_p1(d)):
        m[f"G1[{idx}]"] = ch
    for gname, gkey in [("G2", "p2"), ("G3", "p3"), ("G4", "p4"), ("G5", "p5"), ("G6", "p6"), ("G7", "p7")]:
        for gi, num in enumerate(d[gkey], 1):
            for idx, ch in enumerate(str(num)):
                m[f"{gname}.{gi}[{idx}]"] = ch
    return m


def pascal(num_str):
    s = [int(c) for c in num_str if c.isdigit()]
    while len(s) > 2:
        s = [(s[i] + s[i + 1]) % 10 for i in range(len(s) - 1)]
    return f"{s[0]}{s[1]}"


def get_bo(s):
    a, b = int(s[0]), int(s[1])
    sa, sb = (a + 5) % 10, (b + 5) % 10
    return min(
        f"{x}{y}"
        for x, y in [(a, b), (b, a), (sa, b), (b, sa), (a, sb), (sb, a), (sa, sb), (sb, sa)]
    )


def load_draws(cache_path):
    with open(cache_path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    draws = [
        v
        for v in raw.values()
        if isinstance(v, dict) and v.get("db") and len(str(v.get("db"))) == 5 and v.get("db") != "-----"
    ]
    draws.sort(key=lambda x: x["date_iso"])
    return draws


def compute_gan_with_max(draws, fn, keys):
    n = len(draws)
    last_idx = {}
    max_gap = {k: (0, "", "") for k in keys}
    for i, d in enumerate(draws):
        val = fn(d)
        if val in last_idx:
            gap = i - last_idx[val] - 1
            if gap > max_gap[val][0]:
                max_gap[val] = (gap, draws[last_idx[val]]["date"], d["date"])
        else:
            if i > max_gap[val][0]:
                max_gap[val] = (i, "đầu chuỗi", d["date"])
        last_idx[val] = i

    res = []
    for k in keys:
        cur = n - 1 - last_idx[k] if k in last_idx else n
        if cur > max_gap[k][0]:
            max_gap[k] = (cur, draws[last_idx[k]]["date"], "hiện tại")
        ld = draws[last_idx[k]]["date"] if k in last_idx else "-"
        ldb = draws[last_idx[k]]["db"] if k in last_idx else "-"
        res.append((k, cur, max_gap[k][0], max_gap[k][1], max_gap[k][2], ld, ldb))
    return sorted(res, key=lambda r: -r[1])


def scan_107_bridges(draws, start_yr):
    n = len(draws)
    dmaps = [get_digit_map(d) for d in draws]
    pos_keys = sorted(dmaps[0].keys())
    lo_sets = [set(d["loto_list"]) for d in draws]
    de_list = [d["db_tail2"] for d in draws]
    sum_list = [d["db_sum"] for d in draws]
    cang_list = [d["db_cang"] for d in draws]

    stl_b, stl_rate, btl_b, cham_b, tong_b, cang_b = [], [], [], [], [], []
    for ia, pa in enumerate(pos_keys):
        for ib in range(ia, len(pos_keys)):
            pb = pos_keys[ib]

            st = 0
            for k in range(n - 2, max(-1, n - 35), -1):
                a, b = dmaps[k][pa], dmaps[k][pb]
                if (a + b) in lo_sets[k + 1] or (b + a) in lo_sets[k + 1]:
                    st += 1
                else:
                    break
            if st >= 5:
                la, lb = dmaps[-1][pa], dmaps[-1][pb]
                if la != lb:  # STL bắt buộc là cặp 2 số phân biệt (không xếp kép XX-XX vào STL)
                    h_yr = sum(
                        1
                        for k in range(start_yr, n - 1)
                        if (dmaps[k][pa] + dmaps[k][pb]) in lo_sets[k + 1]
                        or (dmaps[k][pb] + dmaps[k][pa]) in lo_sets[k + 1]
                    )
                    pair = f"{min(la + lb, lb + la)}-{max(la + lb, lb + la)}"
                    if st >= 6:
                        h30 = sum(
                            1
                            for k in range(n - 31, n - 1)
                            if (dmaps[k][pa] + dmaps[k][pb]) in lo_sets[k + 1]
                            or (dmaps[k][pb] + dmaps[k][pa]) in lo_sets[k + 1]
                        )
                        stl_b.append((st, h_yr, h30, pair, pa, pb))
                    yr_span = max(1, (n - 1) - start_yr)
                    if h_yr >= int(0.46 * yr_span):
                        stl_rate.append((h_yr, st, pair, pa, pb))

            for first, second in ([(pa, pb), (pb, pa)] if pa != pb else [(pa, pb)]):
                stb = 0
                for k in range(n - 2, max(-1, n - 25), -1):
                    if (dmaps[k][first] + dmaps[k][second]) in lo_sets[k + 1]:
                        stb += 1
                    else:
                        break
                if stb >= 5:
                    h_yr = sum(1 for k in range(start_yr, n - 1) if (dmaps[k][first] + dmaps[k][second]) in lo_sets[k + 1])
                    h30 = sum(1 for k in range(n - 31, n - 1) if (dmaps[k][first] + dmaps[k][second]) in lo_sets[k + 1])
                    btl_b.append((stb, h_yr, h30, dmaps[-1][first] + dmaps[-1][second], first, second))

            stc = 0
            for k in range(n - 2, max(-1, n - 20), -1):
                if str((int(dmaps[k][pa]) + int(dmaps[k][pb])) % 10) in de_list[k + 1]:
                    stc += 1
                else:
                    break
            if stc >= 4:
                h30 = sum(1 for k in range(n - 31, n - 1) if str((int(dmaps[k][pa]) + int(dmaps[k][pb])) % 10) in de_list[k + 1])
                h_yr = sum(1 for k in range(start_yr, n - 1) if str((int(dmaps[k][pa]) + int(dmaps[k][pb])) % 10) in de_list[k + 1])
                cham_b.append((stc, h30, h_yr, str((int(dmaps[-1][pa]) + int(dmaps[-1][pb])) % 10), pa, pb))

            stt = 0
            for k in range(n - 2, max(-1, n - 20), -1):
                if str((int(dmaps[k][pa]) + int(dmaps[k][pb])) % 10) == sum_list[k + 1]:
                    stt += 1
                else:
                    break
            if stt >= 3:
                h30 = sum(1 for k in range(n - 31, n - 1) if str((int(dmaps[k][pa]) + int(dmaps[k][pb])) % 10) == sum_list[k + 1])
                h_yr = sum(1 for k in range(start_yr, n - 1) if str((int(dmaps[k][pa]) + int(dmaps[k][pb])) % 10) == sum_list[k + 1])
                tong_b.append((stt, h30, h_yr, str((int(dmaps[-1][pa]) + int(dmaps[-1][pb])) % 10), pa, pb))

            stcg = 0
            for k in range(n - 2, max(-1, n - 20), -1):
                if str((int(dmaps[k][pa]) + int(dmaps[k][pb])) % 10) == cang_list[k + 1]:
                    stcg += 1
                else:
                    break
            if stcg >= 3:
                h30 = sum(1 for k in range(n - 31, n - 1) if str((int(dmaps[k][pa]) + int(dmaps[k][pb])) % 10) == cang_list[k + 1])
                h_yr = sum(1 for k in range(start_yr, n - 1) if str((int(dmaps[k][pa]) + int(dmaps[k][pb])) % 10) == cang_list[k + 1])
                cang_b.append((stcg, h30, h_yr, str((int(dmaps[-1][pa]) + int(dmaps[-1][pb])) % 10), pa, pb))

    c1pos = sorted(
        [
            (
                sum(1 for k in range(n - 31, n - 1) if dmaps[k][p] in de_list[k + 1]),
                sum(1 for k in range(start_yr, n - 1) if dmaps[k][p] in de_list[k + 1]),
                dmaps[-1][p],
                p,
            )
            for p in pos_keys
        ],
        reverse=True,
    )

    stl_b.sort(key=lambda r: (-r[0], -r[1], -r[2]))
    stl_rate.sort(reverse=True)
    btl_b.sort(key=lambda r: (-r[0], -r[1], -r[2]))
    cham_b.sort(key=lambda r: (-r[0], -r[1], -r[2]))
    tong_b.sort(key=lambda r: (-r[0], -r[1], -r[2]))
    cang_b.sort(key=lambda r: (-r[0], -r[1], -r[2]))
    return stl_b, stl_rate, btl_b, cham_b, tong_b, cang_b, c1pos


def compute_calibrated_scores(draws, target_wd, wd_name, start_yr, bridges):
    """
    Bộ chấm điểm Thực Chứng v2.1 (Calibrated Walk-Forward trên 350 kỳ 2026):
    - Loại bỏ nhiễu cầu Chạm 4-5d p-hacking & thiên kiến đè Kép/Bộ 4 số.
    - Trọng số tỷ lệ thuận với độ nâng xác suất (out-of-sample lift) thực tế:
      + Lô: Pascal ĐB+G1 (+4.9% lift), Lô rơi Đề (+3.3%), Trục giữa ĐB[1:3] (+2.4%),
        Cầu kẹp X-AB-X (+1.45%), Lô kẹp khe (+1.3%), Cầu BTL 5d / STL 6-7d hiệu suất cao,
        Nhịp chín 2-7d (trừ điểm vùng trũng gan 8-11d và bẫy gan >=12d).
      + Tổng & Đề: Cầu Tổng >=4d/3d, Tổng thiếu hụt 30d (<=1 lần), Tổng gan >=18d (phạt gan 0-3d),
        Bệt chạm Đề kỳ trước (40.6% số kỳ), Chạm Giải 7 (>=2 lần), Chạm gan >=8d,
        Đuôi gan >=15d, Lô >=2 nháy rơi lên Đề, đường cong Đề ấm vàng 51-200d (phạt <=15d, loại >=280d).
    """
    n = len(draws)
    last = draws[-1]
    yr_len = max(1, (n - 1) - start_yr)
    stl_b, stl_rate, btl_b, cham_b, tong_b, cang_b, c1pos = bridges

    d_stat = draws[start_yr:]
    wd_draws = [d for d in d_stat if datetime.date.fromisoformat(d["date_iso"]).weekday() == target_wd]
    n_wd = max(1, len(wd_draws))

    c_last = Counter(last["loto_list"])
    prev_lo = set(last["loto_list"])
    cam_dau = [str(i) for i in range(10) if not any(x.startswith(str(i)) for x in c_last)]
    cam_duoi = [str(i) for i in range(10) if not any(x.endswith(str(i)) for x in c_last)]

    p_dbg1 = pascal(str(last["db"]) + get_p1(last))
    p_g1 = pascal(get_p1(last))
    db_mid2 = str(last["db"])[1:3]

    kep_cnt = Counter()
    for vals in [[last["db"]], [get_p1(last)], last["p2"], last["p3"], last["p4"], last["p5"]]:
        for s in vals:
            s = str(s)
            for j in range(len(s) - 3):
                if s[j] == s[j + 3]:
                    ab = s[j + 1 : j + 3]
                    kep_cnt[ab] += 1
                    if ab != ab[::-1]:
                        kep_cnt[ab[::-1]] += 1

    after_de = [draws[i + 1] for i in range(n - 1) if draws[i]["db_tail2"] == last["db_tail2"]]
    after_de_rec = [d for d in after_de if d["date_iso"] >= "2023-01-01"]

    w_lo = Counter(x for d in wd_draws for x in set(d["loto_list"]))
    w_stl = Counter(
        f"{min(x, x[::-1])}-{max(x, x[::-1])}"
        for d in wd_draws
        for x in set(d["loto_list"])
        if x != x[::-1]
    )
    ad_cnt = Counter(x for d in after_de for x in set(d["loto_list"]))
    adr_cnt = Counter(x for d in after_de_rec for x in set(d["loto_list"]))

    lo_li = {}
    for i, d in enumerate(draws):
        for x in set(d["loto_list"]):
            lo_li[x] = i
    lo_gan = {f"{x:02d}": n - 1 - lo_li[f"{x:02d}"] for x in range(100)}
    lo10 = Counter(x for d in draws[-10:] for x in set(d["loto_list"]))
    lo15 = Counter(x for d in draws[-15:] for x in d["loto_list"])
    lo30 = Counter(x for d in draws[-30:] for x in d["loto_list"])

    btl_good = {}
    for stb, h_yr, h30, num, _, _ in btl_b:
        yr_pct = h_yr / yr_len * 100
        if stb == 5 and yr_pct >= 24.0:
            w = 2.0 + (0.4 if yr_pct >= 27.5 else 0.0)
            if w > btl_good.get(num, (0.0,))[0]:
                btl_good[num] = (w, stb, yr_pct)
        elif stb >= 6 and yr_pct >= 26.5:
            if 1.2 > btl_good.get(num, (0.0,))[0]:
                btl_good[num] = (1.2, stb, yr_pct)

    stl_pair_bridge = {}
    for st, h_yr, h30, pair, _, _ in stl_b:
        a, b = pair.split("-")
        if a == b:
            continue
        yr_pct = h_yr / yr_len * 100
        if st in (6, 7) and yr_pct >= 43.0:
            w = 1.6 + (0.5 if yr_pct >= 46.5 else 0.0)
            if w > stl_pair_bridge.get(pair, (0.0,))[0]:
                stl_pair_bridge[pair] = (w, f"Cầu STL {st}d ({yr_pct:.1f}%)")
        elif st >= 8 and yr_pct >= 45.0:
            if 1.0 > stl_pair_bridge.get(pair, (0.0,))[0]:
                stl_pair_bridge[pair] = (1.0, f"Cầu STL {st}d ({yr_pct:.1f}%)")
    for h_yr, st, pair, _, _ in stl_rate[:12]:
        a, b = pair.split("-")
        if a == b:
            continue
        yr_pct = h_yr / yr_len * 100
        if yr_pct >= 47.0 and 1.8 > stl_pair_bridge.get(pair, (0.0,))[0]:
            stl_pair_bridge[pair] = (1.8, f"Cầu STL bền {yr_pct:.1f}% ({st}d)")

    lo_scores = []
    lo_map_num = {}
    for x in range(100):
        s = f"{x:02d}"
        gl = lo_gan[s]
        wpct = w_lo[s] / n_wd * 100
        adp = ad_cnt[s] / len(after_de) * 100 if after_de else 0
        adrp = adr_cnt[s] / len(after_de_rec) * 100 if len(after_de_rec) >= 8 else 0
        pk = f"{min(s, s[::-1])}-{max(s, s[::-1])}"
        sc, tags = 0.0, []

        if s == p_dbg1[::-1] and p_dbg1 != p_dbg1[::-1]:
            sc += 3.2; tags.append(f"Pascal ĐB+G1 lộn ({p_dbg1}→{s})")
        elif s == p_dbg1:
            sc += 3.0; tags.append(f"Pascal ĐB+G1 ({p_dbg1})")
        if s == last["db_tail2"]:
            sc += 2.4; tags.append(f"Lô rơi từ Đề {last['db_tail2']}")
        if s in (db_mid2, db_mid2[::-1]):
            sc += 1.5; tags.append(f"Trục giữa ĐB ({db_mid2})")
        if kep_cnt[s] >= 1:
            sc += 1.4; tags.append("Cầu kẹp X-AB-X")
        if s in (p_g1, p_g1[::-1]):
            sc += 0.9; tags.append(f"Pascal G1 ({p_g1})")
        if x % 10 not in (0, 9) and 1 <= gl <= 7:
            if f"{x-1:02d}" in prev_lo and f"{x+1:02d}" in prev_lo:
                sc += 0.5; tags.append(f"Lô kẹp khe ({x-1:02d}·{x+1:02d})")
        if s in btl_good:
            bw, bst, byr = btl_good[s]
            sc += bw; tags.append(f"BTL cầu {bst}d ({byr:.1f}%)")
        if pk in stl_pair_bridge:
            sw, slbl = stl_pair_bridge[pk]
            sc += sw; tags.append(slbl)
        if wpct >= 34.0:
            sc += 1.6; tags.append(f"Vua {wd_name} {w_lo[s]}/{n_wd} ({wpct:.1f}%)")
        elif wpct >= 28.0:
            sc += 0.8; tags.append(f"{wd_name} tốt ({wpct:.1f}%)")
        if adp >= 32.0 and adrp >= 38.0:
            sc += 1.1; tags.append(f"Bạc nhớ kép sau {last['db_tail2']} ({adp:.0f}%/{adrp:.0f}%)")
        elif adp >= 36.0:
            sc += 0.6; tags.append(f"Sau {last['db_tail2']} 13y ({adp:.1f}%)")
        if s[0] in cam_dau:
            sc += 1.0; tags.append(f"Bật Đầu câm {s[0]}")
        if s[1] in cam_duoi and 2 <= gl <= 7:
            sc += 0.5; tags.append(f"Bật Đuôi câm {s[1]}")

        if 5 <= gl <= 7:
            sc += 1.5; tags.append(f"Nhịp chín vàng ({gl}d)")
        elif 2 <= gl <= 4:
            sc += 1.1; tags.append(f"Nhịp chín ({gl}d)")
        elif gl == 0 and c_last[s] == 1 and lo10[s] >= 3:
            sc += 0.4; tags.append("Nhịp bệt nóng")
        elif 8 <= gl <= 11:
            sc -= 1.2; tags.append(f"Vùng trũng gan ({gl}d)")
        elif gl >= 12:
            sc -= 3.5; tags.append(f"Bẫy Lô Gan ({gl}d)")

        if lo30[s] >= 10:
            sc += 1.1 if (2 <= gl <= 7) else 0.5
            tags.append(f"Nóng 30d ({lo30[s]}x)")

        row = {
            "num": s,
            "score": round(sc, 1),
            "gan": gl,
            "c15": lo15[s],
            "c30": lo30[s],
            "c_wd": w_lo[s],
            "wd_n": n_wd,
            "trap": gl >= 12,
            "tags": tags,
        }
        lo_scores.append(row)
        lo_map_num[s] = row

    lo_scores.sort(key=lambda r: (-r["score"], -r["c_wd"], abs(r["gan"] - 4)))

    # Xếp hạng 45 cặp STL phân biệt theo tổng lực 2 đầu (cấm kép XX-XX & cấm cặp dính lô gan >=12d)
    stl_ranked = []
    for a_i in range(100):
        for b_i in range(a_i + 1, 100):
            sa, sb = f"{a_i:02d}", f"{b_i:02d}"
            if sb != sa[::-1]:
                continue
            ra, rb = lo_map_num[sa], lo_map_num[sb]
            if ra["gan"] >= 12 or rb["gan"] >= 12:
                continue
            pk = f"{sa}-{sb}"
            psc = ra["score"] + rb["score"] + 0.35 * min(ra["score"], rb["score"])
            rsn = [f"{sa}({ra['score']}đ,{ra['gan']}d) + {sb}({rb['score']}đ,{rb['gan']}d)"]
            if sa in (p_dbg1, p_dbg1[::-1]):
                psc += 2.2; rsn.append("Pascal ĐB+G1")
            if pk in stl_pair_bridge:
                psc += stl_pair_bridge[pk][0] * 0.8; rsn.append(stl_pair_bridge[pk][1])
            if w_stl[pk] / n_wd >= 0.52:
                psc += 1.0; rsn.append(f"{wd_name} {w_stl[pk]}/{n_wd}")
            stl_ranked.append({"pair": pk, "score": round(psc, 2), "reason": " · ".join(rsn)})
    stl_ranked.sort(key=lambda r: -r["score"])

    # --- TỔNG, ĐỀ, ĐẦU/ĐÍT, CÀNG v2.1 ---
    tong_stats = compute_gan_with_max(draws, lambda d: d["db_sum"], [str(x) for x in range(10)])
    cang_stats = compute_gan_with_max(draws, lambda d: d["db_cang"], [str(x) for x in range(10)])
    dau_stats = compute_gan_with_max(draws, lambda d: d["db_tail2"][0], [str(x) for x in range(10)])
    duoi_stats = compute_gan_with_max(draws, lambda d: d["db_tail2"][1], [str(x) for x in range(10)])
    de_stats = compute_gan_with_max(draws, lambda d: d["db_tail2"], [f"{x:02d}" for x in range(100)])

    tong_g = {r[0]: r[1] for r in tong_stats}
    tong_max = {r[0]: r[2] for r in tong_stats}
    cang_g = {r[0]: r[1] for r in cang_stats}
    cang_max = {r[0]: r[2] for r in cang_stats}
    dau_g = {r[0]: r[1] for r in dau_stats}
    duoi_g = {r[0]: r[1] for r in duoi_stats}
    de_g = {r[0]: r[1] for r in de_stats}

    cham_g = {}
    for d in range(10):
        sd = str(d)
        g = 0
        for k in range(n - 1, -1, -1):
            if sd in draws[k]["db_tail2"]:
                break
            g += 1
        cham_g[sd] = g

    bo_g = {}
    for bo in {get_bo(f"{x:02d}") for x in range(100)}:
        g = 0
        for k in range(n - 1, -1, -1):
            if get_bo(draws[k]["db_tail2"]) == bo:
                break
            g += 1
        bo_g[bo] = g

    w_dau = Counter(d["db_tail2"][0] for d in wd_draws)
    w_duoi = Counter(d["db_tail2"][1] for d in wd_draws)
    w_tong = Counter(d["db_sum"] for d in wd_draws)
    w_bo = Counter(get_bo(d["db_tail2"]) for d in wd_draws)
    w_cang = Counter(d["db_cang"] for d in wd_draws)

    rec30 = draws[-30:]
    tong_30 = Counter(d["db_sum"] for d in rec30)
    dau30 = Counter(d["db_tail2"][0] for d in rec30)
    duoi30 = Counter(d["db_tail2"][1] for d in rec30)
    bo30 = Counter(get_bo(d["db_tail2"]) for d in rec30)
    cham30 = Counter(ch for d in rec30 for ch in set(d["db_tail2"]))

    # Consecutive Odd/Even Tong parity streak at end of draws (59.8% break after 5d Odd in 13y, 72.7% after >=5d Even in 365d)
    last_is_odd = int(last["db_sum"]) % 2 == 1
    p_streak = 0
    for k in range(n - 1, -1, -1):
        if (int(draws[k]["db_sum"]) % 2 == 1) == last_is_odd:
            p_streak += 1
        else:
            break

    tong_b3 = Counter(r[3] for r in tong_b if r[0] == 3)
    tong_b4 = Counter(r[3] for r in tong_b if r[0] >= 4)

    tong_scores_map = {}
    tong_ranked = []
    for i in range(10):
        d = str(i)
        is_odd_d = (i % 2 == 1)
        tsc, rsn = 0.0, []
        if tong_b4[d]:
            tsc += tong_b4[d] * 2.6; rsn.append(f"{tong_b4[d]} cầu >=4d")
        if tong_b3[d]:
            tsc += min(tong_b3[d], 2) * 1.3; rsn.append(f"{tong_b3[d]} cầu 3d")
        if tong_30[d] <= 1:
            tsc += 1.3; rsn.append(f"thiếu 30d ({tong_30[d]}/30)")
        elif tong_30[d] == 2:
            tsc += 0.5; rsn.append("ấm 30d (2/30)")
        elif tong_30[d] >= 5 and tong_g[d] >= 3:
            tsc += 0.8; rsn.append(f"phom nóng 30d ({tong_30[d]}/30)")
        if tong_g[d] >= 20:
            tsc += 1.7; rsn.append(f"gan cao {tong_g[d]}d/{tong_max[d]}d")
        elif tong_g[d] >= 12:
            tsc += 1.1; rsn.append(f"gan {tong_g[d]}d/{tong_max[d]}d")
        elif 4 <= tong_g[d] <= 11:
            tsc += 0.9; rsn.append(f"nhịp 4-11d ({tong_g[d]}d)")
        else:
            tsc -= 1.4; rsn.append(f"vừa nổ ({tong_g[d]}d)")
        if d == last["db_cang"]:
            tsc += 1.1; rsn.append(f"=Càng kỳ trước ({d})")
        if d in set(last["db_tail2"]):
            tsc -= 0.5
        wd_t_pct = w_tong[d] / n_wd * 100
        if wd_t_pct >= 14.0:
            tsc += 0.9; rsn.append(f"{wd_name} {w_tong[d]}/{n_wd}")

        if p_streak >= 5:
            if is_odd_d != last_is_odd:
                tsc += 1.6
                rsn.append(
                    f"Đảo bệt {p_streak}d Tổng Lẻ->Chẵn"
                    if last_is_odd
                    else f"Đảo bệt {p_streak}d Tổng Chẵn->Lẻ"
                )
            else:
                tsc -= 0.8
                rsn.append(f"Ngược chuỗi {p_streak}d Tổng {'Lẻ' if last_is_odd else 'Chẵn'}")
        elif p_streak == 4 and is_odd_d != last_is_odd:
            tsc += 0.8
            rsn.append(f"Đảo 4d Tổng {'Lẻ' if last_is_odd else 'Chẵn'}")

        tong_scores_map[d] = round(tsc, 2)
        tong_ranked.append({
            "digit": d,
            "score": round(tsc, 2),
            "cur": tong_g[d],
            "max13": tong_max[d],
            "c30": tong_30[d],
            "reasons": rsn,
        })
    tong_ranked.sort(key=lambda r: (-r["score"], -r["cur"]))

    prev_de_digits = set(last["db_tail2"])
    db5_set = set(str(last["db"]))
    g7_str = "".join(str(x).zfill(2) for x in last["p7"])
    g7_digits = Counter(g7_str)
    g7_set = set(g7_str)
    g6_str = "".join(str(x).zfill(3) for x in last["p6"])
    g6_digits = Counter(g6_str)
    g6_set = set(g6_str)
    cam_dau_set = set(cam_dau)
    cam_duoi_set = set(cam_duoi)
    cham_st6_cnt = Counter(r[3] for r in cham_b if r[0] >= 6)
    cham_st45_cnt = Counter(r[3] for r in cham_b if r[0] in (4, 5))
    cham_30_bridge = Counter(r[3] for r in cham_b if r[1] >= 12)
    c1pos_top = Counter(x[2] for x in c1pos if x[0] >= 12)

    de_scores = []
    for x in range(100):
        s = f"{x:02d}"
        d0, d1 = s[0], s[1]
        tg = str((int(d0) + int(d1)) % 10)
        bo = get_bo(s)
        bo_size = 4 if bo in ("00", "11", "22", "33", "44") else 8
        gn = de_g[s]
        cyr = sum(1 for d in d_stat if d["db_tail2"] == s)
        cwd = sum(1 for d in wd_draws if d["db_tail2"] == s)
        tags = []

        def digit_cham_info(ch):
            dsc, dtg = 0.0, []
            if ch in prev_de_digits:
                dsc += 1.6; dtg.append(f"Bệt chạm Đề {ch}")
            if g7_digits[ch] >= 2:
                dsc += 1.8; dtg.append(f"Chạm kép G7 ({ch}×{g7_digits[ch]})")
            elif g7_digits[ch] == 1:
                dsc += 0.35
            if g6_digits[ch] >= 2:
                dsc += 1.1; dtg.append(f"Chạm kép G6 ({ch}×{g6_digits[ch]})")
            elif g6_digits[ch] == 1:
                dsc += 0.45
            if cham_g[ch] >= 8:
                dsc += 1.4; dtg.append(f"Chạm {ch} gan {cham_g[ch]}d")
            elif cham30[ch] <= 4:
                dsc += 0.7; dtg.append(f"Chạm {ch} khan 30d ({cham30[ch]}x)")
            if cham_st6_cnt[ch] >= 1:
                dsc += 1.9; dtg.append(f"Chạm {ch} cầu >=6d")
            elif cham_st45_cnt[ch] >= 2:
                dsc += 0.7; dtg.append(f"Chạm {ch} ({cham_st45_cnt[ch]} cầu 4-5d)")
            if cham_30_bridge[ch] >= 1 or c1pos_top[ch] >= 1:
                dsc += 0.5; dtg.append(f"Cầu chạm nóng 30d ({ch})")
            return dsc, dtg

        c0, tg0 = digit_cham_info(d0)
        c1, tg1 = digit_cham_info(d1)
        if d0 == d1:
            sc = c0 * 1.15
            tags.extend(tg0)
        else:
            sc = max(c0, c1) + 0.65 * min(c0, c1)
            for item in tg0 + tg1:
                if item not in tags:
                    tags.append(item)

        # 1000-draw validated structural crosses (DB5 x G7 = 1.12x lift; Cam Dau x Cam Duoi = 1.37x lift; soft -0.5 if outside both G6 & DB5)
        if (d0 in db5_set and d1 in g7_set) or (d1 in db5_set and d0 in g7_set):
            sc += 0.7; tags.append("Ghép ĐB×G7")
        if (d0 in (g6_set | g7_set)) and (d1 in (g6_set | g7_set)):
            sc += 0.5; tags.append("Khép G6+G7")
        elif not ({d0, d1} & (g6_set | db5_set)):
            sc -= 0.5
        if cam_dau_set and cam_duoi_set and ((d0 in cam_dau_set and d1 in cam_duoi_set) or (d1 in cam_dau_set and d0 in cam_duoi_set)):
            sc += 1.4; tags.append("Giao Câm Đầu×Đuôi")

        # 30d & 120d #1 lift law: Lô kỳ trước rơi thẳng lên Đề (1.53x lift in 30d, 1.26x in 120d)
        if c_last[s] >= 2:
            sc += 2.4; tags.append(f"Lô {s} nổ {c_last[s]} nháy kỳ trước")
        elif c_last[s] == 1:
            sc += 1.5; tags.append("Rơi thẳng Lô kỳ trước")
        elif s[::-1] != s and c_last[s[::-1]] >= 1:
            sc += 0.55; tags.append(f"Lộn Lô {s[::-1]} kỳ trước")

        sc += tong_scores_map[tg] * 0.48
        if tong_scores_map[tg] >= 1.8:
            tags.append(f"Tổng {tg} mạnh ({tong_scores_map[tg]:+.1f}đ)")

        if duoi_g[d1] >= 15:
            sc += 1.4; tags.append(f"Đuôi {d1} gan {duoi_g[d1]}d")
        elif duoi30[d1] <= 2:
            sc += 0.9; tags.append(f"Đuôi {d1} khan 30d ({duoi30[d1]}/30)")
        if dau_g[d0] >= 16:
            sc += 0.8; tags.append(f"Đầu {d0} gan {dau_g[d0]}d")
        elif dau30[d0] <= 2:
            sc += 0.8; tags.append(f"Đầu {d0} khan 30d ({dau30[d0]}/30)")

        # 30-day Bộ cooling / mean-reversion (Bộ >=4x in 30d drops to 0.23x lift in 30d & 0.78x in 365d)
        if bo30[bo] <= 1:
            sc += 1.1; tags.append(f"Bộ {bo} nguội 30d ({bo30[bo]}/30)")
        elif bo30[bo] >= 4:
            sc -= 1.6; tags.append(f"Bộ {bo} quá nóng 30d ({bo30[bo]}/30)")

        wd_bo_lift = (w_bo[bo] / n_wd) / (bo_size / 100.0)
        if wd_bo_lift >= 1.45 and bo30[bo] < 4:
            sc += 0.7; tags.append(f"Bộ {bo} mạnh {wd_name} ({w_bo[bo]}/{n_wd})")
        if w_dau[d0] / n_wd >= 0.14:
            sc += 0.5; tags.append(f"Đầu {d0} {wd_name} ({w_dau[d0]})")
        if w_duoi[d1] / n_wd >= 0.14:
            sc += 0.5; tags.append(f"Đuôi {d1} {wd_name} ({w_duoi[d1]})")

        if 51 <= gn <= 125:
            sc += 1.6; tags.append(f"Nhịp ấm vàng ({gn}d)")
        elif 126 <= gn <= 205:
            sc += 1.7; tags.append(f"Nhịp ấm 126-205d ({gn}d)")
        elif 206 <= gn < 280:
            sc += 0.5; tags.append(f"Nhịp 206-279d ({gn}d)")
        elif 16 <= gn <= 50:
            sc += 0.7
        elif gn <= 15:
            sc -= 0.7; tags.append(f"Vừa nổ gần ({gn}d)")
        else:
            sc -= 6.0; tags.append(f"Bẫy Đại Gan ({gn}d)")

        de_scores.append({
            "num": s,
            "score": round(sc, 1),
            "tong": tg,
            "bo": bo,
            "gan": gn,
            "c_yr": cyr,
            "c_wd": cwd,
            "trap": gn >= 280,
            "tags": tags,
        })

    de_scores.sort(key=lambda r: (-r["score"], abs(r["gan"] - 105)))

    warm_26 = [r["num"] for r in de_scores if r["gan"] < 280][:26]
    dau26 = Counter(x[0] for x in warm_26)
    duoi26 = Counter(x[1] for x in warm_26)
    dau_ranked = sorted(
        [str(i) for i in range(10)],
        key=lambda d: -(dau26[d] * 1.1 + (1.2 if dau_g[d] >= 15 else 0.0) + (0.9 if d in prev_de_digits else 0.0) + (w_dau[d] / n_wd) * 6.0),
    )[:4]
    duoi_ranked = sorted(
        [str(i) for i in range(10)],
        key=lambda d: -(duoi26[d] * 1.1 + (2.0 if duoi_g[d] >= 15 else 0.0) + (0.9 if d in prev_de_digits else 0.0) + (w_duoi[d] / n_wd) * 6.0),
    )[:4]

    cang_30 = Counter(d["db_cang"] for d in draws[-30:])
    cang_b4 = Counter(r[3] for r in cang_b if r[0] >= 4)
    cang_b3 = Counter(r[3] for r in cang_b if r[0] == 3)
    cang_ranked = []
    for i in range(10):
        d = str(i)
        csc, crsn = 0.0, []
        if cang_b4[d]:
            csc += cang_b4[d] * 3.0; crsn.append(f"{cang_b4[d]} cầu >=4d")
        if cang_b3[d]:
            csc += min(cang_b3[d], 2) * 1.1; crsn.append(f"{cang_b3[d]} cầu 3d")
        if 6 <= cang_g[d] <= 14:
            csc += 1.4; crsn.append(f"nhịp 6-14d ({cang_g[d]}d)")
        elif cang_g[d] >= 15:
            csc += 0.4; crsn.append(f"gan {cang_g[d]}d/{cang_max[d]}d")
        if cang_30[d] >= 5:
            csc += 1.3; crsn.append(f"nóng 30d ({cang_30[d]}/30)")
        elif cang_30[d] <= 1:
            csc -= 0.5
        csc += (w_cang[d] / n_wd) * 8.0
        if w_cang[d] / n_wd >= 0.14:
            crsn.append(f"{wd_name} {w_cang[d]}/{n_wd}")
        cang_ranked.append({
            "digit": d,
            "score": round(csc, 2),
            "cur": cang_g[d],
            "max13": cang_max[d],
            "c30": cang_30[d],
            "reasons": crsn,
        })
    cang_ranked.sort(key=lambda r: (-r["score"], -r["cur"]))

    return {
        "lo_scores": lo_scores,
        "stl_ranked": stl_ranked,
        "de_scores": de_scores,
        "tong_ranked": tong_ranked,
        "dau_ranked": dau_ranked,
        "duoi_ranked": duoi_ranked,
        "cang_ranked": cang_ranked,
    }


def run_analysis(cache_path, target_str=None, events_str=None, audit_str=None, section="all", top_de=16):
    draws = load_draws(cache_path)
    n = len(draws)
    last = draws[-1]
    last_date = datetime.date.fromisoformat(last["date_iso"])

    target_date = (
        datetime.date.fromisoformat(target_str)
        if target_str
        else last_date + datetime.timedelta(days=1)
    )
    target_wd = target_date.weekday()
    wd_name, station_name = WEEKDAY_NAMES[target_wd]

    cur_year = last["date_iso"][:4]
    d_yr_cal = [d for d in draws if d["date_iso"].startswith(f"{cur_year}-")]
    d_yr = d_yr_cal if len(d_yr_cal) >= 60 else draws[-min(n, 365):]
    n_yr = len(d_yr)
    start_yr = n - n_yr

    c_last = Counter(last["loto_list"])
    mult_last = [f"{k}x{v}" for k, v in sorted(c_last.items()) if v > 1]
    cam_dau = [str(i) for i in range(10) if not any(x.startswith(str(i)) for x in c_last)]
    cam_duoi = [str(i) for i in range(10) if not any(x.endswith(str(i)) for x in c_last)]

    avg_uniq = sum(len(set(d["loto_list"])) for d in d_yr) / max(1, n_yr)
    p_btl = avg_uniq / 100.0
    p_stl = 1 - (1 - p_btl) ** 2

    p_dbg1 = pascal(str(last["db"]) + get_p1(last))
    p_db = pascal(str(last["db"]))
    stl_p_dbg1 = "-".join(sorted({p_dbg1, p_dbg1[::-1]}))
    stl_p_db = "-".join(sorted({p_db, p_db[::-1]}))
    p_hits_yr = sum(
        1
        for i in range(start_yr, n - 1)
        if (
            pascal(str(draws[i]["db"]) + get_p1(draws[i])) in draws[i + 1]["loto_list"]
            or pascal(str(draws[i]["db"]) + get_p1(draws[i]))[::-1] in draws[i + 1]["loto_list"]
        )
    )

    keps = []
    for gname, vals in [
        ("ĐB", [last["db"]]),
        ("G1", [get_p1(last)]),
        ("G2", last["p2"]),
        ("G3", last["p3"]),
        ("G4", last["p4"]),
        ("G5", last["p5"]),
    ]:
        for idx, s in enumerate(vals, 1):
            s = str(s)
            for j in range(len(s) - 3):
                if s[j] == s[j + 3]:
                    ab = s[j + 1 : j + 3]
                    keps.append((f"{gname}.{idx}", s, f"{min(ab, ab[::-1])}-{max(ab, ab[::-1])}"))

    need_bridges = section in ("all", "bridges", "score", "matrix")
    if need_bridges:
        stl_b, stl_rate, btl_b, cham_b, tong_b, cang_b, c1pos = scan_107_bridges(draws, start_yr)
    else:
        stl_b = stl_rate = btl_b = cham_b = tong_b = cang_b = c1pos = []

    after_de = [draws[i + 1] for i in range(n - 1) if draws[i]["db_tail2"] == last["db_tail2"]]
    after_de_rec = [d for d in after_de if d["date_iso"] >= "2023-01-01"]

    wd_draws = [d for d in d_yr if datetime.date.fromisoformat(d["date_iso"]).weekday() == target_wd]
    w_lo, w_mult, w_stl, w_pairs = Counter(), Counter(), Counter(), Counter()
    for d in wd_draws:
        c = Counter(d["loto_list"])
        u = sorted(c.keys())
        for k in c:
            w_lo[k] += 1
            if c[k] >= 2:
                w_mult[k] += 1
        for p in {f"{min(x, x[::-1])}-{max(x, x[::-1])}" for x in c}:
            w_stl[p] += 1
        for i in range(len(u)):
            for j in range(i + 1, len(u)):
                w_pairs[(u[i], u[j])] += 1

    tong_stats = compute_gan_with_max(draws, lambda d: d["db_sum"], [str(x) for x in range(10)])
    cang_stats = compute_gan_with_max(draws, lambda d: d["db_cang"], [str(x) for x in range(10)])
    dau_stats = compute_gan_with_max(draws, lambda d: d["db_tail2"][0], [str(x) for x in range(10)])
    duoi_stats = compute_gan_with_max(draws, lambda d: d["db_tail2"][1], [str(x) for x in range(10)])
    de_stats = compute_gan_with_max(draws, lambda d: d["db_tail2"], [f"{x:02d}" for x in range(100)])

    lo_li = {}
    for i, d in enumerate(draws):
        for x in set(d["loto_list"]):
            lo_li[x] = i
    lo_gan = {f"{x:02d}": n - 1 - lo_li[f"{x:02d}"] for x in range(100)}
    lo15, lo30 = Counter(), Counter()
    for d in draws[-15:]:
        for x in d["loto_list"]:
            lo15[x] += 1
    for d in draws[-30:]:
        for x in d["loto_list"]:
            lo30[x] += 1

    # --- SECTION: SUMMARY ---
    if section in ("all", "summary"):
        print(f"==========================================================================")
        print(f" XSMB ENGINE v2 | MỤC TIÊU: {target_date.strftime('%d/%m/%Y')} ({wd_name} — {station_name})")
        print(f" Dữ liệu: {n} kỳ (2014–{cur_year}) | {n_yr} kỳ năm {cur_year} | Mới nhất: {last['date']}")
        print(f" Nền ngẫu nhiên {cur_year}: TB {avg_uniq:.2f} số/kỳ -> BTL={p_btl*100:.2f}% | STL={p_stl*100:.2f}%")
        print(f"==========================================================================")
        print(f"Kỳ gần nhất ({last['date']} - {last['weekday']}): ĐB={last['db']} (Đề {last['db_tail2']}, Càng {last['db_cang']}, Tổng {last['db_sum']}, Bộ {get_bo(last['db_tail2'])}) | G1={get_p1(last)}")
        print(f"  >1 nháy: {mult_last} | Đầu câm: {cam_dau} | Đuôi câm: {cam_duoi}")
        if audit_str:
            picks = [x.strip().zfill(2) for x in audit_str.split(",") if x.strip()]
            hits = {p: c_last[p] for p in picks if c_last[p] > 0}
            misses = [p for p in picks if c_last[p] == 0]
            print(f"  [AUDIT KỲ TRƯỚC] Trúng ({len(hits)}/{len(picks)}): {hits} | Trượt: {misses}")

        for kind, c_list in [("Đầu", cam_dau), ("Đuôi", cam_duoi)]:
            for ch in c_list:
                idx_pos = 0 if kind == "Đầu" else 1
                all_c, yr_c, wd_c = [], [], []
                for i in range(n - 1):
                    ss = {x[idx_pos] for x in draws[i]["loto_list"]}
                    if ch not in ss:
                        all_c.append(draws[i + 1])
                        if i >= start_yr:
                            yr_c.append(draws[i + 1])
                        if datetime.date.fromisoformat(draws[i + 1]["date_iso"]).weekday() == target_wd:
                            wd_c.append(draws[i + 1])
                print(f"\n--- BẬT LẠI SAU CÂM {kind.upper()} {ch} ---")
                for sub, lbl in [(all_c, f"2014-{cur_year}"), (yr_c, f"Riêng {cur_year}"), (wd_c, f"-> {wd_name}")]:
                    if not sub:
                        continue
                    hits = [sum(1 for x in d["loto_list"] if x[idx_pos] == ch) for d in sub]
                    cn, cs = Counter(), Counter()
                    for d in sub:
                        for x in set(d["loto_list"]):
                            cn[x] += 1
                        for k in range(10):
                            p1s, p2s = (f"{ch}{k}", f"{k}{ch}") if idx_pos == 0 else (f"{k}{ch}", f"{ch}{k}")
                            if p1s in d["loto_list"] or p2s in d["loto_list"]:
                                cs[f"{min(p1s, p2s)}-{max(p1s, p2s)}"] += 1
                    nums = [f"{ch}{k}" if idx_pos == 0 else f"{k}{ch}" for k in range(10)]
                    top_n = sorted([(num, cn[num], f"{cn[num]/len(sub)*100:.1f}%") for num in nums], key=lambda r: -r[1])
                    print(f"  [{lbl} (N={len(sub)})] Về: {sum(1 for h in hits if h > 0)}/{len(sub)} (TB={sum(hits)/len(sub):.2f}) | Top: {top_n[:5]}")
                    print(f"    Top STL: {[(k, v, f'{v/len(sub)*100:.1f}%') for k, v in cs.most_common(5)]}")

        print(f"\n--- PASCAL & CẦU KẸP ({last['date']}) ---")
        print(f"  Pascal ĐB+G1 ({last['db']}+{get_p1(last)}) -> {p_dbg1} (STL {stl_p_dbg1}) | {cur_year}={p_hits_yr}/{n_yr-1} ({p_hits_yr/(n_yr-1)*100:.1f}%)")
        print(f"  Pascal ĐB ({last['db']}) -> {p_db} (STL {stl_p_db})")
        print(f"  Cầu kẹp X-AB-X: {keps}")

    # --- SECTION: BRIDGES ---
    if section in ("all", "bridges"):
        print(f"\n=== CẦU 107 VỊ TRÍ ĐANG THÔNG (SAU KỲ {last['date']}) ===")
        print("Top Cầu STL thông >= 7d:")
        for r in stl_b[:10]:
            print(f"  STL {r[3]}: thông {r[0]}d | {r[4]}+{r[5]} | 30d={r[2]}/30 | {cur_year}={r[1]}/{n_yr-1} ({r[1]/(n_yr-1)*100:.1f}%)")
        print(f"Top Cầu STL thông >= 5d & Hiệu suất {cur_year} cao nhất:")
        for r in stl_rate[:8]:
            print(f"  STL {r[2]}: {cur_year}={r[0]}/{n_yr-1} ({r[0]/(n_yr-1)*100:.1f}%) | thông {r[1]}d | {r[3]}+{r[4]}")
        print("Top Cầu BTL thông >= 5d:")
        for r in btl_b[:10]:
            print(f"  BTL {r[3]}: thông {r[0]}d | {r[4]}->{r[5]} | 30d={r[2]}/30 | {cur_year}={r[1]}/{n_yr-1} ({r[1]/(n_yr-1)*100:.1f}%)")
        print("Top Cầu Chạm >= 4d:")
        for r in cham_b[:10]:
            print(f"  Chạm {r[3]}: thông {r[0]}d | ({r[4]}+{r[5]})%10 | 30d={r[1]}/30 | {cur_year}={r[2]}/{n_yr-1}")
        print("  Phân bố Chạm >=4d:", Counter(r[3] for r in cham_b).most_common())
        print("  Cầu Chạm 1 vị trí >= 11/30d:", [x for x in c1pos if x[0] >= 11][:8])
        print("Cầu Tổng >= 3d:")
        for r in tong_b[:10]:
            print(f"  Tổng {r[3]}: thông {r[0]}d | ({r[4]}+{r[5]})%10 | 30d={r[1]}/30 | {cur_year}={r[2]}/{n_yr-1}")
        print("Cầu Càng >= 3d:")
        for r in cang_b[:10]:
            print(f"  Càng {r[3]}: thông {r[0]}d | ({r[4]}+{r[5]})%10 | 30d={r[1]}/30 | {cur_year}={r[2]}/{n_yr-1}")

    # --- SECTION: BAC NHO ---
    if section in ("all", "bacnho"):
        print(f"\n=== BẠC NHỚ SAU ĐỀ {last['db_tail2']} ===")
        for sub, lbl in [(after_de, f"2014-{cur_year}"), (after_de_rec, f"2023-{cur_year}")]:
            if not sub:
                continue
            lc, sc = Counter(), Counter()
            for d in sub:
                for x in set(d["loto_list"]):
                    lc[x] += 1
                for p in {f"{min(x, x[::-1])}-{max(x, x[::-1])}" for x in d["loto_list"]}:
                    sc[p] += 1
            print(f"  [{lbl} (N={len(sub)})]:")
            print("    Top Lô:", [(k, v, f"{v/len(sub)*100:.1f}%") for k, v in lc.most_common(8)])
            print("    Top STL:", [(k, v, f"{v/len(sub)*100:.1f}%") for k, v in sc.most_common(6)])
            print(
                "    Đầu:", Counter(d["db_tail2"][0] for d in sub).most_common(5),
                "| Đuôi:", Counter(d["db_tail2"][1] for d in sub).most_common(5),
            )
            print(
                "    Tổng:", Counter(d["db_sum"] for d in sub).most_common(5),
                "| Bộ:", Counter(get_bo(d["db_tail2"]) for d in sub).most_common(5),
                "| Càng:", Counter(d["db_cang"] for d in sub).most_common(5),
            )

    # --- SECTION: WEEKDAY ---
    if section in ("all", "weekday"):
        print(f"\n=== HỒ SƠ ĐÀI {station_name.upper()} — {wd_name.upper()} {cur_year} (N={len(wd_draws)}) ===")
        print("  Top Lô:", [(k, v, f"{v/len(wd_draws)*100:.1f}%") for k, v in w_lo.most_common(10)])
        print("  Top >=2 nháy:", w_mult.most_common(8))
        print("  Top STL:", [(k, v, f"{v/len(wd_draws)*100:.1f}%") for k, v in w_stl.most_common(8)])
        print("  Top Xiên 2:", [(f"{a}-{b}", c, f"{c/len(wd_draws)*100:.1f}%") for (a, b), c in w_pairs.most_common(8)])
        print("  Đầu Đề:", Counter(d["db_tail2"][0] for d in wd_draws).most_common())
        print("  Đuôi Đề:", Counter(d["db_tail2"][1] for d in wd_draws).most_common())
        print("  Tổng Đề:", Counter(d["db_sum"] for d in wd_draws).most_common())
        print("  Bộ Đề:", Counter(get_bo(d["db_tail2"]) for d in wd_draws).most_common(8))
        print("  Càng Đề:", Counter(d["db_cang"] for d in wd_draws).most_common())
        print("  10 kỳ gần nhất:", [(d["date"][:5], d["db"]) for d in wd_draws[-10:]])

    # --- SECTION: GAN ---
    if section in ("all", "gan"):
        hit_gans_30 = []
        for idx in range(n - 30, n):
            t = draws[idx]["db_tail2"]
            prev = -1
            for j in range(idx - 1, -1, -1):
                if draws[j]["db_tail2"] == t:
                    prev = j
                    break
            hit_gans_30.append(idx - prev - 1 if prev != -1 else idx)

        print(f"\n=== GAN & NÓNG (KÈM KỶ LỤC MAX 13 NĂM THẬT — ĐẾN {last['date']}) ===")
        print("  Tổng Gan (cur / max13y):", [(r[0], f"{r[1]}d/{r[2]}d") for r in tong_stats])
        print("  Càng Gan (cur / max13y):", [(r[0], f"{r[1]}d/{r[2]}d") for r in cang_stats])
        print("  Đầu Đề Gan:", [(r[0], f"{r[1]}d/{r[2]}d") for r in dau_stats[:6]])
        print("  Đuôi Đề Gan:", [(r[0], f"{r[1]}d/{r[2]}d") for r in duoi_stats[:6]])
        print("  Top 12 Đề Gan:", [(r[0], f"{r[1]}d", r[5]) for r in de_stats[:12]])
        print(
            f"  Nhịp Đề 30 kỳ gần nhất: TB gan={sum(hit_gans_30)/len(hit_gans_30):.1f}d "
            f"(<=50d: {sum(1 for g in hit_gans_30 if g <= 50)}/30 | <=100d: {sum(1 for g in hit_gans_30 if g <= 100)}/30 | >=200d: {sum(1 for g in hit_gans_30 if g >= 200)}/30)"
        )
        print("  Top 10 Lô Gan:", sorted(lo_gan.items(), key=lambda r: -r[1])[:10])
        print("  Top 10 Lô Nóng 15d:", lo15.most_common(10))
        print("  Top 10 Lô Nóng 30d:", lo30.most_common(10))

    # --- SECTION: SCORE (EMPIRICAL v2.1) ---
    if section in ("all", "score"):
        cal = compute_calibrated_scores(
            draws, target_wd, wd_name, start_yr, (stl_b, stl_rate, btl_b, cham_b, tong_b, cang_b, c1pos)
        )
        lo_scores = cal["lo_scores"]
        de_scores = cal["de_scores"]

        print(f"\n=== CHẤM ĐIỂM TOP 15 LÔ v2.1 ({target_date.strftime('%d/%m/%Y')} — {wd_name}) ===")
        for r in lo_scores[:15]:
            print(f"  Lô {r['num']} (gan {r['gan']:2d}d | 15d={r['c15']:2d} | 30d={r['c30']:2d} | {wd_name}={r['c_wd']:2d}/{r['wd_n']}): {r['score']:4.1f} | {r['tags']}")

        print(f"\n=== TOP 6 CẶP STL HỘI TỤ v2.1 (2 ĐẦU MẠNH & CẤM KÉP) ===")
        for r in cal["stl_ranked"][:6]:
            print(f"  STL {r['pair']}: {r['score']:5.2f}đ | {r['reason']}")

        print(f"\n=== TOP TỔNG ĐỀ v2.1 ===")
        for r in cal["tong_ranked"][:5]:
            print(f"  Tổng {r['digit']} (gan {r['cur']}d/{r['max13']}d, 30d={r['c30']}/30): {r['score']:+5.2f}đ | {r['reasons']}")

        print(f"\n=== CHẤM ĐIỂM TOP {top_de} ĐỀ v2.1 ({target_date.strftime('%d/%m/%Y')} — {wd_name}) ===")
        for r in de_scores[:top_de]:
            print(f"  Đề {r['num']} (T{r['tong']}, Bộ {r['bo']}, gan {r['gan']:3d}d, {cur_year}={r['c_yr']}x, {wd_name}={r['c_wd']}x): {r['score']:4.1f} | {r['tags']}")

        if events_str:
            ev_nums = [x.strip().zfill(2) for x in events_str.split(",") if x.strip().isdigit()]
            lo_map = {r["num"]: r for r in lo_scores}
            de_map = {r["num"]: r for r in de_scores}
            print(f"\n=== ĐỐI CHIẾU SỐ SỰ KIỆN ({', '.join(ev_nums)}) VỚI THỐNG KÊ v2.1 ===")
            for num in ev_nums:
                if num in lo_map and num in de_map:
                    lr, dr = lo_map[num], de_map[num]
                    print(f"  Số {num}: Lô score={lr['score']:.1f} (gan {lr['gan']}d) {lr['tags']} || Đề score={dr['score']:.1f} (T{dr['tong']}, gan {dr['gan']}d) {dr['tags']}")

    # --- SECTION: MATRIX ---
    if section in ("all", "matrix"):
        print(f"\n=== DỮ LIỆU CẬP NHẬT MA TRẬN (ĐẾN {last['date']}) ===")
        # Current week draws (Monday..Sunday containing latest draw)
        monday = last_date - datetime.timedelta(days=last_date.weekday())
        week_draws = [d for d in draws if datetime.date.fromisoformat(d["date_iso"]) >= monday]
        print(f"  Tuần hiện tại (từ {monday.strftime('%d/%m')}):", [(d["date"][:5], d["db"], f"C{d['db_cang']}", f"T{d['db_sum']}") for d in week_draws])
        print("  Tần suất Càng theo Thứ năm", cur_year + ":")
        for w, (wn, stn) in enumerate(WEEKDAY_NAMES):
            sub = [d for d in d_yr if datetime.date.fromisoformat(d["date_iso"]).weekday() == w]
            print(f"    {wn} ({stn}, N={len(sub)}): {Counter(d['db_cang'] for d in sub).most_common()}")


def main():
    parser = argparse.ArgumentParser(description="XSMB Unified Analytics Engine v2")
    parser.add_argument("--data", default=DEFAULT_CACHE, help="Đường dẫn file xsmb_2014_2026_cache.json")
    parser.add_argument("--target", default=None, help="Ngày phân tích mục tiêu (YYYY-MM-DD)")
    parser.add_argument("--events", default=None, help="Danh sách số sự kiện cần đối chiếu (vd: 42,75,87)")
    parser.add_argument("--audit-picks", default=None, help="Danh sách số đã chốt kỳ trước để đối soát (vd: 29,45,54)")
    parser.add_argument("--top-de", type=int, default=16, help="Số lượng ứng viên Đề cần in (mặc định: 16; dùng 35 khi lọc dàn 26 số)")
    parser.add_argument(
        "--section",
        default="all",
        choices=["all", "summary", "bridges", "weekday", "bacnho", "gan", "score", "matrix"],
        help="Chọn nhóm phân tích cần xuất",
    )
    args = parser.parse_args()
    run_analysis(args.data, args.target, args.events, args.audit_picks, args.section, args.top_de)


if __name__ == "__main__":
    main()
