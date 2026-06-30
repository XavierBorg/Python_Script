import pandas as pd
import os
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Alignment
from openpyxl.utils import get_column_letter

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

# 文件路径
input_excel = r"D:\桌面\优化组分析\01 处理器分组测试\03 各产品测试原始数据\【驱动数据】张志鹏测试程序验证结果\7480满插内存DIE模式5.19下午开始测\7480新内核.xlsx"
output_excel = input_excel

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
same_ccx_vals = []
per_ccd_cross_ccx_vals = {}
cross_ccd_vals = []   # 存储每个(src,dst)的详细信息，用于后续生成行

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
            same_ccx_vals.append(val)
        elif recv_ccd == send_ccd:
            per_ccd_cross_ccx_vals.setdefault(send_ccd, []).append(val)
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

# 描述生成函数（保持原有）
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

def build_desc_for_self():
    pairs = [(i, i, i, i) for i in range(phys_cores)]
    return format_interval_list(pairs, max_items=4)

def build_desc_for_same_ccx():
    num_ccx = max(core_to_ccx) + 1
    all_pairs = []
    for ccx in range(num_ccx):
        cores = [i for i, g in enumerate(core_to_ccx) if g == ccx]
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

# 构建结果行（先不填编号）
results_rows = []

# D0
self_min, self_max, self_avg = get_min_max_avg(self_vals)
results_rows.append({
    "备注": "自己到自己",
    "实测CPU": build_desc_for_self(),
    "平均值": self_avg,
    "最小值": self_min,
    "最大值": self_max,
    "group_key": None
})

# D1 同CCX内（最优组）
ccx_min, ccx_max, ccx_avg = get_min_max_avg(same_ccx_vals)
results_rows.append({
    "备注": f"同{level2_name}内（最优组）",
    "实测CPU": build_desc_for_same_ccx(),
    "平均值": ccx_avg,
    "最小值": ccx_min,
    "最大值": ccx_max,
    "group_key": None
})

# D2_CCD* 每个CCD内跨CCX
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
            "group_key": None
        })

# 跨CCD：每个(src,dst)单独一行
# 先按src_ccd分组，记录每个src对应的行索引范围，用于后续合并备注单元格
cross_rows = []  # 存储每个独立行的信息和group_key
cross_group_info = {}  # {src_ccd: {'start_idx': int, 'end_idx': int, 'dst_list': list}}

for item in cross_ccd_vals:
    src = item['src_ccd']
    dst = item['dst_ccd']
    val = item['val']
    # 这里需要按src和dst聚合，因为可能多个核心对产生多个val，需要合并统计
    # 实际上同(src,dst)会有很多对，需要将vals收集起来
    pass

# 更好的方式：先按(src,dst)聚合，再生成行
from collections import defaultdict
cross_agg = defaultdict(list)
for item in cross_ccd_vals:
    cross_agg[(item['src_ccd'], item['dst_ccd'])].append(item['val'])

# 生成跨CCD行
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
        "src_ccd": src
    })

# 将cross_rows_data加入results_rows，并记录每个src的起止索引
start_idx = len(results_rows)  # 跨CCD行开始的行号
for i, row_data in enumerate(cross_rows_data):
    row_data["group_key"] = row_data["src_ccd"]  # 用于分组合并备注
    results_rows.append(row_data)
    if row_data["src_ccd"] not in cross_group_info:
        cross_group_info[row_data["src_ccd"]] = {'start': start_idx + i, 'dst_list': []}
    cross_group_info[row_data["src_ccd"]]['end'] = start_idx + i
    # 提取目标CCD编号
    dst_str = row_data["备注"].split('→')[1]  # 格式 "CCD1→CCD0"
    cross_group_info[row_data["src_ccd"]]['dst_list'].append(dst_str)

# 添加连续编号
for idx, row in enumerate(results_rows):
    row["编号"] = f"D{idx}"

# 列名
if unit == "k":
    avg_col = "平均值/k"
    min_col = "最小值/k"
    max_col = "最大值/k"
else:
    avg_col = "平均值/W"
    min_col = "最小值/W"
    max_col = "最大值/W"

results = pd.DataFrame(results_rows)
results.rename(columns={"平均值": avg_col, "最小值": min_col, "最大值": max_col}, inplace=True)
cols = ["编号", "备注", "实测CPU", avg_col, min_col, max_col]
results = results[cols]

# 写入Excel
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

# 黄色底纹给D1行
yellow_fill = PatternFill(start_color='FFFF00', end_color='FFFF00', fill_type='solid')
for row in range(2, ws.max_row + 1):
    cell_id = ws.cell(row=row, column=1)
    if cell_id.value == "D1":
        for col in range(1, ws.max_column + 1):
            ws.cell(row=row, column=col).fill = yellow_fill

    # 对齐方式
    for col in range(1, ws.max_column + 1):
        cell = ws.cell(row=row, column=col)
        if col == 2 or col == 3:
            cell.alignment = Alignment(horizontal='left', vertical='center')
        else:
            cell.alignment = Alignment(horizontal='center', vertical='center')

# 合并相同源CCD的备注单元格
for src, info in cross_group_info.items():
    start_row = info['start'] + 2  # Excel行号从1开始，第1行是表头，数据从第2行开始
    end_row = info['end'] + 2
    if start_row == end_row:
        continue
    # 合并B列（备注列，列号2）
    ws.merge_cells(start_row=start_row, start_column=2, end_row=end_row, end_column=2)
    # 设置合并后单元格的值为汇总文本
    dst_list = info['dst_list']
    # 去重并排序
    unique_dsts = sorted(set(dst_list), key=lambda x: int(x.replace(level1_name, '')))
    merged_text = f"{level1_name}{src}→" + ",".join(unique_dsts)
    ws.cell(row=start_row, column=2).value = merged_text
    # 垂直居中
    ws.cell(row=start_row, column=2).alignment = Alignment(horizontal='left', vertical='center')

# 调整列宽
ws.column_dimensions['A'].width = 8
ws.column_dimensions['B'].width = 30
ws.column_dimensions['C'].width = 40
ws.column_dimensions['D'].width = 12
ws.column_dimensions['E'].width = 12
ws.column_dimensions['F'].width = 12

wb.save(output_excel)

print(f"统计结果已生成，单位: {'k' if unit == 'k' else 'W'}")
print(f"共生成 {len(results_rows)} 行（跨CCD行仅合并备注单元格，其他数据保持独立）")