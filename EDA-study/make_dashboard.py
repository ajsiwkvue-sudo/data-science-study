from __future__ import annotations

import sys
import re
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter


# =========================
# 설정
# =========================
SOURCE_SHEET_CANDIDATES = ["sheet01", "Sheet01", "Sheet1", "sheet1"]
DASH_SHEET = "대시보드_직원기준"

COL_VISIT = "내원\n접수"            # 응급/입원
COL_ATTEMPT = "동의서\n작성여부"     # Y/N
COL_CONSENT = "혁신\n동의"           # Y/N
COL_STAFF_UNIQUE = "이름_2"          # U열 직원명(동일 '이름' 헤더 2개라서 두 번째가 _2)


def normalize_str(s: pd.Series) -> pd.Series:
    return s.astype(str).str.strip()


def rate(num: int, den: int) -> float:
    return (num / den) if den else 0.0


def guess_month_label_from_filename(path: Path) -> str:
    """
    파일명에서 2025-10-01 같은 패턴이 있으면 10월로 표시.
    없으면 '월별'
    """
    m = re.search(r"20\d{2}-(\d{2})-\d{2}", path.name)
    if m:
        return f"{int(m.group(1))}월"
    return "월별"


def build_dataframe_from_sheet(ws) -> pd.DataFrame:
    """
    시트 1행을 헤더로 읽어서 DataFrame 생성.
    헤더 중복이면 _2, _3 붙여서 유니크화.
    """
    raw_headers = [ws.cell(1, c).value for c in range(1, ws.max_column + 1)]
    unique_cols, seen = [], {}
    for h in raw_headers:
        h = str(h).strip() if h is not None else ""
        if h in seen:
            seen[h] += 1
            unique_cols.append(f"{h}_{seen[h]}")
        else:
            seen[h] = 1
            unique_cols.append(h)

    data = []
    for r in range(2, ws.max_row + 1):
        data.append([ws.cell(r, c).value for c in range(1, ws.max_column + 1)])

    return pd.DataFrame(data, columns=unique_cols)


def make_counts(sub: pd.DataFrame) -> tuple[int, int, int]:
    """
    요구사항 그대로:
    - 환자수 = 필터된 행 개수
    - 시도수 = 동의서 작성여부 == 'Y' count
    - 동의수 = 혁신 동의 == 'Y' count
    """
    patients = len(sub)
    attempts = (normalize_str(sub[COL_ATTEMPT]).str.upper() == "Y").sum()
    consents = (normalize_str(sub[COL_CONSENT]).str.upper() == "Y").sum()
    return int(patients), int(attempts), int(consents)


