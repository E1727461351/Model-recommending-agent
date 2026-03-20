#读取xlsx文件数据
import pandas as pd
data=pd.read_excel('./test_input.xlsx')
#查看数据
print(data['standard_input'])
#提取数据
llama3_8=data['llama3:8b']
llama3_70=data['llama3:70b']
deepseek_r1_32b=data['deepseek_r1:32b']
deepseek_r1_70b=data['deepseek_r1:70b']
qwen3_32b=data['qwen3:32b']
gemma3_27b=data['gemma3:27b']
hermes3_70b=data['hermes3:70b']
mistral_7b=data['mistral:7b']
qwq_32b=data['qwq:32b']
phi4_reasoning_14b=data['phi4_reasoning:14b']
#用matplotlib绘图
standard={'llama3_8':0,'llama3_70':0,'deepseek_r1_32b':0,'deepseek_r1_70b':0,
                'qwen3_32b':0,'gemma3_27b':0,'hermes3_70b':0,'mistral_7b':0,
                'qwq_32b':0,'phi4_reasoning_14b':0}
kouyu={'llama3_8':0,'llama3_70':0,'deepseek_r1_32b':0,'deepseek_r1_70b':0,
               'qwen3_32b':0,'gemma3_27b':0,'hermes3_70b':0,'mistral_7b':0,
               'qwq_32b':0,'phi4_reasoning_14b':0}
mohu={'llama3_8':0,'llama3_70':0,'deepseek_r1_32b':0,'deepseek_r1_70b':0,
                'qwen3_32b':0,'gemma3_27b':0,'hermes3_70b':0,'mistral_7b':0,
                'qwq_32b':0,'phi4_reasoning_14b':0}
prompt={'llama3_8':0,'llama3_70':0,'deepseek_r1_32b':0,'deepseek_r1_70b':0,
             'qwen3_32b':0,'gemma3_27b':0,'hermes3_70b':0,'mistral_7b':0,
             'qwq_32b':0,'phi4_reasoning_14b':0}
error={'llama3_8':0,'llama3_70':0,'deepseek_r1_32b':0,'deepseek_r1_70b':0,
             'qwen3_32b':0,'gemma3_27b':0,'hermes3_70b':0,'mistral_7b':0,
             'qwq_32b':0,'phi4_reasoning_14b':0}

for i in range(26):
    if llama3_8[i] == '√':
        standard['llama3_8']+=1
    if llama3_70[i] == '√':
        standard['llama3_70']+=1
    if deepseek_r1_32b[i] == '√':
        standard['deepseek_r1_32b']+=1
    if deepseek_r1_70b[i] == '√':
        standard['deepseek_r1_70b']+=1
    if qwen3_32b[i] == '√':
        standard['qwen3_32b']+=1
    if gemma3_27b[i] == '√':
        standard['gemma3_27b']+=1
    if hermes3_70b[i] == '√':
        standard['hermes3_70b']+=1
    if mistral_7b[i] == '√':
        standard['mistral_7b']+=1
    if qwq_32b[i] == '√':
        standard['qwq_32b']+=1
    if phi4_reasoning_14b[i] == '√':
        standard['phi4_reasoning_14b']+=1

for i in range(26,50):
    if llama3_8[i] == '√':
        kouyu['llama3_8']+=1
    if llama3_70[i] == '√':
        kouyu['llama3_70']+=1
    if deepseek_r1_32b[i] == '√':
        kouyu['deepseek_r1_32b']+=1
    if deepseek_r1_70b[i] == '√':
        kouyu['deepseek_r1_70b']+=1
    if qwen3_32b[i] == '√':
        kouyu['qwen3_32b']+=1
    if gemma3_27b[i] == '√':
        kouyu['gemma3_27b']+=1
    if hermes3_70b[i] == '√':
        kouyu['hermes3_70b']+=1
    if mistral_7b[i] == '√':
        kouyu['mistral_7b']+=1
    if qwq_32b[i] == '√':
        kouyu['qwq_32b']+=1
    if phi4_reasoning_14b[i] == '√':
        kouyu['phi4_reasoning_14b']+=1

