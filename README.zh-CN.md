# Unicode Inspector

[English](README.md) · [MIT 许可证](LICENSE) · [版本记录](CHANGELOG.md)

逐个检查 Unicode 码位，显示字符名称、类别、控制字符、组合字符及四种标准化形式。

![终端输出示意图](docs/demo.svg)

## 安装

需要 Python 3.9 或更高版本，无第三方运行时依赖。

```sh
git clone https://github.com/lihefanqh-collab/unicode-inspector.git
cd unicode-inspector
python -m pip install .
```

也可在虚拟环境中使用：

```sh
python -m pip install "git+https://github.com/lihefanqh-collab/unicode-inspector.git"
```

目前尚未发布至 PyPI。

## 使用

```sh
unicode-inspector "６⑦"
unicode-inspector --file sample.txt --json
```

无需安装也可运行 `python unicode_inspector.py --help`。

## 测试

```sh
python -m unittest discover -v
```

NFKC 可以识别兼容形式，但不能保证检测所有视觉相似字符。

## 贡献

欢迎提交问题和改进建议。如能节省你的时间，欢迎 Star。

## 许可证

[MIT](LICENSE)。

## 0.2.0 新功能

`--only-flagged` 仅显示带标记的字符，保留原始位置和总长度；文件读取保留 CRLF 换行。`--version` 显示版本号。
