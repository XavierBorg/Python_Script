import re
import pandas as pd
import os
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Alignment, Border, Side, Font

# ==================== CPU拓扑配置 ====================
# 根据实际情况选择架构: 'amd' 或 'intel'
cpu_config = {
    "arch": "amd",                 # amd：HG 、intel：intel/FT/兆芯
    "phys_cores": 64,                # 物理核心总数（单CPU 28核）
    "ht": True,                      # 是否开启超线程
    # AMD 特有配置（arch='amd' 时必须）
    "cores_per_ccx": 8,           # 每个CCX的物理核心数（如4或8）
    "cores_per_ccd": 16,           # 每个CCD的物理核心数（通常 = 2 * cores_per_ccx）
    # Intel 特有配置（arch='intel' 时必须）
    "cores_per_group2": None,          # 第二级分组大小（对应每个 Die 的核心数，双 Die 各 14 核）
    "cores_per_group1": None,          # 第一级分组大小（对应整个 Socket 的核心总数）
}
# ====================================================

arch = cpu_config["arch"]
phys_cores = cpu_config["phys_cores"]
ht = cpu_config.get("ht", True)
max_send = (phys_cores * 2 - 1) if ht else (phys_cores - 1)

# 根据架构生成核心到分组（level1, level2）的映射
if arch == "amd":
    cores_per_ccx = cpu_config["cores_per_ccx"]
    cores_per_ccd = cpu_config["cores_per_ccd"]
    if cores_per_ccx is None or cores_per_ccd is None:
        raise ValueError("AMD架构需要配置 cores_per_ccx 和 cores_per_ccd")
    core_to_level2 = [i // cores_per_ccx for i in range(phys_cores)]
    core_to_level1 = [i // cores_per_ccd for i in range(phys_cores)]
    level2_name = "CCX"
    level1_name = "CCD"
elif arch == "intel":
    cores_per_group2 = cpu_config["cores_per_group2"]
    cores_per_group1 = cpu_config["cores_per_group1"]
    if cores_per_group2 is None or cores_per_group1 is None:
        raise ValueError("Intel架构需要配置 cores_per_group2 和 cores_per_group1")
    core_to_level2 = [i // cores_per_group2 for i in range(phys_cores)]
    core_to_level1 = [i // cores_per_group1 for i in range(phys_cores)]
    # 根据实际拓扑修改分组名称（便于理解）
    level2_name = "Die"      # 对应每个 Die 内的核心组
    level1_name = "Socket"   # 对应整个 CPU 物理插槽
else:
    raise ValueError("arch 必须是 'amd' 或 'intel'")

print(f"架构: {arch}, 物理核心数: {phys_cores}, 超线程: {ht}")
print(f"核心到{level2_name}映射: {core_to_level2[:10]}... (共{max(core_to_level2)+1}个{level2_name})")
print(f"核心到{level1_name}映射: {core_to_level1[:10]}... (共{max(core_to_level1)+1}个{level1_name})")

# 文件路径（请根据实际情况修改）
log_file = r"D:\桌面\优化组分析\01 处理器分组测试\03 各产品测试原始数据\【驱动数据】张志鹏测试程序验证结果\7480满插内存DIE模式5.19下午开始测\整理结果.txt"
output_excel = r"D:\桌面\优化组分析\01 处理器分组测试\03 各产品测试原始数据\【驱动数据】张志鹏测试程序验证结果\7480满插内存DIE模式5.19下午开始测\7480新内核.xlsx"
os.makedirs(os.path.dirname(output_excel), exist_ok=True)

# 读取日志
encodings = ['utf-8', 'gbk', 'gb2312', 'latin-1']
content = None
for enc in encodings:
    try:
        with open(log_file, 'r', encoding=enc) as f:
            content = f.read()
        print(f"成功使用编码 {enc}")
        break
    except UnicodeDecodeError:
        continue
if content is None:
    raise Exception("无法解码文件")

data = {}
for line in content.splitlines():
    m = re.search(r'g_test_bind_main\[(\d+)\]\s+g_test_bind_send\[(\d+)\].*?average\[(\d+)\]', line)
    if m:
        data[(int(m.group(1)), int(m.group(2)))] = int(m.group(3))

# 构建矩阵
matrix = [[data.get((r, c), None) for c in range(max_send + 1)] for r in range(phys_cores)]

# 保存原始数据
df = pd.DataFrame(matrix)
df.to_excel(output_excel, index=True, header=True)
print(f"已生成原始表格：{output_excel}")

# 颜色定义
self_color = 'FFD966'
same_level2_color = 'FF9999'
same_level1_diff_level2_color = 'B3FFFF'
header_bg_color = '92D050'

# 边框样式
thin_border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)
medium_border = Border(
    left=Side(style='medium'),
    right=Side(style='medium'),
    top=Side(style='medium'),
    bottom=Side(style='medium')
)

# 加载工作簿
wb = load_workbook(output_excel)
ws = wb.active

# ---------- 表头样式 ----------
ws['A1'] = "Tx/Rx"
ws['A1'].fill = PatternFill(start_color=header_bg_color, end_color=header_bg_color, fill_type='solid')
ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
ws['A1'].border = thin_border

for col in range(1, ws.max_column + 1):
    cell = ws.cell(row=1, column=col)
    cell.fill = PatternFill(start_color=header_bg_color, end_color=header_bg_color, fill_type='solid')
    cell.alignment = Alignment(horizontal='center', vertical='center')
    cell.border = thin_border

for row in range(1, ws.max_row + 1):
    cell = ws.cell(row=row, column=1)
    cell.fill = PatternFill(start_color=header_bg_color, end_color=header_bg_color, fill_type='solid')
    cell.alignment = Alignment(horizontal='center', vertical='center')
    cell.border = thin_border

# ---------- 数据区域背景色和边框 ----------
start_row = 2
start_col = 2
for r in range(phys_cores):
    send_phys = r
    send_level2 = core_to_level2[send_phys]
    send_level1 = core_to_level1[send_phys]
    for c in range(max_send + 1):
        cell = ws.cell(row=start_row + r, column=start_col + c)
        if cell.value is None:
            cell.border = thin_border
            continue
        recv_phys = c % phys_cores
        recv_level2 = core_to_level2[recv_phys]
        recv_level1 = core_to_level1[recv_phys]
        fill = None
        if recv_phys == send_phys:
            fill = PatternFill(start_color=self_color, end_color=self_color, fill_type='solid')
        elif recv_level2 == send_level2:
            fill = PatternFill(start_color=same_level2_color, end_color=same_level2_color, fill_type='solid')
        elif recv_level1 == send_level1:
            fill = PatternFill(start_color=same_level1_diff_level2_color, end_color=same_level1_diff_level2_color, fill_type='solid')
        if fill:
            cell.fill = fill
        cell.border = thin_border
        cell.alignment = Alignment(horizontal='center', vertical='center')

# ---------- 每个 level2 组内最大值标红加粗，最小值标紫加粗（排除自身） ----------
num_level2 = max(core_to_level2) + 1
print(f"检测到 {level2_name} 数量: {num_level2}")
level2_cells = {g: [] for g in range(num_level2)}

for r in range(phys_cores):
    send_phys = r
    send_level2 = core_to_level2[send_phys]
    for c in range(max_send + 1):
        val = matrix[r][c]
        if val is None:
            continue
        recv_phys = c % phys_cores
        if recv_phys == send_phys:
            continue
        if core_to_level2[recv_phys] == send_level2:
            cell = ws.cell(row=start_row + r, column=start_col + c)
            level2_cells[send_level2].append((val, cell))

for g, cells in level2_cells.items():
    if not cells:
        continue
    values = [v for v, _ in cells]
    max_val = max(values)
    min_val = min(values)
    for val, cell in cells:
        if val == max_val:
            cell.font = Font(color='FF0000', bold=True)
        if val == min_val:
            cell.font = Font(color='800080', bold=True)

# ---------- 跨 level2 极值标记（每个发送 level2 -> 接收 level2 组合，且发送 level2 != 接收 level2） ----------
cross_level2_cells = {}
for r in range(phys_cores):
    send_phys = r
    send_level2 = core_to_level2[send_phys]
    for c in range(max_send + 1):
        val = matrix[r][c]
        if val is None:
            continue
        recv_phys = c % phys_cores
        recv_level2 = core_to_level2[recv_phys]
        if recv_level2 == send_level2:
            continue
        key = (send_level2, recv_level2)
        cell = ws.cell(row=start_row + r, column=start_col + c)
        cross_level2_cells.setdefault(key, []).append((val, cell))

for (s_g, r_g), cells in cross_level2_cells.items():
    if not cells:
        continue
    values = [v for v, _ in cells]
    max_val = max(values)
    min_val = min(values)
    for val, cell in cells:
        if val == max_val:
            cell.font = Font(color='FF0000', bold=True)
        if val == min_val:
            cell.font = Font(color='800080', bold=True)

# ---------- 按 level1 边界加粗边框 ----------
# 自动检测 level1 边界（即每个 Socket 内部的 Die 边界，但 level1 是整个 Socket，所以边界就是整个矩阵的最外框）
# 注意：对于 Intel 单 Socket 场景，level1 只有一个，因此下方循环不会添加内部边框；但为了通用性保留自动检测逻辑
boundaries = []
last = -1
for i in range(phys_cores):
    curr = core_to_level1[i]
    if curr != last:
        boundaries.append(i)
        last = curr
# boundaries 包含每个新 level1 的起始索引，去掉第一个0，只保留结束边界
cut_points = [b for b in boundaries if b != 0]

data_start_row = 2
data_start_col = 2
for boundary in cut_points:
    # 行边界
    row_idx = data_start_row + boundary - 1
    for col in range(1, ws.max_column + 1):
        cell = ws.cell(row=row_idx, column=col)
        cur = cell.border
        cell.border = Border(
            left=cur.left,
            right=cur.right,
            top=cur.top,
            bottom=Side(style='medium')
        )
    # 列边界（第一段，物理核心区域）
    col_idx = data_start_col + boundary - 1
    for row in range(1, ws.max_row + 1):
        cell = ws.cell(row=row, column=col_idx)
        cur = cell.border
        cell.border = Border(
            left=cur.left,
            right=Side(style='medium'),
            top=cur.top,
            bottom=cur.bottom
        )
    # 列边界（第二段，超线程区域，如果有）
    col_idx2 = data_start_col + phys_cores + boundary - 1
    if col_idx2 <= ws.max_column:
        for row in range(1, ws.max_row + 1):
            cell = ws.cell(row=row, column=col_idx2)
            cur = cell.border
            cell.border = Border(
                left=cur.left,
                right=Side(style='medium'),
                top=cur.top,
                bottom=cur.bottom
            )

# 最外围边框加粗
last_row = ws.max_row
last_col = ws.max_column
for col in range(1, last_col + 1):
    cell = ws.cell(row=last_row, column=col)
    cur = cell.border
    cell.border = Border(
        left=cur.left,
        right=cur.right,
        top=cur.top,
        bottom=Side(style='medium')
    )
for row in range(1, last_row + 1):
    cell = ws.cell(row=row, column=last_col)
    cur = cell.border
    cell.border = Border(
        left=cur.left,
        right=Side(style='medium'),
        top=cur.top,
        bottom=cur.bottom
    )

# 冻结第一行和第一列
ws.freeze_panes = 'B2'

# 保存最终Excel文件
wb.save(output_excel)
print("完成！已生成表格：")
print(f"- 架构: {arch}")
print(f"- {level2_name}内和跨{level2_name}均标记最大值（红色加粗）和最小值（紫色加粗）")
print(f"- 边框按{level1_name}边界加粗")
print("- 第一行和第一列已冻结")