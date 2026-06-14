import re

with open(r'd:\subject.1\one\装柜计算器.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Simple replacements dict
R = {
    '<body class="bg-slate-50 h-screen flex flex-col overflow-hidden text-slate-800">':
    '<body class="h-screen flex flex-col overflow-hidden" style="background:var(--bg);color:var(--text);">',
    
    'class="w-full md:w-[440px] lg:w-[480px] bg-slate-50/50 border-r border-slate-200/60 flex flex-col shrink-0 overflow-hidden"':
    'class="w-full md:w-2/5 lg:w-2/5 flex flex-col shrink-0 overflow-hidden" style="background:rgba(244,241,234,0.5);border-right:1px solid var(--border);"',
    
    '<div class="flex-1 overflow-y-auto p-4 space-y-3 aside-scroll" style="scrollbar-width:thin;">':
    '<div class="flex-1 overflow-y-auto p-5 space-y-4 aside-scroll" style="scrollbar-width:thin;">',
    
    '<div class="grid grid-cols-3 gap-2" id="containerGrid"></div>':
    '<div class="grid grid-cols-4 gap-2" id="containerGrid"></div>',
    
    'class="flex-1 relative preview-bg hidden md:flex flex-col min-w-0"':
    'class="flex-1 relative hidden md:flex flex-col min-w-0" style="background:linear-gradient(145deg,#2a2a2a 0%,#1a1a1a 50%,#111 100%);"',
    
    '<section id="previewSection" class="flex-1 relative preview-bg hidden md:flex flex-col min-w-0">':
    '<section id="previewSection" class="flex-1 relative hidden md:flex flex-col min-w-0" style="background:linear-gradient(145deg,#2a2a2a 0%,#1a1a1a 50%,#111 100%);">',
    
    '<div class="flex bg-white/90 backdrop-blur-sm rounded-lg border shadow-sm overflow-hidden text-[10px]">':
    '<div class="flex bg-white/10 backdrop-blur-sm rounded-lg border border-white/10 overflow-hidden text-[10px]">',
    
    'hover:bg-blue-50 transition text-slate-500 hover:text-blue-600': 'transition text-white/50 hover:text-white hover:bg-white/10',
    'bg-blue-50 text-blue-600 font-medium': 'bg-white/20 text-white font-medium',
    'border-l border-slate-100': 'border-l border-white/10',
    
    'class="px-3 py-1.5 bg-white/90 backdrop-blur-sm text-xs rounded-lg border shadow-sm hover:bg-white transition text-slate-600">重置视角':
    'class="px-3 py-1.5 bg-white/10 backdrop-blur-sm text-xs rounded-lg border border-white/10 text-white/60 hover:bg-white/20 transition">重置视角',
    
    'class="absolute inset-0 flex items-center justify-center text-slate-400 text-sm pointer-events-none select-none"':
    'class="absolute inset-0 flex items-center justify-center text-white/30 text-sm pointer-events-none select-none"',
    
    '<div class="text-slate-400 font-medium">配置货物后点击「计算装载方案」</div><div class="text-slate-300 text-xs mt-1">拖拽旋转 · 滚轮缩放</div>':
    '<div class="text-white/40 font-medium">配置货物后点击「计算装载方案」</div><div class="text-white/20 text-xs mt-1">拖拽旋转 · 滚轮缩放</div>',
    
    '<div class="text-slate-400 font-medium">输入参数后点击「计算卷径 & 箱规」</div><div class="text-slate-300 text-xs mt-1">拖拽旋转 · 滚轮缩放</div>':
    '<div class="text-white/40 font-medium">输入参数后点击「计算卷径 & 箱规」</div><div class="text-white/20 text-xs mt-1">拖拽旋转 · 滚轮缩放</div>',
    
    '<div class="text-slate-400 font-medium">输入参数后点击「计算装箱数」</div><div class="text-slate-300 text-xs mt-1">拖拽旋转 · 滚轮缩放</div>':
    '<div class="text-white/40 font-medium">输入参数后点击「计算装箱数」</div><div class="text-white/20 text-xs mt-1">拖拽旋转 · 滚轮缩放</div>',
    
    'class="h-9 bg-white/70 backdrop-blur-sm border-t border-slate-200/60 flex items-center px-4 text-xs text-slate-400 shrink-0 gap-4"':
    'class="h-9 bg-white/5 backdrop-blur-sm border-t border-white/5 flex items-center px-4 text-xs text-white/30 shrink-0 gap-4"',
    
    '<div class="md:hidden border-t border-slate-200 bg-slate-100" style="height:260px;position:relative">':
    '<div class="md:hidden border-t" style="height:260px;position:relative;border-color:var(--border);background:#1a1a1a;">',
    
    'class="absolute inset-0 flex items-center justify-center text-xs text-slate-400 pointer-events-none">计算后显示 3D 预览':
    'class="absolute inset-0 flex items-center justify-center text-xs text-white/30 pointer-events-none">计算后显示 3D 预览',
    
    'class="text-2xl font-bold text-blue-700"': 'class="stat-num"',
    'class="text-2xl font-bold text-emerald-700"': 'class="stat-num"',
    'class="result-card green"': 'class="result-card"',
    
    '<div class="text-2xl font-bold text-blue-700" id="bagResTotal">—</div>': '<div class="stat-num" id="bagResTotal">—</div>',
    '<div class="text-2xl font-bold text-emerald-700" id="bagResUtil">—</div>': '<div class="stat-num" id="bagResUtil">—</div>',
    
    'const COLORS = [0xd97706, 0x2563eb, 0x059669, 0xdc2626, 0x7c3aed, 0x0891b2];':
    'const COLORS = [0xb8860b, 0x4a6fa5, 0x5a8a6a, 0xb85c5c, 0x7a6b9a, 0x5a8a9a];',
    
    '🖱 拖拽旋转 · 滚轮缩放': '拖拽旋转 · 滚轮缩放',
    
    'class="text-slate-500 mb-1 block"': 'class="mb-1 block" style="color:var(--muted);"',
    'class="text-[10px] text-slate-400 block"': 'class="text-[10px] block" style="color:var(--muted);"',
    'class="text-[10px] text-slate-500"': 'class="stat-label"',
    
    'class="text-xs text-slate-500">使用托盘': 'class="text-xs" style="color:var(--muted);">使用托盘',
    'class="text-xs text-slate-500">显示网格': 'class="text-xs" style="color:var(--muted);">显示网格',
    'class="text-xs text-slate-500">启用': 'class="text-xs" style="color:var(--muted);">启用',
    
    'class="text-xs text-blue-500 hover:text-blue-700 cursor-pointer transition" id="toggleDetail"':
    'class="text-xs cursor-pointer transition" style="color:var(--text);font-weight:600;" id="toggleDetail"',
    
    '▶ 计算详情': '▶ DETAILS',
    '▼ 计算详情': '▼ DETAILS',
    
    'class="text-xs text-blue-500 hover:text-blue-700 font-medium transition" id="btnAddCargo">+ 添加货物':
    'class="text-xs font-bold transition" style="color:var(--text);border:1px solid var(--border);padding:6px 14px;border-radius:10px;" id="btnAddCargo">+ 添加货物',
    
    'class="text-slate-300 hover:text-red-500 transition text-xs"': 'class="transition text-xs" style="color:var(--muted);"',
    'class="text-slate-300 hover:text-red-500 transition text-sm leading-none"': 'class="transition text-sm leading-none" style="color:var(--muted);"',
    
    'class="h-px bg-slate-100 my-2"': 'class="h-px my-2" style="background:var(--border);"',
    
    'class="input-field w-24"': 'class="input-field" style="width:96px;"',
}

for old, new in R.items():
    html = html.replace(old, new)

# 3D preview labels
for old_label, new_label in [
    ('<span class="px-3 py-1.5 bg-white/90 backdrop-blur-sm text-xs rounded-full border shadow-sm font-medium text-slate-600">3D 装载预览</span>',
     '<span class="px-3 py-1.5 bg-white/10 backdrop-blur-sm text-xs rounded-full border border-white/10 font-medium text-white/70">3D Loading Preview</span>'),
    ('<span class="px-3 py-1.5 bg-white/90 backdrop-blur-sm text-xs rounded-full border shadow-sm font-medium text-slate-600">3D 卷料预览</span>',
     '<span class="px-3 py-1.5 bg-white/10 backdrop-blur-sm text-xs rounded-full border border-white/10 font-medium text-white/70">3D Roll Preview</span>'),
    ('<span class="px-3 py-1.5 bg-white/90 backdrop-blur-sm text-xs rounded-full border shadow-sm font-medium text-slate-600">3D 装箱预览</span>',
     '<span class="px-3 py-1.5 bg-white/10 backdrop-blur-sm text-xs rounded-full border border-white/10 font-medium text-white/70">3D Bag Preview</span>'),
]:
    html = html.replace(old_label, new_label)

# Section titles
for old_t, new_t in [
    ('<h2 class="section-title">选择集装箱</h2>', '<h2 class="section-title">CONTAINER · 选择集装箱</h2>'),
    ('<h2 class="section-title">货物清单</h2>', '<h2 class="section-title">CARGO LIST · 货物清单</h2>'),
    ('<h2 class="section-title">托盘设置</h2>', '<h2 class="section-title">PALLET · 托盘设置</h2>'),
    ('<h2 class="section-title">其他参数</h2>', '<h2 class="section-title">PARAMS · 其他参数</h2>'),
    ('<h2 class="section-title">卷料参数</h2>', '<h2 class="section-title">ROLL · 卷料参数</h2>'),
    ('<h2 class="section-title">推荐纸箱箱规</h2>', '<h2 class="section-title">SUGGEST · 推荐箱规</h2>'),
    ('<h2 class="section-title">袋子参数</h2>', '<h2 class="section-title">BAG · 袋子参数</h2>'),
    ('<h2 class="section-title">外箱参数（外尺寸）</h2>', '<h2 class="section-title">BOX · 外箱参数</h2>'),
    ('<h2 class="section-title" style="margin-bottom:0">自定义箱规</h2>', '<h2 class="section-title" style="margin-bottom:0">CUSTOM · 自定义箱规</h2>'),
    ('<h2 class="section-title">装载结果</h2>', '<h2 class="section-title">RESULT · 装载结果</h2>'),
]:
    html = html.replace(old_t, new_t)

# Result cards initial placeholders
html = html.replace(
    '<div class="result-card"><div class="text-2xl font-bold text-slate-300">—</div><div class="text-[10px] text-slate-400">总箱数</div></div>',
    '<div class="result-card"><div class="stat-num" style="color:var(--border);">—</div><div class="stat-label">TOTAL BOXES</div></div>'
)
html = html.replace(
    '<div class="result-card green"><div class="text-2xl font-bold text-slate-300">—</div><div class="text-[10px] text-slate-400">总重量 (kg)</div></div>',
    '<div class="result-card"><div class="stat-num" style="color:var(--border);">—</div><div class="stat-label">TOTAL WEIGHT (KG)</div></div>'
)
html = html.replace(
    '<div class="result-card"><div class="text-2xl font-bold text-slate-300">—</div><div class="text-[10px] text-slate-400">空间利用率</div></div>',
    '<div class="result-card"><div class="stat-num" style="color:var(--border);">—</div><div class="stat-label">SPACE USED</div></div>'
)

# Bag result labels
html = html.replace(
    '<div class="text-[10px] text-slate-500">单箱最大装箱数</div>',
    '<div class="stat-label">MAX BAGS / BOX</div>'
)
html = html.replace(
    '<div class="text-[10px] text-slate-500">空间利用率</div>',
    '<div class="stat-label">SPACE USED</div>'
)

# Bottom areas
html = html.replace(
    'class="p-4 border-t border-slate-200/60 shrink-0 bg-white/50">\n            <button id="btnCalc" class="btn-primary">计算装载方案</button>',
    'class="p-5 border-t shrink-0" style="border-color:var(--border);background:var(--panel);">\n            <button id="btnCalc" class="btn-primary">计算装载方案</button>'
)
html = html.replace(
    'class="p-4 border-t border-slate-200/60 shrink-0 bg-white/50 flex gap-2"',
    'class="p-5 border-t shrink-0 flex gap-2" style="border-color:var(--border);background:var(--panel);"'
)
html = html.replace(
    'class="p-4 border-t border-slate-200/60 shrink-0 bg-white/50">\n        <button id="btnCalcRoll" class="btn-primary">计算卷径 & 箱规</button>',
    'class="p-5 border-t shrink-0" style="border-color:var(--border);background:var(--panel);">\n        <button id="btnCalcRoll" class="btn-primary">计算卷径 & 箱规</button>'
)
html = html.replace(
    'class="p-4 border-t border-slate-200/60 shrink-0 bg-white/70" id="resultPanel"',
    'class="p-5 border-t shrink-0" style="border-color:var(--border);background:var(--panel);" id="resultPanel"'
)

# Result detail areas
html = html.replace(
    'class="text-xs space-y-1 bg-slate-50/50 rounded-xl p-3 border border-slate-100"',
    'class="text-xs space-y-1 rounded-xl p-3 border" style="background:#fafaf8;border-color:var(--border);"'
)
html = html.replace(
    'class="bg-slate-50/50 rounded-xl p-3 border border-slate-100 space-y-2 text-xs"',
    'class="rounded-xl p-3 border space-y-2 text-xs" style="background:#fafaf8;border-color:var(--border);"'
)
html = html.replace(
    'class="mt-2 bg-slate-50/50 rounded-xl p-3 border border-slate-100 text-xs hidden" id="customBoxResult"',
    'class="mt-2 rounded-xl p-3 border text-xs hidden" style="background:#fafaf8;border-color:var(--border);" id="customBoxResult"'
)

# Bag buttons
html = html.replace(
    'class="flex-1 py-3 text-slate-500 font-medium rounded-xl border border-slate-200 hover:bg-slate-50 transition text-sm">一键清空',
    'class="flex-1 py-3 font-medium rounded-xl border transition text-sm" style="color:var(--muted);border-color:var(--border);">一键清空'
)
html = html.replace(
    'class="flex-1 py-3 text-emerald-600 font-medium rounded-xl border border-emerald-200 hover:bg-emerald-50 transition text-sm">预估箱尺寸',
    'class="flex-1 py-3 font-medium rounded-xl border transition text-sm" style="color:var(--text);border-color:var(--border);">预估箱尺寸'
)

# Warning/error boxes
html = html.replace(
    'class="hidden text-xs text-red-700 bg-red-50 border border-red-100 rounded-xl px-3 py-2"',
    'class="hidden text-xs rounded-xl px-3 py-2" style="color:#dc2626;background:#fef2f2;border:1px solid #fecaca;"'
)
html = html.replace(
    'class="text-xs text-amber-600 bg-amber-50 border border-amber-100 rounded-lg px-3 py-2 mt-2"',
    'class="text-xs rounded-lg px-3 py-2 mt-2" style="color:#92400e;background:#fffbeb;border:1px solid #fde68a;"'
)
html = html.replace(
    'class="text-xs text-red-600 bg-red-50 border border-red-100 rounded-lg px-3 py-2 mt-2"',
    'class="text-xs rounded-lg px-3 py-2 mt-2" style="color:#dc2626;background:#fef2f2;border:1px solid #fecaca;"'
)
html = html.replace(
    'class="text-xs text-emerald-600 bg-emerald-50 border border-emerald-100 rounded-lg px-3 py-2 mt-2"',
    'class="text-xs rounded-lg px-3 py-2 mt-2" style="color:#059669;background:#ecfdf5;border:1px solid #a7f3d0;"'
)

# Placeholder texts
html = html.replace(
    '<div class="text-xs text-slate-400 text-center py-2">配置货物后点击计算</div>',
    '<div class="text-xs text-center py-2" style="color:var(--muted);">配置货物后点击计算</div>'
)
html = html.replace(
    '<div class="text-xs text-slate-400 text-center py-2">计算后显示详情</div>',
    '<div class="text-xs text-center py-2" style="color:var(--muted);">计算后显示详情</div>'
)
html = html.replace(
    '<div class="text-xs text-slate-400 text-center py-1">计算后推荐箱规</div>',
    '<div class="text-xs text-center py-1" style="color:var(--muted);">计算后推荐箱规</div>'
)
html = html.replace(
    '<div class="text-slate-400 text-center py-2">输入参数后自动计算卷径</div>',
    '<div class="text-center py-2" style="color:var(--muted);">输入参数后自动计算卷径</div>'
)
html = html.replace(
    '<div class="text-xs text-slate-400 text-center py-2">计算卷径后自动推荐</div>',
    '<div class="text-xs text-center py-2" style="color:var(--muted);">计算卷径后自动推荐</div>'
)

# Grid spacing
html = html.replace(
    'class="grid grid-cols-3 gap-2 mb-2" id="resultSummary"',
    'class="grid grid-cols-3 gap-3 mb-3" id="resultSummary"'
)
html = html.replace(
    'class="grid grid-cols-2 gap-2 mb-2"',
    'class="grid grid-cols-2 gap-3 mb-3"'
)
html = html.replace(
    'class="space-y-2" id="cargoItems"',
    'class="space-y-3" id="cargoItems"'
)

# Header replacement
header_start = html.find('<!-- 顶栏 -->')
header_end = html.find('</header>', header_start) + len('</header>')

new_header = '''<!-- 顶栏 -->
<header class="h-16 bg-white/70 backdrop-blur-xl border-b flex items-center px-6 shrink-0 z-10" style="border-color:var(--border);">
    <div class="flex items-center gap-4">
        <img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAALgAAADSCAYAAAD5XAr7AAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAAJcEhZcwAADsMAAA7DAcdvqGQAAKOrSURBVHhe7b31e9XX9i38/hfvD/e+935PBYtn7x2lx+oKtNAW6i3u7u4WT3C3uBGSEEODa6F4Ke7uznifMedae3+Sg7ZAC4f1PPP5bEuCjM/ImGPOudb/g5fr5XqB1/9T/YWX6+V6kdZLgL9cL/R6CfCX64VeLwH+cr3Q6yXAX64Xer0E+Mv1Qq+HAvzuXRt3ccc8vnP3rjz3vcbrXdy5Y64PijvArTt3NG7fxa07d/V6m8+dr93W8L5v4s5d3DSP79y5c9+fqX8+35/V+/ep8rd7/tfdF+5v9GTXQwCuQLpy4zZOXr6OI+ev4/D56zh64TqOX7yGYxdv4ND569hz6go2Hr6AtYfOY/3hC9hw+II8d8amIxew8chFrD14Hkt/O4uFu06jYPspLNjBOG2u9vFpLOB78r55bqKAsf0USnadwtJ9Z7D+8EVs5Pc+fEF+NuOXY5ew9/RV+bMeuXANp67ckL+DD+i8Pt/AILDv3OUNfud5/6s81XVfgN+9ewd379zFvjNXUbzjFOIrD2DU0t8wdtk+xC7fj7jKA4hbfhBjlh7AgLJf0T5/B1rmbEPrvB1onb8DbfJ2muDjHWibvxPt8neiec42NEnbgo9nbcZ70zbhg6mO4HNvbDRR9XV+zftTN6DerM1okvoLWpnvzZ/Bx61yd6JL4R4MLNuLMUv3IWbZPqSsOoRZG44i/5cTKN11GusOX8CR81dx49bt6n/t52Zdv3kdZy6fxm8nd+PQ2f24evNK9Y+8XA8G+F3cvn0HFbtPC4CCE1bDL24VwlPWwpO8Bu5kXtcizFxDE9cgNGE1XEmrEZq8GqFJaxGatAahias1klYhNInvr5HHwUmrEcKIX4OQ+NUISViNkMQ1JlYhJJHPfa+FJq7yRcJK+VmhiWvhSub305/h4s/h60n65+OfzT1uDcJS1sKdtAYRyWvx5qQN6DR/p4D93LUb1f/az826dO0i9p7chYLNGUhdPQ3r9q3ExSvncOfO83vTPo31YIDfAcp+PY2WeTtQJ2YVao5dCbeAleBVMGusFXARvBJ8nOJ47L2uFkDyhpBIXC03iyfZXHnzpNir3kj2McFKoDrDLT9Dge0MubH4ZxLg8+bQmyQgfjVeH7MC703diLjlB3D04rXqf+3nZt3GHVy4ehbl2+aja/r36Jb+A+ZvnId9p3bh1u2buIOX0oXrIQC/i4pfz6Dt/J0IjF8Nv9hViBRwrasGNufzNQhLVtaUcD42z/lbQCJpNSLktdXynvd1G/zsuHUazq8z4f3+zkji9+LPNH8meU0/S6DXGLsS70zZiJhl+3Hk4vXqf+3nat24dR1bDq1H35yWaDTuDfTI+AmpayaLbLly41L1j/9XrkcDeP5OBBmJEjluLcIs6JxRHZxJqzX4uPpnzHsEXQRZ2jz2vmfBbQFuH9uw35tR/T3njSA/k5/na6vhTlorN+lH0zchccVBHHvOAc486cLVM8hcOxNfT3oH/x71OppM+DfGVQzDou1FOHHxKG7dvlX9y/6r1oMBfqsawONXIXI8mfEeAK8OLgtEJ1jt+xaYZFj7merhvDmc39e+d6+wn3P8PLmJROaofKkTu/rFATidlDu3sPHAavTJbo1/j66JfxmQ98pshvLt+Th54dh/tVJ5MMDvweAR49bBUx3cFoQWaE5g2terA9x8Rpj7HkxMVqf2/g+AVwO7fMYZ1f4sIokI9HFMNNfJ3+HDGZuQ8AIA3K4Dp39DfNkgvB8bjDfH1MR7sQH4NCUCPTN/RO6G2Th67pDUFP4b1+MBnAxuQVkd4PcCWvXXqwHcK3Wqfa18fy8w13lB6g3zdfL15mdVkU3VvpfE" alt="Logo" class="w-9 h-9 object-cover" style="border-radius:4px;">
        <div>
            <h1 class="text-sm font-black tracking-tight" style="color:var(--text);">CargoMax</h1>
            <p class="text-[10px] font-medium" style="color:var(--muted);">装柜计算器</p>
        </div>
    </div>
    <div class="ml-8 flex rounded-xl p-1 gap-1" style="background:rgba(0,0,0,0.04);">
        <button id="tabContainer" class="tab-btn active">装柜计算</button>
        <button id="tabRoll" class="tab-btn">卷径计算</button>
        <button id="tabBag" class="tab-btn">包装袋装箱</button>
    </div>
    <span id="headerStatus" class="ml-auto text-xs font-medium mr-6" style="color:var(--muted);">配置柜型与货物</span>
    <span class="shrink-0 flex items-center gap-2 px-4 py-1.5 rounded-full text-xs font-semibold" style="background:rgba(0,0,0,0.03);color:var(--muted);border:1px solid var(--border);">
        <img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAARoAAAEaCAYAAADOs5i6AAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAAJcEhZcwAADsMAAA7DAcdvqGQAAP+lSURBVHhe7J11eFVn1sXPtbi7C8GhuAV3qCL1UqwCVNBi8QTaTr2dCnU3iruEJDfuglPDtYYnSDvz+579nnuBBujMdKYz/Uj+WM9NQkhujqyzZe21tXXHvmbxnop61DXsrWT9Dzu4/bEH0TQNH03j9eZtORfbl+oOHTnftgs/t+nCyQ6dONM2ljOxA3mrRRt8NQ1NM6n/02lgTzJ3bmTFnkoW7iln4T79Zy+p/bvqUeeh1RNNHYWNaO6YfinRtOFcbD+daNp04e+tunC6vU401d0G8UzDxrgK0RjNaJoBt0AvPrGuYsPBrepnLrKRTD3R1KM26ommjmHJ3kod+6pI/+krbpt2vyIaiVTeaN6Gs136Ut2xEz+3ieXv13VWRHO6XSzHegwkOTIaJyEaiwMGzYhm1Jj6ZBLWg9tZZv/59URTjyugnmjqGC4lmvU/fsnQyWMuRDRvtmhrI5qOKm36W6vOnOjQiRMdY/muR39mBIfgrGkYLA44GS3q/7Xp2Zm1X5ezak8VS/dUKNQTTT1qo55o6hjsRLN0XxXrftjBTQ+PuEA0b7VsdyF1Ote6E+dbd+anTp34qXMsB3r0Y7Kfn4poLM6ueDm5YTBoOPq48faGxaw/vK2eaOpxVdQTTR2FkM3a77Zx00P3KKLx1zTeadWBM7H9ON2hA2fbdKambUdOdGzP6Y6d2ddrMKMDAjFqGqGOznT2DsPLILUajfFPJZH/3bes2lXJot1lLLIVhetRDzvqiaaOwk40t4zXiSbARjQ1sX051aEDNe26UN2uA9Xt2/Jz+87s6nU9Q/yD1Pe2cnRmYrNYGpnc1eexd9yMdec2MnZuYuHeMr7YV37Z76tH3UY90dRRXIhoxt2tyCJQ03i3VccLRHOmbRdq2upEc759Z77uMZDrvXz1uoyjKy/0uoVuzvrn3o3CWVyYjXXXVhbvK2fB/nqiqcevUU80dRR2ornxwbsUWQRpGu+17vQrojnbugM17dtyrkNnvuwxkIGe3hiEaBxc+GLQ7YwJjMRRdaFMPPXumxQd+IZl+yv5Ym/ZZb+vHnUb9URTR2EnmhseuFMRTYhKnfSI5qSNaM637sCZdm0527Ez23oNpL+Xt/re9g6ubOg/lKcbNVf/T742ZvJkivZ9w9K95SzYV0809fg16ommjuIC0TyoE42kTvYajZ1ofm7dgbPt2nKmY2c29+pPb08v9b0dHdwo6jGYVZ27c52NaDr07E3uN1tZvk8UwqWX/b561G3UE00dhRDN6iNbGXzfbReKwe+11iOaEzai+aVVB861bcuZTl2o7NmPnh4eevHX0ZOqLv3Y2G8QA91csWgaHgHBfJ69nrWHN9cTTT0uQz3R1AHYdS2L9upjAvLxsr2VrDu0lf73DlXkEappfNiuE6e69aamna1GIy3u9m2p6dyRiq596OGiE01nV3c2d+rBdwNuYFpkhD6WoFmIe+YZso7u4Iv9JZe9h3rUbdQTzTUOIRkR0QnJyNCjGnzcW6EGITMPbKX/nTcr8ojWND7p0J4TPXrwS5v2nGkTy6l2XTnZsQ1nOrenslMfujt46mmShzObu3TlTI/+vNuypdLgyOzT0LtHseHwRr44VHzZ+6hH3UY90VzjuCrR7K1SRNPvzpsuEM2nHS8nmlMd21DTuT3lnfvQzcEW0bg7s6Vbd2q69mZ1bCxNLPo0d5Pr2rHiq3yWHKlvb9fj16gnmmsc/4ho+t5xoyKJBprGZx07cPwSojltI5rqLu0p7dybrg66QK+7uwtbunblTKeuVPbpzSAfD8yahrunL+9mLmT195suex/1qNuoJ5prHL9FNBv2b6Hn8MGKPBobDMzv" alt="avatar" class="w-7 h-7 rounded-full object-cover">
        制作人：CURRY
    </span>
</header>'''

html = html[:header_start] + new_header + html[header_end:]

# Add Hero section
hero = '''
<!-- Hero区 -->
<section id="heroSection" class="py-8 px-6 border-b" style="border-color:var(--border);background:var(--panel);">
    <div class="max-w-4xl">
        <h1 class="text-3xl md:text-4xl font-black tracking-tight mb-1" style="color:var(--text);">装柜计算器</h1>
        <p class="text-base font-medium mb-1" style="color:var(--muted);">Container Loading Calculator</p>
        <p class="text-sm max-w-xl mb-4" style="color:var(--muted);">输入货物尺寸、数量与重量，自动生成装载结果、空间利用率与 3D 装柜预览。</p>
    </div>
    <div class="marquee-wrap">
        <div class="marquee-inner">
            <span>LOAD ·</span><span>PREVIEW ·</span><span>OPTIMIZE ·</span><span>CALCULATE ·</span><span>WEIGHT ·</span><span>CBM ·</span>
            <span>LOAD ·</span><span>PREVIEW ·</span><span>OPTIMIZE ·</span><span>CALCULATE ·</span><span>WEIGHT ·</span><span>CBM ·</span>
        </div>
    </div>
</section>
'''

after_header = html.find('</header>') + len('</header>')
html = html[:after_header] + '\n' + hero + html[after_header:]

# Hero show/hide with tabs
html = html.replace(
    "document.getElementById('containerPage').classList.remove('hidden');",
    "document.getElementById('containerPage').classList.remove('hidden');\n    document.getElementById('heroSection').style.display = '';"
)
html = html.replace(
    "document.getElementById('containerPage').classList.add('hidden');",
    "document.getElementById('containerPage').classList.add('hidden');\n    document.getElementById('heroSection').style.display = 'none';"
)

# JS: container/pallet button templates
html = html.replace(
    "class=\"container-btn p-2 rounded-lg border text-center text-xs transition ${isActive ? 'active' : 'border-slate-200 hover:border-blue-300'}\"",
    "class=\"container-btn p-2 rounded-xl border text-center text-xs transition ${isActive ? 'active' : ''}\" style=\"border-color:var(--border);\""
)
html = html.replace(
    '<div class="font-bold text-slate-700">${c.name}</div><div class="text-[10px] text-slate-400">${c.alias}</div>',
    '<div class="font-bold" style="color:var(--text);">${c.name}</div><div style="color:var(--muted);font-size:10px;">${c.alias}</div>'
)
html = html.replace(
    "class=\"pallet-btn p-2 rounded-lg border text-center text-xs transition ${isActive ? 'active' : 'border-slate-200 hover:border-blue-300'}\"",
    "class=\"pallet-btn p-2 rounded-xl border text-center text-xs transition ${isActive ? 'active' : ''}\" style=\"border-color:var(--border);\""
)
html = html.replace(
    '<div class="font-bold text-slate-700">${p.name}</div><div class="text-[10px] text-slate-400">${p.spec}</div>',
    '<div class="font-bold" style="color:var(--text);">${p.name}</div><div style="color:var(--muted);font-size:10px;">${p.spec}</div>'
)

# JS: cargo item template
html = html.replace(
    'class="cargo-row" data-cargo-id="${item.id}"',
    'class="cargo-row fade-up" data-cargo-id="${item.id}"'
)

# JS: result summary cards
html = html.replace(
    '`<div class="result-card"><div class="text-2xl font-bold text-blue-700">${totalBoxes}</div><div class="text-[10px] text-slate-500">总箱数</div></div>`',
    '`<div class="result-card"><div class="stat-num">${totalBoxes}</div><div class="stat-label">TOTAL BOXES</div></div>`'
)
html = html.replace(
    '`<div class="result-card green"><div class="text-2xl font-bold text-emerald-700">${totalWeight.toLocaleString()}</div><div class="text-[10px] text-slate-500">总重量 (kg)</div></div>`',
    '`<div class="result-card"><div class="stat-num">${totalWeight.toLocaleString()}</div><div class="stat-label">TOTAL WEIGHT (KG)</div></div>`'
)
html = html.replace(
    '`<div class="result-card"><div class="text-2xl font-bold text-blue-700">${utilRate}%</div><div class="text-[10px] text-slate-500">空间利用率</div></div>`',
    '`<div class="result-card"><div class="stat-num">${utilRate}%</div><div class="stat-label">SPACE USED</div></div>`'
)

# JS: suggest item template
html = html.replace(
    '`<div class="suggest-item" data-box-l="${s.l}" data-box-w="${s.w}" data-box-h="${s.h}"><span class="text-slate-600">${s.l}×${s.w}×${s.h} mm</span><span class="text-slate-400">${s.note}</span></div>`',
    '`<div class="suggest-item" data-box-l="${s.l}" data-box-w="${s.w}" data-box-h="${s.h}"><span style="color:var(--text);">${s.l}×${s.w}×${s.h} mm</span><span style="color:var(--muted);">${s.note}</span></div>`'
)

# JS: page titles
html = html.replace(
    "document.getElementById('pageTitle').textContent = '装柜计算器';",
    "document.getElementById('pageTitle').textContent = 'CargoMax';"
)
html = html.replace(
    "document.getElementById('pageSubtitle').textContent = '3D 装载方案预览';",
    "document.getElementById('pageSubtitle').textContent = '装柜计算器';"
)
html = html.replace(
    "document.getElementById('pageTitle').textContent = '卷径计算器';",
    "document.getElementById('pageTitle').textContent = 'CargoMax';"
)
html = html.replace(
    "document.getElementById('pageSubtitle').textContent = '卷径 & 箱规计算';",
    "document.getElementById('pageSubtitle').textContent = '卷径计算';"
)
html = html.replace(
    "document.getElementById('pageTitle').textContent = '包装袋装箱';",
    "document.getElementById('pageTitle').textContent = 'CargoMax';"
)
html = html.replace(
    "document.getElementById('pageSubtitle').textContent = '装箱数预估';",
    "document.getElementById('pageSubtitle').textContent = '包装袋装箱';"
)

# JS: header status color
html = html.replace(
    "document.getElementById('headerStatus').textContent = '✓ 计算完成';",
    "document.getElementById('headerStatus').textContent = '✓ 计算完成'; document.getElementById('headerStatus').style.color = 'var(--text)';"
)

# JS: bag result classes
html = html.replace(
    "document.getElementById('bagResTotal').className = 'text-2xl font-bold text-blue-700';",
    "document.getElementById('bagResTotal').className = 'stat-num';"
)
html = html.replace(
    "document.getElementById('bagResUtil').className = 'text-2xl font-bold text-emerald-700';",
    "document.getElementById('bagResUtil').className = 'stat-num';"
)

# JS: roll result colors
html = html.replace(
    "class='text-blue-700 font-bold'",
    "class='font-bold' style='color:var(--text);'"
)
html = html.replace(
    "class='text-emerald-700 font-bold'",
    "class='font-bold' style='color:var(--text);'"
)

# Canvas info
html = html.replace(
    '<span id="canvasInfo">—</span>',
    '<span id="canvasInfo" style="color:rgba(255,255,255,0.3);">—</span>'
)

# Flex between items
html = html.replace(
    'class="flex justify-between items-center mb-2"',
    'class="flex justify-between items-center mb-3"'
)
html = html.replace(
    'class="flex items-center justify-between mb-2"',
    'class="flex items-center justify-between mb-3"'
)

with open(r'd:\subject.1\one\装柜计算器.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Done! All replacements applied.")
