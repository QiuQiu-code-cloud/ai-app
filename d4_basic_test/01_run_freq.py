# _*_coding : utf-8 _*_
# @Time : 2026/12/9 12:29
# @Auther : 谢启超
# @File : 01_run_freq_test
# @Project : ai-app
import json
import sys
import os

# 获取根目录
# __file__ 是 Python 内置变量，表示当前脚本文件的路径
# os.path.abspath()把文件路径转成绝对路径:
#   E:\pyCharm_python_projs\ai-app\d4_basic_test\01_run_freq.py
# os.path.dirname 取所在目录（去掉当前文件名）:
#   E:\pyCharm_python_projs\ai-app\d4_basic_test\
#   E:\pyCharm_python_projs\ai-app
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# sys.path 是 Python 查找模块的搜索路径列表
# 把根目录插入到 列表的最前面，这样查找模块会最先从这个路径下去找
sys.path.insert(0, ROOT)

from d4_package import counter_word

def main():
    filepath = os.path.join(ROOT, "d3_data", "article.txt")
    # sys.arg是命令行参数列表
    # 例如：输入命令：python 01_run_freq.py 5
    # sys.arg[0]表示脚本名 01_run_freq.py
    # sys.arg[1]表示第一个参数  5
    top_n = int(sys.argv[1]) if len(sys.argv) > 1 else 10

    try:
        lst_tup = counter_word(filepath, top_n)
    except FileNotFoundError:
        print(f"文件不存在：{filepath}")
        sys.exit(1)
    except Exception as e:
        print(f"出错了：{e}")
        sys.exit(1)

    print(f"{'排序':<4}{'单词':<15}{'次数':>5}")
    for i, (w,c) in enumerate(lst_tup, 1):
        print(f"{i:<4}{w:<15}{c:>5}")

    text_list = [{"rank": i, "word": w, "count": c} for i, (w, c) in enumerate(lst_tup, 1)]
    json_lst = json.dumps(text_list, ensure_ascii=False, indent=2)

    w_filepath = os.path.join(ROOT, "d3_data", "topn_result.json")
    with open(w_filepath, "w", encoding="utf-8") as f:
        f.write(json_lst)


if __name__ == "__main__":
    main()