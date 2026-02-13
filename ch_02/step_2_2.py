from pathlib import Path
import pandas as pd
from step_1 import IN_DIR, OUT_DIR

OUT_2_2 = OUT_DIR / f"{Path(__file__).stem}.xlsx"

result = [] #result에 데이터프레임을 저장하기위해 빈 리스트 생성
for xlsx_path in Path(IN_DIR).glob("2024년*월.xlsx"): #IN_DIR에서 2024년으로 시작하고 월로 끝나는 모든 엑셀파일을 불러옴
    df_raw = pd.read_excel(xlsx_path, sheet_name="Sheet1", usecols="B:E", skiprows=2) 
    result.append(df_raw)
result #변수 result를 대화형 창에서 실행해 저장된 값 화면에 출력

df_concat = pd.concat(result) #함수 concact를 사용해 result 리스트에 저장된 3개의 데이터프레임들을 하나로 합침
#df_concat.to_excel(OUT_DIR / f"{Path(__file__).stem}.xlsx", index=False) #to_excel함수를 사용해 합쳐진 데이터프레임을 step_2_2.xlsx파일로 OUT_DIR에 저장
df_concat.to_excel(OUT_2_2, index=False)