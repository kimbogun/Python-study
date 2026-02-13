from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from step_2_1 import OUT_DIR #이전에 작성한 모듈 불러오기
from step_3_1 import load_plot_data

plot_data = load_plot_data() 
log_size = np.log(plot_data["size"]) #로그로 변환하고, 변수에 저장. 특정 데이터 크기가 지나치게 큰 경우 로그를 적용해 단위를 조정하면 이해하기 쉽게 시각화 가능

fig, ax = plt.subplots(figsize=(16, 9), dpi = 100) #dpi: 그래프 해상도 설정
ax.barh(plot_data["stem"], log_size)
ax.grid(True, axis="x") #차트에 그리드 출력. 이때 axis 매개변수의 값으로 'both', 'x', 'y' 등을 전달하여 출력할 그리드의 형태를 설정할 수 있다
ax.tick_params(labelbottom=False, length=0, labelsize=20) #축 눈금 설정. labelbottom: x축 눈금 레이블 표시 여부, length: 눈금 길이, labelsize: 눈금 레이블 글자 크기
fig.set_layout_engine("tight") #차트의 여백 조정. tight: 차트 요소들이 겹치지 않도록 여백을 최소화
fig.savefig(OUT_DIR / f"{Path(__file__).stem}.png") 