from pathlib import Path
from step_2_1 import WORK_DIR

def get_total_filesize(base_dir: Path, pattern: str = "*") -> int:
    total_bytes = 0
    for fullpath in base_dir.glob(pattern): #glob()는 입력값으로 전달된 글로브 패턴과 일치하는 파일명을 리스트로 반환
        if fullpath.is_file(): #유효한 파일인지 검사
            total_bytes += fullpath.stat().st_size #byte단위로 파일의 크기 더하기 /stat() = 파일정보 가져오기 / st_size = byte 단위 크기
    return total_bytes

if __name__ == "__main__": #소스코드 최초 실행 시 12~14행 코드 수행
    base_dir = WORK_DIR #base_dir에 현재 작업중인 폴더 경로 저장
    filesize = get_total_filesize(base_dir, pattern="*")
    print(f"{base_dir.as_posix()=}, {filesize=} bytes") #as_posix() = base_dir에 저장된 Path 객체를 문자열로 반환

"""
글로브 패턴(glob pattern)이란 와일드카드(wild card) 문자를 활용한 특정 조건을 만족하는 파일의 집합을 표현한 것 입니다.
가장 흔한 와일드카드 문자는 별표(*)로, 모든 문자를 의미합니다. 예를 들어, "*"는 모든 파일을, "*.py"는 .py로 끝나는 모든 파일을 의미합니다.
위 예제에서는 pattern 매개변수에 "*"를 전달했으므로, 주어진 경로(하위 폴더 제외)에 저장된 모든 파일을 의미합니다.

슬래시(/)를 사용하면 경로를 확장할 수도 있습니다. 글로브 패턴 "**"는 하위 폴더를 재귀적으로 검색할 때 쓰이는데,
"**/*"라고 쓰면 현재 경로와 모든 하위 경로를 의미합니다. 예를 들어, "**/*.txt"는 현재 경로와 하위 경로에서 .txt로 끝나는 모든 파일을 의미합니다.
"""