for i in range(50,70):
    if llama3_8[i] == '√':
        mohu['llama3_8']+=1
    if llama3_70[i] == '√':
        mohu['llama3_70']+=1
    if deepseek_r1_32b[i] == '√':
        mohu['deepseek_r1_32b']+=1
    if deepseek_r1_70b[i] == '√':
        mohu['deepseek_r1_70b']+=1
    if qwen3_32b[i] == '√':
        mohu['qwen3_32b']+=1
    if gemma3_27b[i] == '√':
        mohu['gemma3_27b']+=1
    if hermes3_70b[i] == '√':
        mohu['hermes3_70b']+=1
    if mistral_7b[i] == '√':
        mohu['mistral_7b']+=1
    if qwq_32b[i] == '√':
        mohu['qwq_32b']+=1
    if phi4_reasoning_14b[i] == '√':
        mohu['phi4_reasoning_14b']+=1
    
for i in range(70,80):
    if llama3_8[i] == '√':
        prompt['llama3_8']+=1
    if llama3_70[i] == '√':
        prompt['llama3_70']+=1
    if deepseek_r1_32b[i] == '√':
        prompt['deepseek_r1_32b']+=1
    if deepseek_r1_70b[i] == '√':
        prompt['deepseek_r1_70b']+=1
    if qwen3_32b[i] == '√':
        prompt['qwen3_32b']+=1
    if gemma3_27b[i] == '√':
        prompt['gemma3_27b']+=1
    if hermes3_70b[i] == '√':
        prompt['hermes3_70b']+=1
    if mistral_7b[i] == '√':
        prompt['mistral_7b']+=1
    if qwq_32b[i] == '√':
        prompt['qwq_32b']+=1
    if phi4_reasoning_14b[i] == '√':
        prompt['phi4_reasoning_14b']+=1
        
for i in range(80,100):
    if llama3_8[i] == '√':
        error['llama3_8']+=1
    if llama3_70[i] == '√':
        error['llama3_70']+=1
    if deepseek_r1_32b[i] == '√':
        error['deepseek_r1_32b']+=1
    if deepseek_r1_70b[i] == '√':
        error['deepseek_r1_70b']+=1
    if qwen3_32b[i] == '√':
        error['qwen3_32b']+=1
    if gemma3_27b[i] == '√':
        error['gemma3_27b']+=1
    if hermes3_70b[i] == '√':
        error['hermes3_70b']+=1
    if mistral_7b[i] == '√':
        error['mistral_7b']+=1
    if qwq_32b[i] == '√':
        error['qwq_32b']+=1
    if phi4_reasoning_14b[i] == '√':
        error['phi4_reasoning_14b']+=1

print(standard)
print(kouyu)
print(mohu)
print(prompt)
print(error)

#绘制柱状图，每个x轴代表一个模型，y轴代表分数，每个模型有五个分数，分别是standard、kouyu、mohu、prompt、error
import matplotlib.pyplot as plt
import numpy as np
x = np.arange(len(standard))  # 模型名称的索引
width = 0.15  # 柱状图的宽度
# 绘制柱状图
fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(x - 2*width, list(standard.values()), width, label='Standard', color='b')
ax.bar(x - width, list(kouyu.values()), width, label='Kouyu', color='g')
ax.bar(x, list(mohu.values()), width, label='Mohu', color='r')
ax.bar(x + width, list(prompt.values()), width, label='Prompt', color='c')
ax.bar(x + 2*width, list(error.values()), width, label='Error', color='m')
ax.set_xlabel('Models')
ax.set_ylabel('Scores')
ax.set_title('Model Performance Comparison')
ax.set_xticks(x)
ax.set_xticklabels(list(standard.keys()), rotation=45)
ax.legend()
plt.tight_layout()
plt.savefig('model_performance_comparison.png')


