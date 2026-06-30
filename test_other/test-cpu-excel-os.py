import pandas as pd
import os
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Alignment
from collections import defaultdict

# ==================== CPU拓扑配置 ====================
cpu_config = {
    "arch": "amd",
    "phys_cores": 64,
    "ht": True,
    "cores_per_ccx": 8,
    "cores_per_ccd": 16,
}
# ====================================================

arch = cpu_config["arch"]
phys_cores = cpu_config["phys_cores"]
ht = cpu_config.get("ht", True)
max_cols = phys_cores * 2 if ht else phys_cores

if arch == "amd":
    cores_per_ccx = cpu_config["cores_per_ccx"]
    cores_per_ccd = cpu_config["cores_per_ccd"]
    core_to_ccx = [i // cores_per_ccx for i in range(phys_cores)]
    core_to_ccd = [i // cores_per_ccd for i in range(phys_cores)]
    level2_name = "CCX"
    level1_name = "CCD"
else:
    raise ValueError("请使用AMD配置")

# 输入文件路径（直接修改原文件，保留原始数据表）
input_excel = r"D:\桌面\优化组分析\01 处理器分组测试\03 各产品测试原始数据\【驱动数据】张志鹏测试程序验证结果\7480满插内存DIE模式5.19下午开始测\7480新内核.xlsx"
output_excel = input_excel  # 直接覆盖原文件（但只添加/替换“统计结果”表）

print(f"输入文件: {input_excel}")
print(f"将在原文件中添加/替换「统计结果」工作表，原始数据表不会被覆盖。")

# 检查原文件是否被Excel打开（避免写入失败）
if os.path.exists(output_excel):
    try:
        with open(output_excel, 'a'):
            pass
    except PermissionError:
        print("错误：原 Excel 文件正在被占用，请关闭该文件后重新运行脚本。")
        exit(1)

# 读取原始数据（第一个sheet）
df_raw = pd.read_excel(input_excel, sheet_name=0, index_col=0)
data_matrix = df_raw.values

# 判断单位
all_vals = []
for r in range(phys_cores):
    for c in range(max_cols):
        v = data_matrix[r][c]
        if v is not None:
            all_vals.append(v)
if not all_vals:
    raise Exception("没有有效数据")

total = len(all_vals)
small_count = sum(1 for v in all_vals if v < 50000)
if small_count > total / 2:
    unit = "k"
    divisor = 1000.0
    def format_val(v):
        return round(v / divisor, 1)
else:
    unit = "W"
    divisor = 10000.0
    def format_val(v):
        return int(v // divisor)

# 数据收集
self_vals = []
same_ccx_per_ccd = defaultdict(list)
per_ccd_cross_ccx_vals = defaultdict(list)
cross_ccd_vals = []

for send in range(phys_cores):
    send_ccx = core_to_ccx[send]
    send_ccd = core_to_ccd[send]
    for recv_col in range(max_cols):
        val = data_matrix[send][recv_col]
        if val is None:
            continue
        recv_phys = recv_col % phys_cores
        recv_ccx = core_to_ccx[recv_phys]
        recv_ccd = core_to_ccd[recv_phys]

        if recv_phys == send:
            self_vals.append(val)
        elif recv_ccx == send_ccx:
            same_ccx_per_ccd[send_ccd].append(val)
        elif recv_ccd == send_ccd:
            per_ccd_cross_ccx_vals[send_ccd].append(val)
        else:
            cross_ccd_vals.append({
                'src_ccd': send_ccd,
                'dst_ccd': recv_ccd,
                'val': val
            })

def get_min_max_avg(vals):
    if not vals:
        return None, None, None
    return format_val(min(vals)), format_val(max(vals)), format_val(sum(vals)/len(vals))

# 通用区间格式化（用于多对多，保持 (start-end,start-end) 格式）
def format_interval_list(pairs, max_items=4):
    if not pairs:
        return ""
    if len(pairs) <= max_items:
        return "".join(f"({s_s}-{s_e},{r_s}-{r_e})" for (s_s, s_e, r_s, r_e) in pairs)
    first_two = pairs[:2]
    last_two = pairs[-2:]
    first_str = "".join(f"({s_s}-{s_e},{r_s}-{r_e})" for (s_s, s_e, r_s, r_e) in first_two)
    last_str = "".join(f"({s_s}-{s_e},{r_s}-{r_e})" for (s_s, s_e, r_s, r_e) in last_two)
    return first_str + "..." + last_str

# ========== 自环描述改为 (0,0)(1,1)... 格式 ==========
def build_desc_for_self():
    cores = list(range(phys_cores))
    if len(cores) <= 4:
        return "".join(f"({c},{c})" for c in cores)
    first_two = cores[:2]
    last_two = cores[-2:]
    first_str = "".join(f"({c},{c})" for c in first_two)
    last_str = "".join(f"({c},{c})" for c in last_two)
    return first_str + "..." + last_str
# ===================================================

def build_desc_for_same_ccx_in_ccd(ccd_id):
    ccd_cores = [i for i, g in enumerate(core_to_ccd) if g == ccd_id]
    if not ccd_cores:
        return ""
    ccx_groups = {}
    for core in ccd_cores:
        ccx = core_to_ccx[core]
        ccx_groups.setdefault(ccx, []).append(core)
    all_pairs = []
    for ccx, cores in ccx_groups.items():
        if len(cores) < 2:
            continue
        start, end = cores[0], cores[-1]
        all_pairs.append((start, end, start, end))
    return format_interval_list(all_pairs)

def build_desc_for_ccd_cross_ccx(ccd_id):
    ccd_cores = [i for i, g in enumerate(core_to_ccd) if g == ccd_id]
    if not ccd_cores:
        return ""
    ccx_groups = {}
    for core in ccd_cores:
        ccx = core_to_ccx[core]
        ccx_groups.setdefault(ccx, []).append(core)
    ccx_ids = sorted(ccx_groups.keys())
    if len(ccx_ids) < 2:
        return ""
    pairs = []
    for i, ccx_a in enumerate(ccx_ids):
        cores_a = ccx_groups[ccx_a]
        start_a, end_a = cores_a[0], cores_a[-1]
        for ccx_b in ccx_ids[i+1:]:
            cores_b = ccx_groups[ccx_b]
            start_b, end_b = cores_b[0], cores_b[-1]
            pairs.append((start_a, end_a, start_b, end_b))
            pairs.append((start_b, end_b, start_a, end_a))
    return format_interval_list(pairs)

def build_desc_for_cross_ccd(src_ccd, dst_ccd):
    src_cores = [i for i, g in enumerate(core_to_ccd) if g == src_ccd]
    dst_cores = [i for i, g in enumerate(core_to_ccd) if g == dst_ccd]
    if not src_cores or not dst_cores:
        return ""
    src_start, src_end = src_cores[0], src_cores[-1]
    dst_start, dst_end = dst_cores[0], dst_cores[-1]
    return f"({src_start}-{src_end},{dst_start}-{dst_end})"

# 构建结果行
results_rows = []

# D0: 自己到自己（新格式）
self_min, self_max, self_avg = get_min_max_avg(self_vals)
results_rows.append({
    "备注": "自己到自己",
    "实测CPU": build_desc_for_self(),
    "平均值": self_avg,
    "最小值": self_min,
    "最大值": self_max,
    "is_yellow": False
})

# D1_CCD*: 每个CCD内同CCX（最优组）
for ccd_id in sorted(same_ccx_per_ccd.keys()):
    vals = same_ccx_per_ccd[ccd_id]
    if not vals:
        continue
    ccd_min, ccd_max, ccd_avg = get_min_max_avg(vals)
    desc = build_desc_for_same_ccx_in_ccd(ccd_id)
    if desc:
        results_rows.append({
            "备注": f"{level1_name}{ccd_id}内同{level2_name}（最优组）",
            "实测CPU": desc,
            "平均值": ccd_avg,
            "最小值": ccd_min,
            "最大值": ccd_max,
            "is_yellow": True
        })

# D2_CCD*: 每个CCD内跨CCX
for ccd_id in sorted(per_ccd_cross_ccx_vals.keys()):
    vals = per_ccd_cross_ccx_vals[ccd_id]
    if not vals:
        continue
    ccd_min, ccd_max, ccd_avg = get_min_max_avg(vals)
    desc = build_desc_for_ccd_cross_ccx(ccd_id)
    if desc:
        results_rows.append({
            "备注": f"{level1_name}{ccd_id}内跨{level2_name}",
            "实测CPU": desc,
            "平均值": ccd_avg,
            "最小值": ccd_min,
            "最大值": ccd_max,
            "is_yellow": False
        })

# 跨CCD聚合
cross_agg = defaultdict(list)
for item in cross_ccd_vals:
    cross_agg[(item['src_ccd'], item['dst_ccd'])].append(item['val'])

cross_rows_data = []
for (src, dst), vals in sorted(cross_agg.items()):
    if src == dst:
        continue
    ccd_min, ccd_max, ccd_avg = get_min_max_avg(vals)
    desc = build_desc_for_cross_ccd(src, dst)
    cross_rows_data.append({
        "备注": f"{level1_name}{src}→{level1_name}{dst}",
        "实测CPU": desc,
        "平均值": ccd_avg,
        "最小值": ccd_min,
        "最大值": ccd_max,
        "src_ccd": src,
        "is_yellow": False
    })

start_cross_idx = len(results_rows)
for row_data in cross_rows_data:
    results_rows.append(row_data)

# 添加连续编号
for idx, row in enumerate(results_rows):
    row["编号"] = f"D{idx}"

# 列名与单位
if unit == "k":
    avg_col = "平均值/k"
    min_col = "最小值/k"
    max_col = "最大值/k"
else:
    avg_col = "平均值/W"
    min_col = "最小值/W"
    max_col = "最大值/W"

results = pd.DataFrame(results_rows)
results = results[["编号", "备注", "实测CPU", "平均值", "最小值", "最大值"]]
results.rename(columns={"平均值": avg_col, "最小值": min_col, "最大值": max_col}, inplace=True)

# 写入Excel：追加模式，如果已有“统计结果”工作表则替换，其他工作表（包括原始数据）不受影响
with pd.ExcelWriter(output_excel, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
    results.to_excel(writer, sheet_name='统计结果', index=False)

# 应用样式和合并备注单元格
wb = load_workbook(output_excel)
ws = wb['统计结果']

# 表头样式
header_bg = PatternFill(start_color='92D050', end_color='92D050', fill_type='solid')
for col in range(1, ws.max_column + 1):
    cell = ws.cell(row=1, column=col)
    cell.fill = header_bg
    cell.alignment = Alignment(horizontal='center', vertical='center')

# 黄色底纹和左对齐
yellow_fill = PatternFill(start_color='FFFF00', end_color='FFFF00', fill_type='solid')
for row_idx, row in enumerate(results_rows, start=2):
    if row.get("is_yellow", False):
        for col in range(1, ws.max_column + 1):
            ws.cell(row=row_idx, column=col).fill = yellow_fill
    for col in range(1, ws.max_column + 1):
        cell = ws.cell(row=row_idx, column=col)
        if col == 2 or col == 3:  # 备注列和实测CPU列
            cell.alignment = Alignment(horizontal='left', vertical='center')
        else:
            cell.alignment = Alignment(horizontal='center', vertical='center')

# 合并相同源CCD的备注（跨CCD部分）
cross_group_info = {}
for i, row_data in enumerate(cross_rows_data):
    src = row_data["src_ccd"]
    excel_row = start_cross_idx + i + 2
    if src not in cross_group_info:
        cross_group_info[src] = {'start': excel_row, 'dst_list': []}
    cross_group_info[src]['end'] = excel_row
    dst_str = row_data["备注"].split('→')[1]
    cross_group_info[src]['dst_list'].append(dst_str)

for src, info in cross_group_info.items():
    start_row = info['start']
    end_row = info['end']
    if start_row == end_row:
        continue
    ws.merge_cells(start_row=start_row, start_column=2, end_row=end_row, end_column=2)
    unique_dsts = sorted(set(info['dst_list']), key=lambda x: int(x.replace(level1_name, '')))
    merged_text = f"{level1_name}{src}→" + ",".join(unique_dsts)
    ws.cell(row=start_row, column=2).value = merged_text
    ws.cell(row=start_row, column=2).alignment = Alignment(horizontal='left', vertical='center')

# 调整列宽
ws.column_dimensions['A'].width = 8
ws.column_dimensions['B'].width = 30
ws.column_dimensions['C'].width = 40
ws.column_dimensions['D'].width = 12
ws.column_dimensions['E'].width = 12
ws.column_dimensions['F'].width = 12

wb.save(output_excel)

print(f"统计结果已写入原文件: {output_excel}")
print(f"单位: {'k' if unit == 'k' else 'W'}")
print(f"共生成 {len(results_rows)} 行")
print("自环描述已优化为 (0,0)(1,1)... 格式")
print("原始数据工作表未被修改，新增了「统计结果」工作表。")