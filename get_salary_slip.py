import logging
import re
import pandas as pd
import os
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

# 配置信息
excel_file = r"C:\Users\zjh\Desktop\salary.xlsx"
output_dir = r"C:\Users\zjh\Desktop\salary_slips"
df = pd.read_excel(excel_file)

os.makedirs(output_dir,exist_ok=True)
# print(df)
#1、检查数据列是否存在
def clear_data():
    required_cols = {'姓名','工资','奖金'}
    if not all(col in df.columns for col in required_cols):
        raise ValueError(f"Excel文件中必须包含列：{required_cols}")

def get_word_slip(name,salary,bonus,output_path):
    doc = Document()
    style = doc.styles['Normal']
    font = style.font
    font.name = 'SimSun'
    font.size = Pt(12)

    # 标题
    title = doc.add_paragraph("工资条")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title.runs[0]
    title_run.font.size = Pt(16)
    title_run.font.bold = True

    doc.add_paragraph()  # 空行

    # 内容
    content = [
        f"员工姓名：{name}",
        f"基本工资：¥{salary:,.2f}",
        f"奖金：¥{bonus:,.2f}",
        f"实发工资：¥{salary + bonus:,.2f}",
    ]

    for line in content:
        p = doc.add_paragraph(line)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    doc.save(output_path)

def main():
    # 1、检查数据列是否存在
    clear_data()

    # 2、遍历每位员工
    for _,row in df.iterrows():
        name = row['姓名'].strip() if pd.notna(row["姓名"]) else ""
        salary = pd.to_numeric(row["工资"],errors="coerce")
        bonus = pd.to_numeric(row["奖金"],errors="coerce")

        if pd.isna(salary) or pd.isna(bonus) or name =="" :
            logging.warning(f"跳过无效薪酬数据：{row}")
            continue

        #“姓名”列只保留中文
        safe_name = re.sub(r'[^\u4e00-\u9fff]', '', name)

        #3、将工资另存为word格式
        word_path = os.path.join(output_dir,f"{safe_name}_工资条.docx")
        get_word_slip(name,salary,bonus,word_path)
        # print(row)
        # print(safe_name)
if __name__ =="__main__":
    main()