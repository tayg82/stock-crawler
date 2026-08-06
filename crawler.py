Python
import os
import pandas as pd
import FinanceDataReader as fdr
from datetime import datetime, timedelta

def main():
    ticker = '005930'  # 삼성전자 종목코드 (필요시 변경 가능)
    data_dir = 'data'
    file_path = os.path.join(data_dir, f'{ticker}_daily.csv')
    
    # data 폴더가 없으면 생성
    os.makedirs(data_dir, exist_ok=True)
    
    today = datetime.now().strftime('%Y-%m-%d')
    
    # 파일이 이미 존재하는 경우: 기존 데이터에 최신 날짜만 추가
    if os.path.exists(file_path):
        print(f"기존 파일({file_path})을 읽어와 업데이트합니다.")
        df_existing = pd.read_csv(file_path, index_col=0, parse_dates=True)
        
        # 최근 7일간의 데이터를 가져와 갱신/누락 처리
        start_date = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
        df_new = fdr.DataReader(ticker, start_date, today)
        
        # 기존 데이터와 새 데이터 병합 후 중복 제거 및 정렬
        df_combined = pd.concat([df_existing, df_new])
        df_combined = df_combined[~df_combined.index.duplicated(keep='last')].sort_index()
        df_combined.to_csv(file_path)
        print(f"업데이트 완료: 총 {len(df_combined)}개 행 저장됨.")
        
    # 파일이 없는 경우: 2023년부터 현재까지 전체 데이터를 수집
    else:
        print("기존 파일이 없어 전체 데이터를 수집합니다.")
        start_date = '2023-01-01'
        df = fdr.DataReader(ticker, start_date, today)
        df.to_csv(file_path)
        print(f"신규 수집 완료: 총 {len(df)}개 행 저장됨.")

if __name__ == '__main__':
    main()
