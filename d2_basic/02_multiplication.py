# _*_coding : utf-8 _*_
# @Time : 2026/12/1 14:01
# @Auther : 谢启超
# @File : 02_multiplication
# @Project : ai-app
for i in range(1,10):
    for j in range(1, i+1):
        # 默认`end="\n"` ，想在同一行连续输出就设`end="\t"` 或`end=""`
        print(f"{i} * {j}={i*j} ", end="\t")
    print()    # 起到换行作用

for i in range(1,10):
    row = []
    for j in range(1, i+1):
        row.append(f"{i}*{j}={i * j}")
    print('\t'.join(row))
