# 개발 검증 전용: pip install openpyxl 후 프로젝트 루트에서 실행
import openpyxl,json,sys
s=openpyxl.load_workbook('data/ErrorCodeList.xlsx',data_only=True)['ErrorCode']; merged={}
for m in s.merged_cells.ranges:
 for r in range(m.min_row,m.max_row+1):
  for c in range(m.min_col,m.max_col+1):merged[r,c]=s.cell(m.min_row,m.min_col).value
def get(r,c):return str(merged.get((r,c),s.cell(r,c).value) or '')
rows=[]
for r in range(6,s.max_row+1):
 v=s.cell(r,1).value
 if v is None:continue
 rows.append(dict(code=str(v).zfill(4) if isinstance(v,int) else str(v),level=get(r,9),equipment=' / '.join(n for c,n in [(2,'WS'),(3,'IS'),(4,'WS2')] if get(r,c)=='O'),checkpoint=get(r,10),module=get(r,11),description=get(r,12),action=get(r,13)))
json.dump(rows,open(sys.argv[1],'w',encoding='utf8'),ensure_ascii=False)
