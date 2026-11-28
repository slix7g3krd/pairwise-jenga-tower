# pairwise-jenga-tower

## 领域

游戏、图形与多媒体

## 主题

叠叠乐的抽块接触与命令定序

## 说明

抽块按固定物理子步提交、块间接触按多点流形、材质配置按代际切换。

初始状态下 `game/jenga.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
