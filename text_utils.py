def clean_text(text:str)->str:
    try:
        if not isinstance(text,str):
            return ""
        text=text.strip()
        text=text.replace("\n"," ").replace("\r"," ")
        while "  " in text:
            text=text.replace("  "," ")
        return text
    except Exception as e:
        print(f"文本处理异常: {e}")
        return ""

if __name__ == "__main__":
    raw = "  新品活动\n限时优惠    全场八折  "
    res = clean_text(raw)
    print(f"清洗后文本: '{res}'")