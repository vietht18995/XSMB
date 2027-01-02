#!/usr/bin/env python3
"""
XSMB Daily Scheduled Pipeline (4 khung giờ Việt Nam UTC+7 — chạy trên GitHub Actions):
  - 07:00 UTC+7 (00:00 UTC): --step analysisnewxs   (Phân tích thuần thống kê 6 trụ cột v2)
  - 16:00 UTC+7 (09:00 UTC): --step analysisnewevent (Quét RSS thời sự đúng ngày & đối chiếu số)
  - 16:45 UTC+7 (09:45 UTC): --step reportallxs     (Tổng kết bảng chốt cuối cùng 8 hạng mục + 26 số đề)
  - 19:00 UTC+7 (12:00 UTC): --step updatenewxs     (Lấy kết quả mới nhất, đối soát tự động & rebuild web)

100% Python stdlib, không cần API key hay thư viện ngoài.
"""

import argparse
import datetime
import email.utils
import html as html_lib
import json
import os
import re
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.environ.get("XSMB_DATA_DIR") or os.path.join(REPO_ROOT, "data")
CACHE_PATH = os.path.join(DATA_DIR, "xsmb_2014_2026_cache.json")
STATE_PATH = os.path.join(DATA_DIR, "daily_state.json")
DAILY_DOCS_DIR = os.path.join(REPO_ROOT, "docs", "daily")
VN_TZ = datetime.timezone(datetime.timedelta(hours=7))

sys.path.insert(0, SCRIPT_DIR)
import build_dashboard as dash
import xsmb_engine as eng

RSS_FEEDS = [
    ("VnExpress", "https://vnexpress.net/rss/tin-moi-nhat.rss"),
    ("VnExpress Thời sự", "https://vnexpress.net/rss/thoi-su.rss"),
    ("VnExpress Kinh doanh", "https://vnexpress.net/rss/kinh-doanh.rss"),
    ("VnExpress Thể thao", "https://vnexpress.net/rss/the-thao.rss"),
    ("Tuổi Trẻ", "https://tuoitre.vn/rss/tin-moi-nhat.rss"),
    ("VietNamNet", "https://vietnamnet.vn/rss/thoi-su.rss"),
    ("Dân Trí", "https://dantri.com.vn/rss/home.rss"),
]

# Các mốc kỷ niệm cố định quan trọng tại Việt Nam (DD-MM -> (tên sự kiện, năm gốc hoặc None))
VN_MILESTONES = {
    "03-02": ("Ngày thành lập Đảng Cộng sản Việt Nam (03/02/1930)", 1930),
    "30-04": ("Ngày Giải phóng miền Nam, thống nhất đất nước (30/04/1975)", 1975),
    "01-05": ("Ngày Quốc tế Lao động (01/05)", None),
    "07-05": ("Chiến thắng Điện Biên Phủ (07/05/1954)", 1954),
    "19-05": ("Ngày sinh Chủ tịch Hồ Chí Minh (19/05/1890)", 1890),
    "27-07": ("Ngày Thương binh - Liệt sĩ (27/07/1947)", 1947),
    "19-08": ("Cách mạng Tháng Tám thành công (19/08/1945)", 1945),
    "02-09": ("Ngày Quốc khánh nước CHXHCN Việt Nam (02/09/1945)", 1945),
    "10-10": ("Ngày Giải phóng Thủ đô (10/10/1954)", 1954),
    "20-11": ("Ngày Nhà giáo Việt Nam (20/11)", None),
    "19-12": ("Ngày Toàn quốc kháng chiến (19/12/1946)", 1946),
    "22-12": ("Ngày thành lập Quân đội Nhân dân Việt Nam (22/12/1944)", 1944),
    "25-12": ("Lễ Giáng sinh (25/12)", None),
}

SCHEDULE_SLOTS = [
    {"id": "analysisnewxs", "time_vn": "07:00", "skill": "/analysisnewxs", "label": "Phân tích dữ liệu số (6 trụ cột v2)"},
    {"id": "analysisnewevent", "time_vn": "16:00", "skill": "/analysisnewevent", "label": "Tổng hợp sự kiện & đối chiếu số"},
    {"id": "reportallxs", "time_vn": "16:45", "skill": "/reportallxs", "label": "Chốt cuối cùng 8 hạng mục + 26 số đề"},
    {"id": "updatenewxs", "time_vn": "19:00", "skill": "/updatenewxs", "label": "Lấy KQ mới nhất & đối soát tự động"},
]


def now_vn() -> datetime.datetime:
    return datetime.datetime.now(VN_TZ)


def load_state() -> dict:
    if os.path.exists(STATE_PATH):
        try:
            with open(STATE_PATH, "r", encoding="utf-8") as f:
                st = json.load(f)
            if isinstance(st, dict):
                st.setdefault("steps", {})
                st.setdefault("history_reports", {})
                st.setdefault("history_audits", {})
                return st
        except Exception:
            pass
    return {"steps": {}, "history_reports": {}, "history_audits": {}}


