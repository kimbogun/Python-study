import json
from pathlib import Path
from step_2_1 import OUT_DIR #이전에 작성한 모듈 불러오기
from step_2_4 import load_filesize_per_dir

OUT_3_1 = OUT_DIR / f"{Path(__file__).stem}.json" #출력 파일 경로를 만들고 변수 OUT_3_1에 저장 / .stem : 파일 경로에서 확장자를 제외한 파일명(줄기)만 추출하는 속성

def dump_plot_data(): #데이터를 전처리 하는 함수 정의 / 데이터 전처리 : 데이터 분석과 시각화를 위해 수집한 원본 데이터를 원하는 형태로 가공하는 작업
    size_per_path = load_filesize_per_dir()
    size_per_stem = {Path(path).stem: size for path,  #딕셔너리에 키로 지정된 경로를 폴더 이름으로 변경하고, 변수 size_per_stem에 저장
                     size in size_per_path.items()    #이때, 파일 크기가 0보다 큰 데이터만 추출
                     if size > 0}
    plot_data = dict(
        stem = list(size_per_stem.keys()),   #두 개의 키 stem과 size를 가지는 딕셔너리 생성
        size = list(size_per_stem.values()),
    )
    with open(OUT_3_1, "w", encoding="utf-8") as fp:
        json.dump(plot_data, fp, ensure_ascii=False, indent=2)

def load_plot_data() -> dict:
    if OUT_3_1.is_file():
        with open(OUT_3_1, encoding="utf-8") as fp:
            return json.load(fp)
    return {}

if __name__ == "__main__":
    dump_plot_data()