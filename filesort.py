from pathlib import Path
import shutil
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    filename='C:/Users/zjh/Desktop/日志.txt',
    filemode='a',
    encoding='utf-8'
)

pathway='C:/Users/zjh/Desktop/文件分类/'
directory = Path(pathway)

def category(file_path):
    '''
    根据入参，将文件移至指定路径下
    '''
    # 1、定义一个映射字典
    # 2、判断类型
    # 3、转移
    type_dict = {".txt": "文本", '.xls': '表格', '.png': '图片'}

    file_ = Path(file_path)

    if not file_.is_file():
        return 0

    file_suffix = file_.suffix

    if file_.suffix not in type_dict.keys():
        # print(f"未处理该格式： {file_.suffix}")
        logging.info(f"未处理该格式： {file_.suffix}")
        return 0

    result_path = directory / type_dict.get(file_suffix, "")
    result_path.mkdir(exist_ok=True)
    shutil.move(file_,result_path)
    logging.info(f"文件\"{file_}\"已移至目录\"{result_path}下\"")
    # print(result_path)
    return result_path

for file_name in directory.iterdir():
    #print(file_name)
    logging.info(f"正在处理文件{file_name}")
    category(file_name)
    logging.info(f"已处理完文件{file_name}")