def save_state(state: dict):
    os.makedirs(os.path.dirname(STATE_PATH), exist_ok=True)
    # Giữ tối đa 30 ngày lịch sử report/audit để JSON luôn gọn nhẹ
    for key in ("history_reports", "history_audits"):
        hist = state.get(key, {})
        if len(hist) > 30:
            keep = sorted(hist.keys())[-30:]
            state[key] = {k: hist[k] for k in keep}
    state["schedule"] = SCHEDULE_SLOTS
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def write_doc(filename: str, content: str):
    os.makedirs(DAILY_DOCS_DIR, exist_ok=True)
    path = os.path.join(DAILY_DOCS_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[*] Đã ghi báo cáo: {path}")
    return path


def resolve_target_date(payload_default: dict, target_arg: str = None) -> str:
    if target_arg:
        return target_arg
    # Mặc định build_payload đã chọn last_date + 1 (ngày quay kế tiếp)
    return payload_default["meta"]["target_date_iso"]


def parse_rss_datetime(raw: str):
    if not raw:
        return None
    s = raw.strip().replace("\u202f", " ").replace("\xa0", " ")
    # 1. RFC 2822 (VnExpress, VietNamNet, DanTri)
    try:
        dt = email.utils.parsedate_to_datetime(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=VN_TZ)
        return dt.astimezone(VN_TZ)
    except Exception:
        pass
    # 2. MM/DD/YYYY H:MM:SS AM/PM (TuoiTre — giờ Việt Nam)
    for fmt in ("%m/%d/%Y %I:%M:%S %p", "%m/%d/%Y %H:%M:%S", "%d/%m/%Y %H:%M:%S", "%Y-%m-%d %H:%M:%S"):
        try:
            dt = datetime.datetime.strptime(s, fmt)
            return dt.replace(tzinfo=VN_TZ)
        except Exception:
            continue
    return None


def strip_html(text: str) -> str:
    if not text:
        return ""
    text = html_lib.unescape(text)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def extract_numbers_from_text(text: str, today_iso: str) -> list:
    """Trích xuất các con số 2 chữ số có ý nghĩa từ tiêu đề/tóm tắt (bỏ nhiễu chung)."""
    yr = today_iso[:4]
    skip_exact = {yr, "24", "100", "2025", "2026", "2027", "1000"}
    found = []
    # Tìm các số kèm bối cảnh (vd: tuổi, tỷ, triệu, %, km, HCV, vòng, năm 19xx, độ C, 2 chữ số đứng độc lập)
    for m in re.finditer(r"(?<!\d)(\d{1,4})(?!\d)", text):
        raw = m.group(1)
        if raw in skip_exact:
            continue
        # Bỏ các số đi kèm giờ chung như "24h"
        after = text[m.end() : m.end() + 4].lower()
        if raw == "24" and after.startswith("h"):
            continue
        if len(raw) == 4:
            # Năm lịch sử 1900–2024 hoặc mốc lớn -> lấy 2 số cuối nếu là năm lịch sử 19xx
            val = int(raw)
            if 1900 <= val <= 2024:
                num2 = raw[-2:]
            else:
                continue
        elif len(raw) == 3:
            # Các chỉ số như 185 tỷ, 300 tỷ -> lấy 2 số cuối nếu không phải 000
            if raw.endswith("00"):
                continue
            num2 = raw[-2:]
        elif len(raw) == 2:
            num2 = raw
        else:
            # 1 chữ số: chỉ lấy khi kèm đơn vị rõ (độ C, HCV, triệu, tỷ, bàn)
            if any(k in after for k in (" độ", "°", " hcv", " tỷ", " triệu", " bàn", " ca")):
                num2 = raw.zfill(2)
            else:
                continue
        if num2 not in found:
            found.append(num2)
    return found


def fetch_today_events(today_date: datetime.date):
    today_iso = today_date.isoformat()
    dd_mm = today_date.strftime("%d-%m")
    articles = []
    seen_titles = set()
    feed_status = []

    for src_name, url in RSS_FEEDS:
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) XSMB-Analytics/2.0"},
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                raw_xml = resp.read()
            root = ET.fromstring(raw_xml)
            cnt_today = 0
            for item in root.findall(".//item"):
                title = strip_html(item.findtext("title") or "")
                desc = strip_html(item.findtext("description") or "")
                link = (item.findtext("link") or "").strip()
                dt = parse_rss_datetime(item.findtext("pubDate") or "")
                if not title or dt is None:
                    continue
                if dt.date() != today_date:
                    continue
                norm = title.lower()
                if norm in seen_titles:
                    continue
                seen_titles.add(norm)
                nums = extract_numbers_from_text(f"{title} {desc[:180]}", today_iso)
                articles.append(
                    {
                        "source": src_name,
                        "time_vn": dt.strftime("%H:%M"),
                        "date_vn": dt.strftime("%d/%m/%Y"),
                        "title": title,
                        "link": link,
                        "numbers": nums,
                    }
                )
                cnt_today += 1
                if cnt_today >= 12:
                    break
            feed_status.append({"source": src_name, "ok": True, "count": cnt_today})
        except Exception as e:
            feed_status.append({"source": src_name, "ok": False, "error": str(e)[:80]})

    # Sắp xếp mới nhất trước
    articles.sort(key=lambda a: a["time_vn"], reverse=True)

    # Trích xuất bộ số sự kiện có nguồn rõ ràng
    num_sources = {}
    # 1. Ngày hiện tại & mốc kỷ niệm cố định Việt Nam
    d_day = today_date.strftime("%d")
    d_mon = today_date.strftime("%m")
    num_sources.setdefault(d_day, []).append(f"Ngày {today_date.strftime('%d/%m/%Y')}")
    num_sources.setdefault(d_mon, []).append(f"Tháng {d_mon}")
    if dd_mm in VN_MILESTONES:
        m_title, origin_yr = VN_MILESTONES[dd_mm]
        if origin_yr:
            anniv = str(today_date.year - origin_yr).zfill(2)[-2:]
            yr2 = str(origin_yr)[-2:]
            num_sources.setdefault(anniv, []).append(f"Kỷ niệm {today_date.year - origin_yr} năm — {m_title}")
            num_sources.setdefault(yr2, []).append(f"Năm {origin_yr} — {m_title}")
        articles.insert(
            0,
            {
                "source": "Lịch sử Việt Nam",
                "time_vn": "00:00",
                "date_vn": today_date.strftime("%d/%m/%Y"),
                "title": f"{m_title}" + (f" (Kỷ niệm {today_date.year - origin_yr} năm)" if origin_yr else ""),
                "link": "",
                "numbers": [d_day, d_mon]
                + ([str(today_date.year - origin_yr).zfill(2)[-2:], str(origin_yr)[-2:]] if origin_yr else []),
            },
        )

    # 2. Số rút từ các tin RSS đúng ngày hôm nay (ưu tiên tin có số cụ thể trên tiêu đề)
    for art in articles:
        if art["source"] == "Lịch sử Việt Nam":
            continue
        title_nums = extract_numbers_from_text(art["title"], today_iso)
        for num in title_nums[:2]:
            num_sources.setdefault(num, []).append(f"[{art['source']} {art['time_vn']}] {art['title']}")
        if len(num_sources) >= 18:
            break

    return articles[:18], num_sources, feed_status