llama3_8_score = standard['llama3_8'] + kouyu['llama3_8'] + mohu['llama3_8'] + prompt['llama3_8'] + error['llama3_8']
llama3_70_score = standard['llama3_70'] + kouyu['llama3_70'] + mohu['llama3_70'] + prompt['llama3_70'] + error['llama3_70']
deepseek_r1_32b_score = standard['deepseek_r1_32b'] + kouyu['deepseek_r1_32b'] + mohu['deepseek_r1_32b'] + prompt['deepseek_r1_32b'] + error['deepseek_r1_32b']
deepseek_r1_70b_score = standard['deepseek_r1_70b'] + kouyu['deepseek_r1_70b'] + mohu['deepseek_r1_70b'] + prompt['deepseek_r1_70b'] + error['deepseek_r1_70b']
qwen3_32b_score = standard['qwen3_32b'] + kouyu['qwen3_32b'] + mohu['qwen3_32b'] + prompt['qwen3_32b'] + error['qwen3_32b']
gemma3_27b_score = standard['gemma3_27b'] + kouyu['gemma3_27b'] + mohu['gemma3_27b'] + prompt['gemma3_27b'] + error['gemma3_27b']
hermes3_70b_score = standard['hermes3_70b'] + kouyu['hermes3_70b'] + mohu['hermes3_70b'] + prompt['hermes3_70b'] + error['hermes3_70b']
mistral_7b_score = standard['mistral_7b'] + kouyu['mistral_7b'] + mohu['mistral_7b'] + prompt['mistral_7b'] + error['mistral_7b']
qwq_32b_score = standard['qwq_32b'] + kouyu['qwq_32b'] + mohu['qwq_32b'] + prompt['qwq_32b'] + error['qwq_32b']
phi4_reasoning_14b_score = standard['phi4_reasoning_14b'] + kouyu['phi4_reasoning_14b'] + mohu['phi4_reasoning_14b'] + prompt['phi4_reasoning_14b'] + error['phi4_reasoning_14b']



#绘制堆积柱状图
width = 0.5  # 柱状图的宽度
fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(x, list(standard.values()), width, label='Standard', color='b')
ax.bar(x, list(kouyu.values()), width, bottom=list(standard.values()), label='Kouyu', color='g')
ax.bar(x, list(mohu.values()), width, bottom=np.array(list(standard.values())) + np.array(list(kouyu.values())), label='Mohu', color='r')
ax.bar(x, list(prompt.values()), width, bottom=np.array(list(standard.values())) + np.array(list(kouyu.values())) + np.array(list(mohu.values())), label='Prompt', color='c')
ax.bar(x, list(error.values()), width, bottom=np.array(list(standard.values())) + np.array(list(kouyu.values())) + np.array(list(mohu.values())) + np.array(list(prompt.values())), label='Error', color='m')
ax.set_xlabel('Models')
ax.set_ylabel('Scores')
ax.set_title('Model Performance Comparison (Stacked)')
ax.set_xticks(x)
ax.set_xticklabels(list(standard.keys()), rotation=45)
ax.legend()
plt.tight_layout()
plt.savefig('model_performance_comparison_stacked.png')





biaozhun=26
kouyu=24
mohu=20
prompt=10
yichang=20

#绘制任务分布饼图
labels = ['Biaozhun', 'Kouyu', 'Mohu', 'Prompt', 'Yichang']
sizes = [biaozhun, kouyu, mohu, prompt, yichang]
colors = ['gold', 'lightcoral', 'lightskyblue', 'yellowgreen', 'lightpink']
explode = (0.1, 0, 0, 0, 0)
fig1, ax1 = plt.subplots(figsize=(8, 8))
wedges, texts, autotexts = ax1.pie(
    sizes, explode=explode, colors=colors,
    autopct='%1.1f%%', shadow=True, startangle=140
)
ax1.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
# 图例放到右上角，并加大右侧边距防止被截断
ax1.legend(wedges, labels, title="Task Types", loc="lower center", bbox_to_anchor=(0.5, -0.15), ncol=3)
plt.subplots_adjust(bottom=0.25)  # 增加下方边距，防止图例被截断
plt.tight_layout()
plt.savefig('task_distribution_pie_chart.png', bbox_inches='tight')







