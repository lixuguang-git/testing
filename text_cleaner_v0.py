import re
import string

def clean_text(text):
    """
    清洗脏文本，处理常见问题：
    1. 去除多余空格
    2. 去除HTML标签
    3. 去除特殊字符
    4. 统一大小写（可选）
    5. 去除重复内容
    6. 去除首尾空白
    """
    if not text:
        return ""
    
    # 1. 去除HTML标签
    text = re.sub(r'<[^>]+>', '', text)
    
    # 2. 去除多余空格（包括换行符、制表符等）
    text = re.sub(r'\s+', ' ', text)
    
    # 3. 去除特殊字符（可根据需要调整）
    # 保留中文、英文、数字、常用标点
    text = re.sub(r'[^\u4e00-\u9fa5a-zA-Z0-9，。！？；：,.!?;:\s]', '', text)
    
    # 4. 去除首尾空白
    text = text.strip()
    
    # 5. 去除重复的句子（简单实现，可根据需要扩展）
    sentences = text.split('。')
    seen = set()
    unique_sentences = []
    for sentence in sentences:
        if sentence and sentence not in seen:
            seen.add(sentence)
            unique_sentences.append(sentence)
    text = '。'.join(unique_sentences)
    
    return text

def advanced_clean(text, lower=False, remove_punctuation=False):
    """
    高级清洗选项
    lower: 是否转换为小写
    remove_punctuation: 是否去除所有标点
    """
    text = clean_text(text)
    
    if lower:
        text = text.lower()
    
    if remove_punctuation:
        text = re.sub(r'[{}]'.format(re.escape(string.punctuation + '，。！？；：')), '', text)
    
    return text

# 使用示例
if __name__ == "__main__":
    # 示例脏文本
    dirty_text = """
    <div class="content">
        这是一段   脏文本！！！
        有很多   多余的空格   和特殊字符@@@@
        还有HTML标签<div>和重复内容
        这是一段   脏文本！！！
    </div>
    """
    
    print("原始文本：")
    print(dirty_text)
    print("\n清洗后：")
    clean_result = clean_text(dirty_text)
    print(clean_result)
    
    print("\n高级清洗（小写+去标点）：")
    advanced_result = advanced_clean(dirty_text, lower=True, remove_punctuation=True)
    print(advanced_result)