def compute_final_8_report(payload: dict, event_data: dict = None) -> dict:
    """Tổng hợp chính xác 8 hạng mục theo chuẩn Thực Chứng v2.1 (/reportallxs)."""
    m = payload["meta"]
    wd = payload["weekday"]
    gan = payload["gan"]
    cal = payload["calibrated_v21"]
    lo_all = payload["scores_lo_all"]
    de_all = payload["scores_de_all"]

    lo_map = {r["num"]: r for r in lo_all}
    de_map = {r["num"]: r for r in de_all}

    lo_cut = max(3.5, lo_all[19]["score"]) if len(lo_all) >= 20 else 3.5
    warm_only = [r for r in de_all if r["gan"] < 280]
    de_cut = warm_only[27]["score"] if len(warm_only) >= 28 else 5.0

    # Số sự kiện hợp cầu (CHỈ dùng nếu đúng ngày mục tiêu — cấm tái chế ngày cũ)
    ev_valid = (
        event_data
        if event_data and event_data.get("target_date_iso") == m["target_date_iso"]
        else None
    )
    ev_hop_lo = set()
    ev_hop_de = set()
    if ev_valid:
        for item in ev_valid.get("hop_cau", []):
            if item["lo_score"] >= lo_cut and item["lo_gan"] < 8:
                ev_hop_lo.add(item["num"])
            if item["de_score"] >= de_cut and item["de_gan"] < 280:
                ev_hop_de.add(item["num"])

    # 1. BTL (2 số cao điểm nhất ở nhịp < 8d, tránh vùng trũng gan 8-11d & bẫy gan >=12d)
    prime_lo = [r for r in lo_all if r["gan"] < 8]
    if len(prime_lo) < 2:
        prime_lo = [r for r in lo_all if r["gan"] < 12]
    btl = [r["num"] for r in prime_lo[:2]]

    # 2. STL (3 cặp phân biệt từ tổng lực 2 đầu v2.1 + tối đa 1 cặp lót sự kiện hợp cầu)
    stl_pairs = []
    seen_pairs = set()

    def add_pair(pair_str: str, reason: str, is_event: bool = False):
        a, b = pair_str.split("-")
        if a == b:  # Cấm tuyệt đối xếp kép XX-XX vào STL
            return False
        p = f"{min(a, b)}-{max(a, b)}"
        if p in seen_pairs:
            return False
        if lo_map[a]["gan"] >= 12 or lo_map[b]["gan"] >= 12:
            return False
        seen_pairs.add(p)
        stl_pairs.append({"pair": p, "reason": reason, "is_event": is_event})
        return True

    for item in cal["stl_ranked"]:
        if len(stl_pairs) >= 2 and item.get("score", 0) < 10.8:
            break
        if len(stl_pairs) >= 3:
            break
        add_pair(item["pair"], item["reason"], is_event=False)

    # Tối đa 1 cặp STL lót sự kiện chỉ khi tổng số cặp < 3 và điểm Lô sự kiện thực sự mạnh (>= 5.2đ)
    if len(stl_pairs) < 3:
        for ev_n in sorted(ev_hop_lo, key=lambda x: -lo_map[x]["score"]):
            if lo_map[ev_n]["score"] < 5.2:
                break
            rev = ev_n[::-1]
            if ev_n != rev and lo_map[rev]["gan"] < 12:
                p = f"{min(ev_n, rev)}-{max(ev_n, rev)}"
                if add_pair(p, f"Lót sự kiện hợp cầu ({ev_n}: {lo_map[ev_n]['score']}đ)", is_event=True):
                    break

    # 3, 4 & 8. Đề (loại bẫy đại gan >= 280d; sự kiện chỉ làm tie-breaker +0.25đ theo đúng Quy tắc 3C)
    warm_de = [r for r in de_all if r["gan"] < 280]
    warm_de.sort(
        key=lambda r: (
            -(r["score"] + (0.25 if r["num"] in ev_hop_de else 0.0)),
            abs(r["gan"] - 105),
        )
    )

    dan_26_rows = warm_de[:26]
    dan_26 = [r["num"] for r in dan_26_rows]
    core_10 = dan_26[:10]
    lot_16 = dan_26[10:26]

    btd = dan_26[0]
    btd_rev = btd[::-1]
    if btd_rev != btd and btd_rev in dan_26[:10]:
        std = [btd, btd_rev]
    else:
        std = [btd, dan_26[1]]

    # 5. Tổng đề (Top 4 tổng thực chứng v2.1 — 54.2% walk-forward 120 kỳ)
    top_tong = cal["tong_ranked"][:4]

    # 6. Đầu đít (Top 4 Đầu & Top 4 Đít thực chứng v2.1)
    dau_26 = Counter(x[0] for x in dan_26)
    duoi_26 = Counter(x[1] for x in dan_26)
    dau_wd = {d: c for d, c in wd["dau"]}
    duoi_wd = {d: c for d, c in wd["duoi"]}
    dau_gan = {x["digit"]: x["cur"] for x in gan["dau"]}
    duoi_gan = {x["digit"]: x["cur"] for x in gan["duoi"]}
    prev_de_set = set(payload["latest"]["de"])
    n_wd = max(1, wd["n"])

    top_dau = sorted(
        [str(i) for i in range(10)],
        key=lambda d: -(
            dau_26[d] * 1.1
            + (1.2 if dau_gan[d] >= 15 else 0.0)
            + (0.9 if d in prev_de_set else 0.0)
            + (dau_wd.get(d, 0) / n_wd) * 6.0
        ),
    )[:4]
    top_duoi = sorted(
        [str(i) for i in range(10)],
        key=lambda d: -(
            duoi_26[d] * 1.1
            + (2.0 if duoi_gan[d] >= 15 else 0.0)
            + (0.9 if d in prev_de_set else 0.0)
            + (duoi_wd.get(d, 0) / n_wd) * 6.0
        ),
    )[:4]

    # 7. 3 càng (Top 4 Càng v2.1 + dàn 10 số 3 Càng ghép)
    top_cang = cal["cang_ranked"][:4]

    cang_3_combos = []
    for c in [top_cang[0]["digit"]]:
        for de_n in dan_26[:4]:
            cang_3_combos.append(f"{c}{de_n}")
    for c in [top_cang[1]["digit"]]:
        for de_n in dan_26[:3]:
            cang_3_combos.append(f"{c}{de_n}")
    for c in [top_cang[2]["digit"]]:
        for de_n in std:
            cang_3_combos.append(f"{c}{de_n}")
    cang_3_combos.append(f"{top_cang[3]['digit']}{btd}")
    cang_3_combos = list(dict.fromkeys(cang_3_combos))[:10]

    # Cảnh báo bẫy gan
    lo_traps = [f"{x['num']} ({x['cur']}d)" for x in gan["lo_top12"] if x["cur"] >= 12]
    de_traps = [f"{x['num']} ({x['cur']}d)" for x in gan["de_top15"] if x["cur"] >= 280]

    return {
        "generated_at": now_vn().strftime("%d/%m/%Y %H:%M UTC+7"),
        "target_date": m["target_date"],
        "target_date_iso": m["target_date_iso"],
        "target_weekday": m["target_weekday"],
        "target_station": m["target_station"],
        "baseline_btl": m["baseline_btl"],
        "baseline_stl": m["baseline_stl"],
        "used_events": bool(ev_valid),
        "event_tiebreakers": {"lo": sorted(ev_hop_lo), "de": sorted(ev_hop_de)},
        "btl": [{"num": n, "score": lo_map[n]["score"], "gan": lo_map[n]["gan"], "tags": lo_map[n]["tags"]} for n in btl],
        "stl": stl_pairs,
        "btd": {"num": btd, "score": de_map[btd]["score"], "gan": de_map[btd]["gan"], "tong": de_map[btd]["tong"], "bo": de_map[btd]["bo"], "tags": de_map[btd]["tags"]},
        "std": [{"num": n, "score": de_map[n]["score"], "gan": de_map[n]["gan"], "tong": de_map[n]["tong"], "bo": de_map[n]["bo"]} for n in std],
        "tong_de": top_tong,
        "dau_de": top_dau,
        "duoi_de": top_duoi,
        "cang_top": top_cang,
        "cang_3_combos": cang_3_combos,
        "dan_26_de": dan_26,
        "core_10_de": core_10,
        "lot_16_de": lot_16,
        "dan_26_detail": [
            {"num": r["num"], "score": r["score"], "gan": r["gan"], "tong": r["tong"], "bo": r["bo"], "is_event": r["num"] in ev_hop_de}
            for r in dan_26_rows
        ],
        "lo_traps": lo_traps,
        "de_traps": de_traps,
    }


