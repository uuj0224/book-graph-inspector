# 儿童图书分类数据的图结构检查工具

`test.py` 读取 `Children.pt` 中的第一张 DGL 图，打印图摘要，并检查节点特征字段 `feat`。如果存在该字段，脚本会显示特征张量的形状。

## 安装

在项目根目录打开 PowerShell，使用 uv 创建独立的 Python 3.11 环境，并安装依赖。若已通过 Python 启动器安装了 3.11，也可以用 `py -3.11 -m venv .venv-graph` 执行第一步。

```powershell
uv venv --seed --python 3.11 .venv-graph
.\.venv-graph\Scripts\python.exe -m pip install -r requirements.txt
```

## 使用

将自己的 `Children.pt` 放在项目根目录，然后运行：

```powershell
.\.venv-graph\Scripts\python.exe test.py
```

也可以指定其他图文件的路径：

```powershell
.\.venv-graph\Scripts\python.exe test.py "D:\data\Children.pt"
```

输入文件须采用 DGL 图序列化格式。在 Windows 上，图文件名建议使用英文；所在目录可以包含中文。仓库仅包含代码和运行说明。运行此脚本只需要图文件，无需配套的 CSV 和说明表。
