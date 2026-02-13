from pathlib import Path
import matplotlib.pyplot as plt
from step_2_1 import OUT_DIR #이전에 작성한 모듈 불러오기
from step_3_1 import load_plot_data

plot_data = load_plot_data() #전처리된 데이터 불러오기
fig, ax = plt.subplots() #plt.subplots() 함수를 사용해 그래프 그리기 위한 Figure와 Axes 객체 생성하고 각각 변수를 fig와 ax에 저장
ax.barh(plot_data["stem"], plot_data["size"]) #함수 barh()를 호출하여 바 차트를 그립니다. x축은 plot_data 딕셔너리의 "size" 키에 해당하는 값, y축은 "stem" 키에 해당하는 값으로 설정
fig.savefig(OUT_DIR / f"{Path(__file__).stem}.png")

#Figure: 그래프 전체를 나타내는 객체(차트의 배경) / Axes: 실제 그래프가 그려지는 영역을 나타내는 객체(제목, 축 제목, 테두리 등 세부 설정 처리)
