# 국내 백일해 발생 현황 및 연령별 감염 추이 분석

## 프로젝트 소개
질병관리청(KDCA)의 백일해 연령별·월별 신고현황 자료를 활용해 국내 백일해 신고 추이를 탐색하고 시각화하는 공공보건 데이터 분석 프로젝트입니다.

## 대시보드
GitHub Pages로 배포되는 대시보드에서 연도별·월별·연령대별 신고 건수를 확인할 수 있습니다.

- 대시보드: https://hsc-class02.github.io/khy_korea-pertussis-trends/
- 저장소: https://github.com/HSC-Class02/khy_korea-pertussis-trends

## 데이터 출처 및 범위
- 제공 기관: 질병관리청(KDCA)
- 자료명: 질병관리청_백일해 (의사)환자 연령별 월별 신고현황
- 원자료 파일: `data/질병관리청_백일해 (의사)환자 연령별 월별 신고현황_20260622.CSV`
- 현재 저장된 데이터의 신고연도 범위: 2001~2026년
- 분석 항목: 신고연도, 신고월, 연령(1세 단위), 건수
- 공식 확인처: [질병관리청 감염병포털](https://dportal.kdca.go.kr/pot/index.do), [공공데이터포털](https://www.data.go.kr/)

## 주요 분석
1. 연도별 백일해 신고 건수
2. 월별 신고 분포
3. 5세 단위 연령대별 신고 건수
4. 연령별 신고 건수 상위 10개 연령

## 자동화
GitHub Actions가 저장소 변경 또는 수동 실행 시 Python 분석 스크립트를 실행하고 그래프를 생성합니다. 이후 저장소 파일을 GitHub Pages에 배포해 대시보드에 반영합니다.

## 데이터 해석 시 유의사항
- 본 프로젝트는 원자료의 신고 건수를 집계한 학습용 분석이며, 개인별 감염 위험도나 실제 유병률을 의미하지 않습니다.
- 2026년 자료는 수집 시점에 따라 연중 일부 기간만 포함될 수 있으므로 이전 연도와 직접 비교할 때 주의해야 합니다.
- 원자료의 신고월은 날짜 형태로 저장된 값에서 월 숫자를 추출해 분석합니다.
- 제공된 데이터에는 성별 항목이 없으므로 성별 분석은 수행하지 않습니다.

## 기술
- Python, pandas, matplotlib
- HTML, CSS, JavaScript, Chart.js
- GitHub Actions, GitHub Pages

## 폴더 구조
```
.
├── .github/workflows/analysis.yml
├── charts/
├── data/
├── index.html
├── pertussis_analysis.py
└── README.md
```
