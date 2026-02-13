import json
from pathlib import Path
from step_2_1 import OUT_DIR #이전에 작성한 모듈 불러오기
from step_2_2 import get_total_filesize
from step_2_3 import load_dirnames

OUT_2_4 = OUT_DIR / f"{Path(__file__).stem}.json" #출력 파일 경로를 만들고 변수 OUT_2_4에 저장 / .stem : 파일 경로에서 확장자를 제외한 파일명(줄기)만 추출하는 속성

def dump_filesize_from_dirname():
    dirs = load_dirnames() #폴더 목록을 불러와 dirs 변수에 저장
    results = {} #경로와 크기를 각각 키와 값 쌍으로 저장
    for path_str in dirs: #dirs에 있는 폴더에 대해 반복 작업 수행
        path = Path(path_str) #문자열로 저장된 폴더 경로를 Path 객체로 변환
        filesize = get_total_filesize(path, pattern="**/*") #get_total_filesize() 함수를 사용해 폴더의 전체 파일 크기 계산 / 글로브 패턴 "**/*"를 사용해 하위 폴더까지 재귀적으로 검색
        results[path.as_posix()] = filesize #딕셔너리에 폴더의 경로와 크기 저장
    with open(OUT_2_4, "w", encoding="utf-8") as fp:
        json.dump(results, fp, ensure_ascii=False, indent=2)

def load_filesize_per_dir() -> dict[str, int]: #OUT_2_4 파일에서 폴더별 파일 크기 정보를 불러와 딕셔너리로 반환하는 함수 정의
    if OUT_2_4.is_file():
        with open(OUT_2_4, encoding="utf-8") as fp:
            return json.load(fp)
    return {}

if __name__ == "__main__":
    dump_filesize_from_dirname()