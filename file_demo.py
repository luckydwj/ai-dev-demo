from text_utils import clean_text

def read_file(file_path:str)->str:
    try:
        with open(file_path,"r",encoding="utf-8") as f:
            content = f.read()
            return clean_text(content)
    except Exception as e:
        print(f"文件读取异常: {e}")
        return ""

def write_file(file_path:str,content:str):
    try:
        with open(file_path,"w",encoding="utf-8") as f:
            f.write(content)
    except Exception as e:
        print(f"文件写入异常: {e}")


if __name__ == "__main__":
    content = read_file("test.txt")
    clean_content = clean_text(content)
    write_file("clean_result.txt", clean_content)
    print("文件处理完成")