def write_dashboard_sheet(wb, df: pd.DataFrame, month_label: str) -> None:
    # 직원명 컬럼 정리 + 빈값 제거
    df2 = df.copy()
    df2[COL_STAFF_UNIQUE] = normalize_str(df2[COL_STAFF_UNIQUE])
    df2 = df2[
        (df2[COL_STAFF_UNIQUE].notna())
        & (df2[COL_STAFF_UNIQUE].str.lower() != "nan")
        & (df2[COL_STAFF_UNIQUE] != "")
    ].copy()

    # 상단 요약(응급/입원/총합계)
    summary_rows = []
    for vt in ["응급", "입원"]:
        sub = df2[normalize_str(df2[COL_VISIT]) == vt]
        p, a, c = make_counts(sub)
        summary_rows.append([vt, p, a, c, rate(c, p), rate(c, a), rate(a, p)])

    p, a, c = make_counts(df2)
    summary_rows.append(["총합계", p, a, c, rate(c, p), rate(c, a), rate(a, p)])

    # 하단 직원별
    detail_rows = []
    for staff, sub in df2.groupby(COL_STAFF_UNIQUE, dropna=False):
        staff = str(staff).strip()
        if staff == "" or staff.lower() == "nan":
            continue
        p, a, c = make_counts(sub)
        detail_rows.append([staff, p, a, c, rate(c, p), rate(c, a), rate(a, p)])

    detail_rows.sort(key=lambda x: x[1], reverse=True)
    detail_rows.append(["총합계", summary_rows[-1][1], summary_rows[-1][2], summary_rows[-1][3],
                        summary_rows[-1][4], summary_rows[-1][5], summary_rows[-1][6]])

    # 대시보드 시트 업데이트(있으면 삭제 후 재생성)
    if DASH_SHEET in wb.sheetnames:
        wb.remove(wb[DASH_SHEET])
    ws_out = wb.create_sheet(DASH_SHEET, 1)

    # 스타일
    thin = Side(style="thin")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    header_font = Font(bold=True)
    center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    right_align = Alignment(horizontal="right", vertical="center")
    left_align = Alignment(horizontal="left", vertical="center")

    def style_row(row_idx: int, is_header: bool = False):
        for col in range(1, 8):
            cell = ws_out.cell(row=row_idx, column=col)
            cell.border = border
            cell.alignment = center if is_header else (left_align if col == 1 else right_align)
            if is_header:
                cell.font = header_font

    def set_formats(row_idx: int):
        for col in (2, 3, 4):
            ws_out.cell(row=row_idx, column=col).number_format = "#,##0"
        for col in (5, 6, 7):
            ws_out.cell(row=row_idx, column=col).number_format = "0.0%"

    hdr1 = [
        month_label,
        "환자 수(행수)",
        "시도수(Y)",
        "동의수(Y)",
        "A.전체동의율\n(동의수/환자수)",
        "B.동의수락률\n(동의수/시도수)",
        "C.설명시도율\n(시도수/환자수)",
    ]
    hdr2 = [
        "직원명(U열)",
        "환자 수(행수)",
        "시도수(Y)",
        "동의수(Y)",
        "A.전체동의율\n(동의수/환자수)",
        "B.동의수락률\n(동의수/시도수)",
        "C.설명시도율\n(시도수/환자수)",
    ]

    # 상단 표
    ws_out.append(hdr1)
    style_row(1, is_header=True)
    ws_out.row_dimensions[1].height = 30

    r = 2
    for row in summary_rows:
        ws_out.append(row)
        style_row(r)
        set_formats(r)
        if row[0] == "총합계":
            for c in range(1, 8):
                ws_out.cell(r, c).font = Font(bold=True)
        r += 1

    # 공백
    ws_out.append([""] * 7)
    r += 1

    # 하단 표
    ws_out.append(hdr2)
    style_row(r, is_header=True)
    ws_out.row_dimensions[r].height = 30
    r += 1

    for row in detail_rows:
        ws_out.append(row)
        style_row(r)
        set_formats(r)
        if row[0] == "총합계":
            for c in range(1, 8):
                ws_out.cell(r, c).font = Font(bold=True)
        r += 1

    # 열 너비
    widths = [16, 14, 12, 12, 28, 28, 28]
    for i, w in enumerate(widths, start=1):
        ws_out.column_dimensions[get_column_letter(i)].width = w


def main():
    # 인자가 없으면, 현재 폴더의 xlsx를 자동 탐색(너 폴더에 원본이 이미 있으니까)
    if len(sys.argv) < 2:
        candidates = sorted(Path.cwd().glob("*.xlsx"))
        if not candidates:
            print("❌ 사용법: python make_dashboard.py \"원본.xlsx\"")
            print("현재 폴더에 .xlsx 파일도 없음.")
            return
        in_path = candidates[0]
        print("인자 없음 → 첫 번째 xlsx 자동 선택:", in_path.name)
    else:
        in_path = Path(sys.argv[1]).expanduser()

    if not in_path.exists():
        print("❌ 파일이 없음:", in_path)
        return

    print("입력 파일:", in_path)

    wb = load_workbook(in_path, data_only=True)

    source_sheet = next((s for s in SOURCE_SHEET_CANDIDATES if s in wb.sheetnames), None)
    print("시트 목록:", wb.sheetnames)
    print("원본 시트 선택:", source_sheet)

    if not source_sheet:
        print("❌ 원본 시트를 못 찾음. 위 시트 목록 확인!")
        return

    df = build_dataframe_from_sheet(wb[source_sheet])
    print("원본 row 수:", len(df), "| col 수:", len(df.columns))

    required = [COL_VISIT, COL_ATTEMPT, COL_CONSENT, COL_STAFF_UNIQUE]
    missing = [c for c in required if c not in df.columns]
    if missing:
        print("❌ 필수 컬럼 누락:", missing)
        print("현재 컬럼 일부:", list(df.columns)[:40])
        return

    month_label = guess_month_label_from_filename(in_path)

    write_dashboard_sheet(wb, df, month_label=month_label)

    # ✅ 결과는 ds_study 폴더에 새 파일로 저장
    out_path = Path.cwd() / (in_path.stem + "_대시보드.xlsx")
    wb.save(out_path)

    print("✅ 완료!")
    print("저장 위치:", out_path)
    print("생성 시트:", DASH_SHEET)


if __name__ == "__main__":
    main()
