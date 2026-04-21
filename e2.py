import re
from typing import List, Dict, Any


def reg_search(text: str, regex_list: List[Dict[str, str]]) -> List[Dict[str, Any]]:
  
    results = []

    for regex_dict in regex_list:
        result = {}

        for field, pattern in regex_dict.items():

            if pattern == "*自定义*":
                # 根据字段名称执行相应的匹配逻辑
                if "标的证券" in field or "股票代码" in field:
                    # 匹配股票代码格式
                    stock_pattern = r'(\d{6}\.[A-Z]{2})'
                    matches = re.findall(stock_pattern, text)
                    result[field] = matches[0] if matches else None

                elif "换股期限" in field or "日期" in field:
                    # 匹配日期YYYY-MM-DD
                    date_pattern = r'(\d{4})年(\d{1,2})月(\d{1,2})日'
                    matches = re.findall(date_pattern, text)

                    if matches:
                        formatted_dates = [
                            f"{m[0]}-{int(m[1]):02d}-{int(m[2]):02d}"
                            for m in matches
                        ]
                        result[field] = formatted_dates
                    else:
                        date_pattern2 = r'(\d{4}-\d{2}-\d{2})'
                        matches2 = re.findall(date_pattern2, text)
                        result[field] = matches2 if matches2 else None

                else:
                    default_pattern = r'[\u4e00-\u9fa5a-zA-Z0-9]+'
                    matches = re.findall(default_pattern, text)
                    result[field] = matches[0] if matches else None

            else:
               
                matches = re.findall(pattern, text, re.DOTALL | re.IGNORECASE)
                if len(matches) == 1:
                    result[field] = matches[0]
                elif len(matches) > 1:
                    result[field] = list(matches)
                else:
                    result[field] = None

        results.append(result)

    return results


#test

if __name__ == "__main__":

    text = '''
    标的证券：本期发行的证券为可交换为发行人所持中国长江电力股份
    有限公司股票（股票代码：600900.SH，股票简称：长江电力）的可交换公司债券。
    换股期限：本期可交换公司债券换股期限自可交换公司债券发行结束
    之日满12个月后的第一个交易日起至可交换债券到期日止，即2023年6月2
    日至2027年6月1日止。
    '''

    # 定义匹配规则
    regex_list = [{
        '标的证券': '*自定义*',
        '换股期限': '*自定义*'
    }]

    results = reg_search(text, regex_list)
    for result in results:
        print(result)

