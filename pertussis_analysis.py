
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import glob
import os
import re

# 한글 그래프 설정 (Windows와 GitHub Actions Linux 환경 모두 대응)
installed_fonts = {font.name for font in fm.fontManager.ttflist}
if "Malgun Gothic" in installed_fonts:
    plt.rcParams["font.family"] = "Malgun Gothic"
elif "Noto Sans CJK KR" in installed_fonts:
    plt.rcParams["font.family"] = "Noto Sans CJK KR"
else:
    plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

# 폴더 설정
data_files = glob.glob("data/*.csv") + glob.glob("data/*.CSV")
os.makedirs("charts", exist_ok=True)

if not data_files:
    raise FileNotFoundError("data 폴더에 CSV 파일이 없습니다.")

# CSV 불러오기
file_path = data_files[0]

try:
    df = pd.read_csv(file_path, encoding="utf-8-sig")
except UnicodeDecodeError:
    df = pd.read_csv(file_path, encoding="cp949")

# 연도 추출
def extract_year(value):
    match = re.search(r"(19|20)\d{2}", str(value))
    return int(match.group()) if match else None

# 월 추출
def extract_month(value):
    text = str(value)
    date = pd.to_datetime(text, errors="coerce")

    if pd.notna(date) and re.match(r"^\d{4}[-/.]", text):
        return date.month

    match = re.search(r"(\d{1,2})\s*월?", text)
    if match:
        month = int(match.group(1))
        return month if 1 <= month <= 12 else None

    return None

df["연도"] = df["신고연도"].apply(extract_year)
df["월"] = df["신고월"].apply(extract_month)

# 건수 숫자 변환
df["건수"] = pd.to_numeric(
    df["건수(건)"], errors="coerce"
)

df = df.dropna(subset=["연도", "월", "건수"])
df["연도"] = df["연도"].astype(int)
df["월"] = df["월"].astype(int)

# 1. 연도별 환자 수
year_data = df.groupby("연도")["건수"].sum()

plt.figure(figsize=(12, 6))
year_data.plot(kind="bar")
plt.title("연도별 백일해 환자 수")
plt.xlabel("신고 연도")
plt.ylabel("환자 수")
plt.tight_layout()
plt.savefig("charts/yearly_cases.png")
plt.close()

# 2. 연령별 환자 수
age_data = df.groupby("연령(1세 단위)")["건수"].sum()
# 연령을 문자열 순서가 아닌 실제 숫자 순서로 정렬
def age_sort_key(value):
    match = re.search(r"\d+", str(value))
    # 숫자가 없는 연령 항목은 맨 뒤로 보냅니다.
    return int(match.group()) if match else 9999

age_order = sorted(age_data.index, key=age_sort_key)
age_data = age_data.reindex(age_order)

plt.figure(figsize=(12, 6))
age_data.plot(kind="bar")
plt.title("연령별 백일해 환자 수")
plt.xlabel("연령")
plt.ylabel("환자 수")
plt.tight_layout()
plt.savefig("charts/age_cases.png")
plt.close()

# 3. 월별 환자 수
month_data = df.groupby("월")["건수"].sum().reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 6))
month_data.plot(kind="bar")
plt.title("월별 백일해 환자 수")
plt.xlabel("신고 월")
plt.ylabel("환자 수")
plt.tight_layout()
plt.savefig("charts/monthly_cases.png")
plt.close()

# 4. 연도별 월별 발생 추이
trend_data = df.groupby(["연도", "월"])["건수"].sum().unstack(fill_value=0)

plt.figure(figsize=(14, 7))
for year in trend_data.index:
    plt.plot(
        trend_data.columns,
        trend_data.loc[year],
        marker="o",
        label=str(year)
    )

plt.title("연도별 월별 백일해 발생 추이")
plt.xlabel("월")
plt.ylabel("환자 수")
plt.xticks(range(1, 13))
plt.legend(title="연도", bbox_to_anchor=(1.02, 1))
plt.tight_layout()
plt.savefig("charts/yearly_monthly_trend.png")
plt.close()

print("백일해 데이터 분석 완료!")
print("생성된 그래프:")
print("- charts/yearly_cases.png")
print("- charts/age_cases.png")
print("- charts/monthly_cases.png")
print("- charts/yearly_monthly_trend.png")