def step_analysisnewxs(state: dict, target_arg: str = None):
    payload = dash.build_payload(CACHE_PATH, target_arg)
    m = payload["meta"]
    L = payload["latest"]
    wd = payload["weekday"]
    gan = payload["gan"]
    br = payload["bridges"]
    bn = payload["bacnho"]
    bn_all = bn[0] if len(bn) > 0 else {"top_lo": [], "tong": []}
    bn_rec = bn[1] if len(bn) > 1 else {"top_lo": [], "tong": []}

    ts = now_vn().strftime("%d/%m/%Y %H:%M UTC+7")
    safe_lo = [r for r in payload["scores_lo_all"] if r["gan"] < 12][:15]
    warm_de = [r for r in payload["scores_de_all"] if r["gan"] < 280][:26]

    lines = [
        f"# PHÂN TÍCH DỮ LIỆU XSMB THUẦN THỐNG KÊ (`/analysisnewxs` — 07:00 UTC+7)",
        f"- **Thời gian chạy:** `{ts}`",
        f"- **Mục tiêu:** **{m['target_weekday']} {m['target_date']} — Đài {m['target_station']} (`N={wd['n']}`)**",
        f"- **Kỳ gần nhất:** `{L['date']}` (`{L['weekday']}`) — ĐB **`{L['db']}`** (Đề `{L['de']}`, Càng `{L['cang']}`, Tổng `{L['tong']}`, Bộ `{L['bo']}`) | G1 `{L['p1']}`",
        f"- **Nền xác suất thực tế `{m['year']}`:** BTL **`{m['baseline_btl']}%`** | STL **`{m['baseline_stl']}%`** | Đề 1 số `1%` | 3 Càng 1 số `0.1%`",
        "",
        "## 1. Tín Hiệu 6 Trụ Cột Thực Chứng v2",
        f"- **Trụ 1 (Câm Đầu/Đuôi):** Đầu câm: `{', '.join(L['cam_dau']) or 'Không'}` | Đuôi câm: `{', '.join(L['cam_duoi']) or 'Không'}`",
        f"- **Trụ 2 (Pascal & Cầu kẹp):** Pascal `ĐB+G1` -> **`{L['pascal_dbg1']}`** (`STL {L['stl_pascal_dbg1']}`, `{m['year']}`: `{m['pascal_hits']}/{m['pascal_total']} = {m['pascal_pct']}%`) | Cầu kẹp: `{', '.join(k['pair'] for k in L['keps']) or 'Không'}`",
        f"- **Trụ 3 (Cầu 107 vị trí):** Top STL: `{', '.join(b['pair'] + '(' + str(b['streak']) + 'd)' for b in br['stl_streak'][:5])}` | Chạm `>=4d`: `{', '.join(d + '(' + str(c) + ')' for d, c in br['cham_dist'][:5])}` | Tổng `>=3d`: `{', '.join(sorted(set(b['digit'] for b in br['tong'])))}` | Càng `>=3d`: `{', '.join(sorted(set(b['digit'] for b in br['cang'])))}`",
        f"- **Trụ 4 (Bạc nhớ sau Đề `{L['de']}`):** `13y` Top Lô `{', '.join(x['num'] for x in bn_all['top_lo'][:5])}`, Tổng `{', '.join(x[0] for x in bn_all['tong'][:3])}` | `23+` Top Lô `{', '.join(x['num'] for x in bn_rec['top_lo'][:5])}`, Tổng `{', '.join(x[0] for x in bn_rec['tong'][:3])}`",
        f"- **Trụ 5 (Hồ sơ Đài {wd['station']} — {wd['name']}):** Top Lô `{', '.join(x['num'] for x in wd['top_lo'][:5])}` | Top STL `{', '.join(x['pair'] for x in wd['top_stl'][:4])}` | Top Tổng `{', '.join(x[0] for x in wd['tong'][:4])}` | Top Càng `{', '.join(x[0] for x in wd['cang'][:4])}`",
        f"- **Trụ 6 (Gan đỉnh — kèm Max 13 năm):** Tổng Gan: `{', '.join(x['digit'] + '(' + str(x['cur']) + 'd/' + str(x['max13']) + 'd)' for x in gan['tong'][:3])}` | Càng Gan: `{', '.join(x['digit'] + '(' + str(x['cur']) + 'd/' + str(x['max13']) + 'd)' for x in gan['cang'][:3])}`",
        "",
        "## 2. Top 15 Ứng Viên Lô (Lọc Lô Gan `< 12d`)",
        "| # | Số | Điểm | Gan | 15d/30d | Tín hiệu hội tụ |",
        "| :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for idx, r in enumerate(safe_lo, 1):
        lines.append(f"| {idx} | **`{r['num']}`** | `{r['score']}` | `{r['gan']}d` | `{r['c15']}/{r['c30']}` | {', '.join(r['tags'])} |")

    lines += [
        "",
        "## 3. Top 26 Ứng Viên Đề Nhịp Ấm (Loại Đại Gan `>= 280d`)",
        "| # | Đề | Điểm | Tổng / Bộ | Gan Đề | Tín hiệu hội tụ |",
        "| :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for idx, r in enumerate(warm_de, 1):
        lines.append(f"| {idx} | **`{r['num']}`** | `{r['score']}` | `T{r['tong']} / Bộ {r['bo']}` | `{r['gan']}d` | {', '.join(r['tags'])} |")

    write_doc("analysis_xs.md", "\n".join(lines) + "\n")

    state["steps"]["analysisnewxs"] = {
        "last_run": ts,
        "target_date": m["target_date"],
        "target_date_iso": m["target_date_iso"],
        "status": "ok",
    }
    state["analysis_xs"] = {
        "generated_at": ts,
        "target_date": m["target_date"],
        "target_date_iso": m["target_date_iso"],
        "target_weekday": m["target_weekday"],
        "target_station": m["target_station"],
        "top_lo": safe_lo[:10],
        "top_de_warm": warm_de[:16],
        "summary_pillars": {
            "cam_dau": L["cam_dau"],
            "cam_duoi": L["cam_duoi"],
            "pascal_dbg1": L["pascal_dbg1"],
            "stl_pascal": L["stl_pascal_dbg1"],
            "pascal_pct": m["pascal_pct"],
            "keps": [k["pair"] for k in L["keps"]],
            "top_stl_bridges": [f"{b['pair']} ({b['streak']}d)" for b in br["stl_streak"][:5]],
            "top_cham": [f"Chạm {d} ({c} cầu)" for d, c in br["cham_dist"][:5]],
            "top_tong_gan": [f"T{x['digit']} ({x['cur']}d/{x['max13']}d)" for x in gan["tong"][:3]],
            "top_cang_gan": [f"C{x['digit']} ({x['cur']}d/{x['max13']}d)" for x in gan["cang"][:3]],
        },
    }
    return payload


def step_analysisnewevent(state: dict, target_arg: str = None):
    payload = dash.build_payload(CACHE_PATH, target_arg)
    m = payload["meta"]
    ts = now_vn().strftime("%d/%m/%Y %H:%M UTC+7")
    today_date = datetime.date.fromisoformat(m["target_date_iso"])

    articles, num_sources, feed_status = fetch_today_events(today_date)
    lo_all = payload["scores_lo_all"]
    de_all = payload["scores_de_all"]
    lo_map = {r["num"]: r for r in lo_all}
    de_map = {r["num"]: r for r in de_all}
    lo_cut = max(3.5, lo_all[19]["score"]) if len(lo_all) >= 20 else 3.5
    warm_only = [r for r in de_all if r["gan"] < 280]
    de_cut = warm_only[27]["score"] if len(warm_only) >= 28 else 5.0

    hop_cau, tham_khao, bay_gan = [], [], []
    for num, srcs in num_sources.items():
        lr, dr = lo_map[num], de_map[num]
        entry = {
            "num": num,
            "sources": srcs[:2],
            "lo_score": lr["score"],
            "lo_gan": lr["gan"],
            "lo_tags": lr["tags"],
            "de_score": dr["score"],
            "de_gan": dr["gan"],
            "de_tong": dr["tong"],
            "de_tags": dr["tags"],
        }
        is_lo_trap = lr["gan"] >= 12
        is_de_trap = dr["gan"] >= 280
        is_good_lo = (lr["score"] >= lo_cut) and (lr["gan"] < 8)
        is_good_de = (dr["score"] >= de_cut) and not is_de_trap

        if is_good_lo or is_good_de:
            entry["verdict"] = (
                "Hợp cầu cả Lô & Đề"
                if (is_good_lo and is_good_de)
                else ("Hợp cầu Lô" + (" (CẤM Đề đại gan)" if is_de_trap else "") if is_good_lo else "Hợp cầu Đề" + (" (CẤM Lô gan)" if is_lo_trap else ""))
            )
            hop_cau.append(entry)
        elif is_lo_trap or is_de_trap:
            reasons = []
            if is_lo_trap:
                reasons.append(f"Lô gan {lr['gan']}d")
            if is_de_trap:
                reasons.append(f"Đề đại gan {dr['gan']}d")
            entry["verdict"] = "Bẫy Gan: " + ", ".join(reasons)
            bay_gan.append(entry)
        else:
            entry["verdict"] = "Tham khảo phụ (không ép chủ lực)"
            tham_khao.append(entry)

    hop_cau.sort(key=lambda x: -(max(x["lo_score"], x["de_score"] / 1.5)))
    tham_khao.sort(key=lambda x: -(max(x["lo_score"], x["de_score"] / 1.5)))

    lines = [
        f"# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)",
        f"- **Thời gian quét:** `{ts}` | **Ngày mục tiêu:** **{m['target_weekday']} {m['target_date']} (Đài {m['target_station']})**",
        f"- **Nguồn RSS đã quét:** {', '.join(f['source'] + '(' + str(f.get('count', 0)) + ')' for f in feed_status if f['ok'])}",
        "",
        "## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay",
    ]
    for a in articles[:12]:
        nums_txt = f" — Số rút ra: `{', '.join(a['numbers'][:4])}`" if a["numbers"] else ""
        lines.append(f"- **[{a['source']} {a['time_vn']}]** {a['title']}{nums_txt}")

    lines += [
        "",
        "## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`",
        "### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)",
        "| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |",
        "| :---: | :--- | :---: | :---: | :--- |",
    ]
    if hop_cau:
        for r in hop_cau:
            lines.append(f"| **`{r['num']}`** | {r['sources'][0]} | `{r['lo_score']}đ` (`{r['lo_gan']}d`) | `{r['de_score']}đ` (`T{r['de_tong']}, {r['de_gan']}d`) | **{r['verdict']}** |")
    else:
        lines.append("| — | Chưa có số sự kiện nào đạt ngưỡng cầu mạnh hôm nay | — | — | Giữ thuần thống kê |")

    lines += [
        "",
        "### Tầng 2 — Tham Khảo Phụ",
        "| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |",
        "| :---: | :--- | :---: | :---: |",
    ]
    for r in tham_khao[:10]:
        lines.append(f"| `{r['num']}` | {r['sources'][0]} | `{r['lo_score']}đ` (`{r['lo_gan']}d`) | `{r['de_score']}đ` (`{r['de_gan']}d`) |")

    lines += [
        "",
        "### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)",
    ]
    if bay_gan:
        for r in bay_gan:
            lines.append(f"- **`{r['num']}`** ({r['sources'][0]}): **{r['verdict']}**")
    else:
        lines.append("- Không có số sự kiện nào dính bẫy gan nặng hôm nay.")

    write_doc("analysis_event.md", "\n".join(lines) + "\n")

    ev_obj = {
        "generated_at": ts,
        "target_date": m["target_date"],
        "target_date_iso": m["target_date_iso"],
        "target_weekday": m["target_weekday"],
        "target_station": m["target_station"],
        "feed_status": feed_status,
        "articles": articles[:12],
        "hop_cau": hop_cau,
        "tham_khao": tham_khao[:10],
        "bay_gan": bay_gan,
    }
    state["steps"]["analysisnewevent"] = {
        "last_run": ts,
        "target_date": m["target_date"],
        "target_date_iso": m["target_date_iso"],
        "status": "ok",
    }
    state["analysis_event"] = ev_obj
    return payload


def step_reportallxs(state: dict, target_arg: str = None):
    payload = dash.build_payload(CACHE_PATH, target_arg)
    rep = compute_final_8_report(payload, state.get("analysis_event"))
    ts = rep["generated_at"]

    btl_str = ", ".join(f"**`{x['num']}`** (`{x['score']}đ`, gan `{x['gan']}d`)" for x in rep["btl"])
    stl_str = ", ".join(
        f"**`{x['pair']}`**" + (" *(lót sự kiện)*" if x["is_event"] else "") for x in rep["stl"]
    )
    std_str = " - ".join(f"**`{x['num']}`**" for x in rep["std"])
    tong_str = ", ".join(f"**Tổng `{x['digit']}`** (`{x['cur']}d/{x['max13']}d`)" for x in rep["tong_de"])
    dau_str = ", ".join(f"`{d}`" for d in rep["dau_de"])
    duoi_str = ", ".join(f"`{d}`" for d in rep["duoi_de"])
    cang_str = ", ".join(f"**`{x['digit']}`**" for x in rep["cang_top"])
    dan26_plain = ", ".join(rep["dan_26_de"])

    lines = [
        f"# BÁO CÁO TỔNG KẾT LỰA CHỌN CUỐI CÙNG (`/reportallxs` — 16:45 UTC+7)",
        f"- **Thời gian chốt:** `{ts}`",
        f"- **Kỳ quay mục tiêu:** **{rep['target_weekday']} {rep['target_date']} — Đài {rep['target_station']}**",
        f"- **Dữ liệu kết hợp:** Thống kê 6 trụ cột v2" + (" + Lớp lọc sự kiện đúng ngày" if rep["used_events"] else " (thuần thống kê)"),
        "",
        "## Bảng Chốt 8 Hạng Mục Cuối Cùng",
        "| STT | Hạng mục | Lựa chọn chốt cuối cùng |",
        "| :---: | :--- | :--- |",
        f"| 1 | **BTL (Bạch thủ Lô)** | {btl_str} |",
        f"| 2 | **STL (Song thủ Lô)** | {stl_str} |",
        f"| 3 | **BTĐ (Bạch thủ Đề)** | **`{rep['btd']['num']}`** (`{rep['btd']['score']}đ`, Tổng `{rep['btd']['tong']}`, Bộ `{rep['btd']['bo']}`, gan `{rep['btd']['gan']}d`) |",
        f"| 4 | **STĐ (Song thủ Đề)** | {std_str} |",
        f"| 5 | **Tổng đề** | {tong_str} |",
        f"| 6 | **Đầu đít** | **Đầu:** {dau_str} \\| **Đít (Đuôi):** {duoi_str} |",
        f"| 7 | **3 càng** | Trục Càng: {cang_str} \\| Dàn 10 số: **`{', '.join(rep['cang_3_combos'])}`** |",
        f"| 8 | **26 số đề** *(nhịp ấm `<280d`)* | **Cối 10 số:** `{', '.join(rep['core_10_de'])}`<br>**Lót 16 số:** `{', '.join(rep['lot_16_de'])}` |",
        "",
        "### Copy Nhanh Dàn 26 Số Đề",
        "```text",
        dan26_plain,
        "```",
        "",
        "## Cảnh Báo Bẫy Gan & Xác Suất Thực Tế",
        f"- **Lô gan `>=12d` (KHÔNG ép chủ lực):** {', '.join(rep['lo_traps']) or 'Không có'}",
        f"- **Đề đại gan `>=280d` (ĐÃ LOẠI khỏi 26 số đề):** {', '.join(rep['de_traps']) or 'Không có'}",
        f"- **Nền xác suất ngẫu nhiên:** BTL **`{rep['baseline_btl']}%`** | STL **`{rep['baseline_stl']}%`** | Dàn 26 số đề **`26.0%`** | 3 Càng 1 số **`0.1%`**.",
        "- **Tỷ lệ ăn tham chiếu:** Lô `22.5k` ăn `80k` | Đề `1` ăn `84` | 3 Càng `1` ăn `800`.",
    ]

    write_doc("report_all.md", "\n".join(lines) + "\n")

    state["steps"]["reportallxs"] = {
        "last_run": ts,
        "target_date": rep["target_date"],
        "target_date_iso": rep["target_date_iso"],
        "status": "ok",
    }
    state["report_all"] = rep
    state["history_reports"][rep["target_date_iso"]] = rep
    return payload


def audit_draw_against_report(draw: dict, rep: dict) -> dict:
    """Đối soát công khai, thẳng thắn kết quả thực tế với báo cáo 8 hạng mục đã chốt."""
    cnt = Counter(draw["loto_list"])
    de = draw["db_tail2"]
    cang = draw["db_cang"]
    tong = draw["db_sum"]
    cang3 = draw["db"][-3:]

    btl_hits = [f"{x['num']}×{cnt[x['num']]}" for x in rep["btl"] if cnt[x["num"]] > 0]
    btl_miss = [x["num"] for x in rep["btl"] if cnt[x["num"]] == 0]

    stl_hits, stl_miss = [], []
    for item in rep["stl"]:
        a, b = item["pair"].split("-")
        h = []
        if cnt[a] > 0:
            h.append(f"{a}×{cnt[a]}")
        if cnt[b] > 0:
            h.append(f"{b}×{cnt[b]}")
        if h:
            stl_hits.append(f"{item['pair']} ({', '.join(h)})")
        else:
            stl_miss.append(item["pair"])

    return {
        "date": draw["date"],
        "date_iso": draw["date_iso"],
        "db": draw["db"],
        "de": de,
        "cang": cang,
        "tong": tong,
        "btl_hits": btl_hits,
        "btl_miss": btl_miss,
        "stl_hits": stl_hits,
        "stl_miss": stl_miss,
        "hit_btd": de == rep["btd"]["num"],
        "hit_std": de in [x["num"] for x in rep["std"]],
        "hit_tong": tong in [x["digit"] for x in rep["tong_de"]],
        "hit_dau": de[0] in rep["dau_de"],
        "hit_duoi": de[1] in rep["duoi_de"],
        "hit_cang_digit": cang in [x["digit"] for x in rep["cang_top"]],
        "hit_3cang": cang3 in rep["cang_3_combos"],
        "hit_dan_26": de in rep["dan_26_de"],
        "hit_core_10": de in rep["core_10_de"],
    }


def step_updatenewxs(state: dict):
    # Gọi auto_update_xsmb.py --no-excel để đồng bộ dữ liệu mới từ xoso.com.vn
    cmd = [sys.executable, os.path.join(SCRIPT_DIR, "auto_update_xsmb.py"), "--no-excel"]
    res = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True)
    if res.stdout:
        print(res.stdout.strip())
    if res.returncode != 0:
        print(res.stderr, file=sys.stderr)
        raise SystemExit(res.returncode)

    draws = eng.load_draws(CACHE_PATH)
    last = draws[-1]
    ts = now_vn().strftime("%d/%m/%Y %H:%M UTC+7")
    last_wd_idx = datetime.date.fromisoformat(last["date_iso"]).weekday()
    wd_name, st_name = eng.WEEKDAY_NAMES[last_wd_idx]

    c_last = Counter(last["loto_list"])
    mult = [f"{k}×{v}" for k, v in sorted(c_last.items()) if v > 1]
    cam_dau = [str(i) for i in range(10) if not any(x.startswith(str(i)) for x in c_last)]
    cam_duoi = [str(i) for i in range(10) if not any(x.endswith(str(i)) for x in c_last)]

    audit = None
    saved_rep = state.get("history_reports", {}).get(last["date_iso"])
    if saved_rep:
        audit = audit_draw_against_report(last, saved_rep)
        state["history_audits"][last["date_iso"]] = audit

    lines = [
        f"# CẬP NHẬT DỮ LIỆU XSMB MỚI NHẤT (`/updatenewxs` — 19:00 UTC+7)",
        f"- **Thời gian đồng bộ:** `{ts}`",
        f"- **Kỳ quay mới nhất:** **{wd_name} {last['date']} — Đài {st_name}**",
        f"- **Giải ĐB:** **`{last['db']}`** → Đề **`{last['db_tail2']}`** | Càng **`{last['db_cang']}`** | Tổng **`{last['db_sum']}`** | Bộ **`{eng.get_bo(last['db_tail2'])}`**",
        f"- **Giải Nhất:** `{eng.get_p1(last)}`" + (f" | **Ký hiệu:** `{last.get('code')}`" if last.get("code") else ""),
        f"- **Lô `>1` nháy:** `{', '.join(mult) or 'Không'}` | **Đầu câm:** `{', '.join(cam_dau) or 'Không'}` | **Đuôi câm:** `{', '.join(cam_duoi) or 'Không'}`",
        f"- **Tổng kho dữ liệu:** `{len(draws):,}` kỳ (`2014–{last['date_iso'][:4]}`)",
    ]

    if audit:
        lines += [
            "",
            f"## Đối Soát Tự Động Dàn Chốt Ngày {last['date']} (Công Khai Trúng/Trượt)",
            f"- **BTL:** Trúng `{', '.join(audit['btl_hits']) or 'Không'}` | Trượt `{', '.join(audit['btl_miss']) or 'Không'}`",
            f"- **STL:** Trúng `{', '.join(audit['stl_hits']) or 'Không'}` | Trượt `{', '.join(audit['stl_miss']) or 'Không'}`",
            f"- **BTĐ:** {'✅ TRÚNG' if audit['hit_btd'] else '❌ Trượt'} | **STĐ:** {'✅ TRÚNG' if audit['hit_std'] else '❌ Trượt'} | **26 số đề:** {'✅ TRÚNG' if audit['hit_dan_26'] else '❌ Trượt'}",
            f"- **Tổng đề:** {'✅ TRÚNG' if audit['hit_tong'] else '❌ Trượt'} | **Đầu/Đít:** Đầu {'✅' if audit['hit_dau'] else '❌'} · Đít {'✅' if audit['hit_duoi'] else '❌'} | **3 Càng:** Càng {'✅' if audit['hit_cang_digit'] else '❌'} · Số 3C {'✅' if audit['hit_3cang'] else '❌'}",
        ]

    write_doc("latest_update.md", "\n".join(lines) + "\n")

    state["steps"]["updatenewxs"] = {
        "last_run": ts,
        "latest_date": last["date"],
        "latest_date_iso": last["date_iso"],
        "status": "ok",
    }
    state["latest_update"] = {
        "generated_at": ts,
        "date": last["date"],
        "date_iso": last["date_iso"],
        "weekday": wd_name,
        "station": st_name,
        "db": last["db"],
        "de": last["db_tail2"],
        "cang": last["db_cang"],
        "tong": last["db_sum"],
        "bo": eng.get_bo(last["db_tail2"]),
        "p1": eng.get_p1(last),
        "code": last.get("code", ""),
        "multi_hits": mult,
        "cam_dau": cam_dau,
        "cam_duoi": cam_duoi,
        "total_draws": len(draws),
        "audit": audit,
    }
    sync_long_term_matrices(dash.build_payload(CACHE_PATH))


def sync_long_term_matrices(payload: dict):
    """Tự động đồng bộ 2 ma trận dài hạn trong docs/ theo chuẩn GEMINI.md."""
    m = payload["meta"]
    L = payload["latest"]
    wks = payload["weekly_matrix"]
    wd_mx = payload["weekday_matrix"]
    gan_c = payload["gan"]["cang"]
    gan_t = payload["gan"]["tong"]
    cal = payload["calibrated_v21"]
    rec = payload["recent_30"]

    cang_rank_map = {r["digit"]: r for r in cal["cang_ranked"]}
    tong_rank_map = {r["digit"]: r for r in cal["tong_ranked"]}

    # 1. docs/ma_tran_cang_3_lich_su.md
    c_lines = [
        f"# BẢNG MA TRẬN CÀNG 3 ĐẶC BIỆT LỊCH SỬ ({m['year']})",
        f"### *Cơ sở dữ liệu: {m['year_draws']} kỳ khung hoạt động & {m['total_draws']:,} kỳ lịch sử (2014 – {m['year']}) — Cập nhật đến {m['latest_date']}*",
        "",
        "---",
        "",
        f"## 1. MA TRẬN {len(wks)} TUẦN CÀNG 3 ĐẶC BIỆT",
        "",
        "| Tuần | Khoảng thời gian | T2 (HN) | T3 (QN) | T4 (BN) | T5 (HN) | T6 (HP) | T7 (NĐ) | CN (TB) | Ghi chú hình thế Càng |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for w in wks:
        cells = []
        for idx, cell in enumerate(w["days"]):
            if cell:
                cells.append(f"**{cell['cang']}**" if w["is_current"] else cell["cang"])
            elif w["is_current"] and idx == w["target_wd"]:
                cells.append("**[ ? ]**")
            else:
                cells.append("-")
        note = w["note_cang"] or (f"Mục tiêu: {m['target_weekday']} {m['target_date']} ({m['target_station']})" if w["is_current"] else "")
        c_lines.append(f"| **{w.get('label', f'T{w['week']:02d}')}** | {w['range']} | {' | '.join(cells)} | {note} |")

    c_lines += [
        "",
        "---",
        "",
        f"## 2. BẢNG THỐNG KÊ GAN CÀNG ĐỀ & ĐIỂM v2.1 (TÍNH ĐẾN {m['latest_date']})",
        "",
        "| Hạng Gan | Càng | Mức Gan Hiện Tại | Kỷ Lục Max 13 Năm | Lần Về Gần Nhất | Điểm & Tín Hiệu Thực Chứng v2.1 |",
        "| :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for idx, g in enumerate(gan_c, 1):
        cr = cang_rank_map[g["digit"]]
        rsn = ", ".join(cr["reasons"]) or "Nhịp trung tính"
        c_lines.append(
            f"| {idx} | **Càng `{g['digit']}`** | **`{g['cur']}` ngày** | `{g['max13']}` ngày | {g['last_date']} (ĐB `{g['last_db']}`) | `{cr['score']:+.2f}đ` — {rsn} |"
        )

    c_lines += [
        "",
        "---",
        "",
        f"## 3. TẦN SUẤT CÀNG THEO THỨ TRONG TUẦN ({m['year_draws']} KỲ GẦN NHẤT)",
        "",
        "| Thứ trong tuần | Nhà đài | Top 1 Càng | Top 2 Càng | Top 3 Càng |",
        "| :--- | :--- | :---: | :---: | :---: |",
    ]
    for wm in wd_mx:
        tc = wm["top_cang"]
        t1 = f"**Càng {tc[0][0]}** ({tc[0][1]}x)" if len(tc) > 0 else "-"
        t2 = f"Càng {tc[1][0]} ({tc[1][1]}x)" if len(tc) > 1 else "-"
        t3 = f"Càng {tc[2][0]} ({tc[2][1]}x)" if len(tc) > 2 else "-"
        c_lines.append(f"| **{wm['weekday']}** (`N={wm['n']}`) | **{wm['station']}** | {t1} | {t2} | {t3} |")

    top4_c = ", ".join(f"Càng {r['digit']} ({r['score']:+.2f}đ, gan {r['cur']}d/{r['max13']}d)" for r in cal["cang_ranked"][:4])
    c_lines += [
        "",
        "---",
        "",
        f"## 4. TRỤC CÀNG ƯU TIÊN KỲ {m['target_date']} ({m['target_weekday'].upper()} — ĐÀI {m['target_station'].upper()})",
        f"- **Kỳ gần nhất ({L['date']}):** ĐB `{L['db']}` → Càng `{L['cang']}`, Đề `{L['de']}`, Tổng `{L['tong']}`.",
        f"- **Top 4 Càng Thực Chứng v2.1:** **{top4_c}**.",
        "",
    ]
    cang_doc_path = os.path.join(REPO_ROOT, "docs", "ma_tran_cang_3_lich_su.md")
    with open(cang_doc_path, "w", encoding="utf-8") as f:
        f.write("\n".join(c_lines))

    # 2. docs/so_do_tong_the_su_kien_trung_hop.md
    t_lines = [
        "# BẢN ĐỒ MA TRẬN TỔNG ĐẶC BIỆT & SƠ ĐỒ DÒNG CHẢY THỰC CHỨNG v2.1",
        f"### *Cơ sở dữ liệu: {len(wks)} tuần ({m['year_draws']} kỳ hoạt động) & {m['total_draws']:,} kỳ lịch sử (2014 – {m['year']}) — Cập nhật đến {m['latest_date']}*",
        "",
        "---",
        "",
        f"## 1. MA TRẬN {len(wks)} TUẦN TỔNG ĐẶC BIỆT",
        "",
        "| Tuần | Khoảng thời gian | T2 | T3 | T4 | T5 | T6 | T7 | CN | Ghi chú hình thế Tổng |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for w in wks:
        cells = []
        for idx, cell in enumerate(w["days"]):
            if cell:
                cells.append(f"**{cell['tong']}**" if w["is_current"] else cell["tong"])
            elif w["is_current"] and idx == w["target_wd"]:
                cells.append("**[ ? ]**")
            else:
                cells.append("-")
        note = w["note_tong"] or (f"Mục tiêu: {m['target_weekday']} {m['target_date']} ({m['target_station']})" if w["is_current"] else "")
        t_lines.append(f"| **{w.get('label', f'T{w['week']:02d}')}** | {w['range']} | {' | '.join(cells)} | {note} |")

    r2, r1, r0 = rec[2], rec[1], rec[0]
    t4 = cal["tong_ranked"][:4]
    c4 = cal["cang_ranked"][:4]
    t4_lbl = " - ".join(x["digit"] for x in t4)
    c4_lbl = " - ".join(x["digit"] for x in c4)

    t_lines += [
        "",
        "---",
        "",
        "## 2. SƠ ĐỒ DÒNG CHẢY KỲ GẦN NHẤT & HỘI TỤ THỰC CHỨNG v2.1",
        "",
        "```mermaid",
        "flowchart TD",
        f'    A["{r2["date"]}: ĐB {r2["db"]} (Đề {r2["de"]}, Tổng {r2["tong"]}, Càng {r2["cang"]})"] --> B["{r1["date"]}: ĐB {r1["db"]} (Đề {r1["de"]}, Tổng {r1["tong"]}, Càng {r1["cang"]})"]',
        f'    B --> C["{r0["date"]}: ĐB {r0["db"]} (Đề {r0["de"]}, Tổng {r0["tong"]}, Càng {r0["cang"]})"]',
        f'    C --> D1["Top 1 Tổng {t4[0]["digit"]} ({t4[0]["score"]:+.2f}đ, gan {t4[0]["cur"]}d/{t4[0]["max13"]}d)"]',
        f'    C --> D2["Top 2 Tổng {t4[1]["digit"]} ({t4[1]["score"]:+.2f}đ, gan {t4[1]["cur"]}d/{t4[1]["max13"]}d)"]',
        f'    C --> D3["Top 3-4 Tổng {t4[2]["digit"]}, {t4[3]["digit"]}"]',
        f'    D1 --> E["Hội tụ {m["target_date"]} ({m["target_weekday"]} - {m["target_station"]}): Tổng {t4_lbl} | Càng {c4_lbl}"]',
        "    D2 --> E",
        "    D3 --> E",
        "```",
        "",
        "---",
        "",
        f"## 3. BẢNG THỐNG KÊ GAN TỔNG ĐỀ & ĐIỂM v2.1 (TÍNH ĐẾN {m['latest_date']})",
        "",
        "| Hạng Gan | Tổng Đề | Mức Gan Hiện Tại | Kỷ Lục Max 13 Năm | Lần Về Gần Nhất | Điểm & Tín Hiệu Thực Chứng v2.1 |",
        "| :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for idx, g in enumerate(gan_t, 1):
        tr = tong_rank_map[g["digit"]]
        rsn = ", ".join(tr["reasons"]) or "Nhịp trung tính"
        t_lines.append(
            f"| {idx} | **Tổng `{g['digit']}`** | **`{g['cur']}` ngày** | `{g['max13']}` ngày | {g['last_date']} (ĐB `{g['last_db']}`) | `{tr['score']:+.2f}đ` — {rsn} |"
        )
    t_lines.append("")
    tong_doc_path = os.path.join(REPO_ROOT, "docs", "so_do_tong_the_su_kien_trung_hop.md")
    with open(tong_doc_path, "w", encoding="utf-8") as f:
        f.write("\n".join(t_lines))


def resolve_target_date_iso(target_arg: str = None) -> str:
    if target_arg:
        return datetime.date.fromisoformat(target_arg).isoformat()
    draws = eng.load_draws(CACHE_PATH)
    last_date = datetime.date.fromisoformat(draws[-1]["date_iso"])
    return (last_date + datetime.timedelta(days=1)).isoformat()


def should_skip_scheduled_step(step: str, state: dict, target_arg: str = None) -> str:
    """Trả về lý do bỏ qua nếu cron GitHub chạy trễ/chạy trùng; ngược lại trả về chuỗi rỗng."""
    now = now_vn()
    today_iso = now.date().isoformat()

    if step == "updatenewxs":
        draws = eng.load_draws(CACHE_PATH)
        if draws and draws[-1]["date_iso"] >= today_iso:
            return f"Kỳ {today_iso} đã được đồng bộ trước đó — bỏ qua /updatenewxs trùng từ schedule."
        return ""

    if step in ("analysisnewxs", "analysisnewevent", "reportallxs"):
        target_iso = resolve_target_date_iso(target_arg)
        prev = state.get("steps", {}).get(step, {})
        if prev.get("target_date_iso") == target_iso and prev.get("status") == "ok":
            return f"Bước /{step} đã chạy xong cho kỳ {target_iso} ({prev.get('last_run', '')}) — bỏ qua chạy trùng từ schedule."

        if step in ("analysisnewevent", "reportallxs"):
            past_draw = (today_iso > target_iso) or (
                today_iso == target_iso and (now.hour, now.minute) >= (18, 15)
            )
            if past_draw:
                return (
                    f"Đã qua 18:15 giờ quay kỳ {target_iso} (hiện tại {now.strftime('%d/%m/%Y %H:%M UTC+7')}) "
                    f"— bỏ qua /{step} chạy trễ từ schedule để không ghi đè chốt sau giờ quay."
                )
    return ""


def main():
    parser = argparse.ArgumentParser(description="Chạy quy trình XSMB tự động theo 4 khung giờ (UTC+7)")
    parser.add_argument(
        "--step",
        required=True,
        choices=["updatenewxs", "analysisnewxs", "analysisnewevent", "reportallxs", "all"],
        help="Chọn bước cần chạy theo lịch",
    )
    parser.add_argument("--target", default=None, help="Ngày mục tiêu (YYYY-MM-DD), mặc định tự xác định")
    parser.add_argument("--no-dashboard", action="store_true", help="Không dựng lại index.html")
    parser.add_argument(
        "--from-schedule",
        action="store_true",
        help="Bật lớp chống ghi đè / chống chạy trùng khi được gọi từ GitHub Actions schedule",
    )
    args = parser.parse_args()

    state = load_state()

    if args.from_schedule and args.step != "all":
        skip_reason = should_skip_scheduled_step(args.step, state, args.target)
        if skip_reason:
            print(f"[SKIP] {skip_reason}")
            return

    if args.step == "updatenewxs":
        step_updatenewxs(state)
    elif args.step == "analysisnewxs":
        step_analysisnewxs(state, args.target)
    elif args.step == "analysisnewevent":
        step_analysisnewevent(state, args.target)
    elif args.step == "reportallxs":
        target_iso = resolve_target_date_iso(args.target)
        if state.get("analysis_event", {}).get("target_date_iso") != target_iso:
            print(f"[*] Chưa có dữ liệu sự kiện kỳ {target_iso} — tự động chạy bù /analysisnewevent trước khi chốt...")
            step_analysisnewevent(state, args.target)
        step_reportallxs(state, args.target)
    elif args.step == "all":
        step_updatenewxs(state)
        step_analysisnewxs(state, args.target)
        step_analysisnewevent(state, args.target)
        step_reportallxs(state, args.target)

    save_state(state)

    if not args.no_dashboard:
        dash.generate_dashboard(CACHE_PATH, dash.DEFAULT_OUT, args.target)


if __name__ == "__main__":
    main()
