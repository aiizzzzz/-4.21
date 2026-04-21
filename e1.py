import akshare as ak
import pandas as pd

def fetch_data(bond_type: str = "国债", issue_year: str = "2023") -> pd.DataFrame:
  
    try:

        df = ak.bond_info_cm(
            bond_name="",     
            bond_code="",     
            bond_issue="",    
            bond_type=bond_type,     
            coupon_type="",   
            issue_year=issue_year,    
            underwriter="",  
            grade=""          
        )
        return df
    except Exception:
        raise

#重命名
def rename_columns(df: pd.DataFrame) -> pd.DataFrame:

    column_mapping = {
        "债券代码": "Bond Code",
        "发行人/受托机构": "Issuer",
        "债券类型": "Bond Type",
        "发行日期": "Issue Date",
        "最新债项评级": "Latest Rating"
    }

    df_renamed = df[list(column_mapping.keys())].copy()
    df_renamed = df_renamed.rename(columns=column_mapping)



    return df_renamed


def main():

    # 获取债券数据
    bond_data = fetch_data(bond_type="国债", issue_year="2023")

    if bond_data.empty:
        print("未获取数据")
        return

    filtered_data = rename_columns(bond_data)

    print(filtered_data.head())
    print(filtered_data.info())

    # 保存为CSV文件
    output_file = "treasury_bonds_2023.csv"
    filtered_data.to_csv(output_file, index=False, encoding="utf-8-sig")
    print("已成功保存")
    return filtered_data


if __name__ == "__main__":
    main()