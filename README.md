# DevFlow AI 功能测试仓库

这个仓库用于验证 DevFlow AI 的核心能力，包含故意保留的缺陷，便于测试 Issue 分析、PR 审查、CI 排障和代码检索。

## 目录结构

- `src/calculator.py`：简易计算器模块（含已知缺陷）
- `tests/test_calculator.py`：单元测试（部分用例会失败）
- `.github/workflows/ci.yml`：GitHub Actions 测试流水线

## 已知问题

1. `divide()` 在除数为 0 时直接抛出 `ZeroDivisionError`，没有给出友好提示。
2. `average()` 对空列表求平均会抛出 `ZeroDivisionError`。
3. `fibonacci()` 对负数输入没有校验。

## 本地运行

```bash
python -m pytest tests -q
```
