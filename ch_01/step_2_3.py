import json
from pathlib import Path
from step_2_1 import OUT_DIR

OUT_2_3 = OUT_DIR / f"{Path(__file__).stem}.json" #출력 파일 경로를 만들고 변수 OUT_2_3에 저장 / .stem : 파일 경로에서 확장자를 제외한 파일명(줄기)만 추출하는 속성

def dump_dirnames(base_dir: Path) -> None: #폴더 목록을 저장하는 함수 정의. 매개변수 base_dir는 폴더 경로를 저장
    dirs = [] # 리스트 초기화
    for path in base_dir.iterdir(): #base_dir 경로에 있는 모든 파일을 반복 처리. 함수 iterdir()는 주어진 폴더의 모든 파일과 하위 폴더 목록 반환
        if path.is_dir(): # path 변수에 저장된 경로가 유효하면 코드 11행 실행
            dirs.append(path.as_posix()) # dirs 리스트에 폴더 경로를 추가. 이 코드는 폴더 경로를 텍스트 파일로 저장, 함수 as_posix()를 사용하요 path 객체를 문자열로 반환
        dirs_sorted = sorted(dirs) # dirs 리스트를 오름차순으로 정렬하여 dirs_sorted 변수에 저장
        with open(OUT_2_3, "w", encoding="utf-8") as fp: #OUT_2_3 경로에 파일을 쓰기 모드로 열고, 인코딩은 utf-8로 설정 / 이를 fp 변수에 저장
            json.dump(dirs_sorted, fp, ensure_ascii=False, indent=2) #json패키지의 함수 dump()를 사용하여 이를 dirs_sorted에 저장된 폴더 목록을 JSON 형식의 문자열로 저장

def load_dirnames() -> list[str]:
    if OUT_2_3.is_file():
        with open(OUT_2_3, encoding="utf-8") as fp:
            return json.load(fp) #json패키지의 함수 load()를 사용하여 JSON 형식의 문자열을 다시 파이썬 객체로 변환
        return [] #파일이 없으면 빈 리스트 반환
    
if __name__ == "__main__":
    dump_dirnames(Path.home()) #home()를 사용해 홈 디렉토리의 경로를 입력값으로 전달