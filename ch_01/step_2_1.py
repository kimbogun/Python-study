from pathlib import Path

WORK_DIR = Path(__file__).parent #소스 코드의 절대경로 저장
OUT_DIR = WORK_DIR / "output"

if __name__ == "__main__": #소스 코드를 최초로 실행하는 경우 if문 이하의 코드를 수행
    OUT_DIR.mkdir(exist_ok=True) 
#함수 mkdir()를 사용해 OUT_DIR 경로에 폴더를 생성합니다. 
#OUT_DIR 경로에 동일한 이름의 폴더가 이미 존재하는 경우 오류가 발생하는데, 이 오류를 무시하기 위해 매개변수 exist_ok=True를 전달합니다.

# WORK_DIR = /c:/Users/ADMIN/workspace/ch_01
# OUT_DIR = /c:/Users/ADMIN/workspace/ch_01/output