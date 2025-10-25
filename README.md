# 快速排序算法实现 (Quicksort Algorithm)

Python实现的完整快速排序算法，包含多种变体和优化策略。

## 功能特性

- ✅ 标准快速排序（返回新列表）
- ✅ 就地快速排序（直接修改原列表）
- ✅ 多种pivot选择策略
- ✅ 性能统计功能
- ✅ 完整的单元测试
- ✅ 边界情况处理

## 文件说明

- `quicksort.py` - 快速排序的主要实现
- `test_quicksort.py` - 完整的单元测试套件

## 使用方法

### 基本使用

```python
from quicksort import quicksort, quicksort_inplace

# 返回新列表的版本
arr = [3, 6, 8, 10, 1, 2, 1]
sorted_arr = quicksort(arr)
print(sorted_arr)  # [1, 1, 2, 3, 6, 8, 10]

# 就地排序版本
arr = [3, 6, 8, 10, 1, 2, 1]
quicksort_inplace(arr)
print(arr)  # [1, 1, 2, 3, 6, 8, 10]
```

### 不同的Pivot选择策略

```python
# 支持的策略: 'first', 'last', 'middle', 'median_of_three'

# 使用首元素作为pivot
sorted_arr = quicksort(arr, pivot_strategy='first')

# 使用尾元素作为pivot
sorted_arr = quicksort(arr, pivot_strategy='last')

# 使用中间元素作为pivot
sorted_arr = quicksort(arr, pivot_strategy='middle')

# 使用三数取中法
sorted_arr = quicksort(arr, pivot_strategy='median_of_three')
```

### 性能统计

```python
from quicksort import quicksort_with_stats

arr = [5, 2, 9, 1, 5, 6]
sorted_arr, comparisons, depth = quicksort_with_stats(arr, 'median_of_three')

print(f"排序结果: {sorted_arr}")
print(f"比较次数: {comparisons}")
print(f"递归深度: {depth}")
```

## 运行测试

```bash
# 运行所有测试
python test_quicksort.py

# 或使用unittest
python -m unittest test_quicksort -v

# 运行特定测试类
python -m unittest test_quicksort.TestQuicksort -v
```

## 算法复杂度

### 时间复杂度
- **最佳情况**: O(n log n) - pivot每次都将数组分成两个相等的部分
- **平均情况**: O(n log n) - 随机数据分布
- **最坏情况**: O(n²) - 每次pivot都是最小或最大元素（如已排序数组使用首/尾元素作为pivot）

### 空间复杂度
- **就地排序版本**: O(log n) - 递归栈空间
- **新列表版本**: O(n) - 需要额外的列表空间

### 稳定性
快速排序是**不稳定**的排序算法（相同元素的相对顺序可能改变）

## Pivot选择策略

### 1. 首元素 (first)
- 简单直接
- 对已排序数据性能最差

### 2. 尾元素 (last)
- 最常用的实现方式
- 对已排序数据性能最差

### 3. 中间元素 (middle)
- 对部分有序数据有更好的表现
- 实现简单

### 4. 三数取中法 (median_of_three)
- 取首、中、尾三个元素的中位数
- 对已排序和逆序数据有更好的性能
- 能有效避免最坏情况

## 算法原理

快速排序使用分治策略：

1. **选择pivot**: 从数组中选择一个元素作为基准
2. **分区**: 将数组分为三部分
   - 小于pivot的元素
   - 等于pivot的元素
   - 大于pivot的元素
3. **递归**: 对小于和大于pivot的部分递归排序
4. **合并**: 连接三部分得到最终结果

## 测试覆盖

测试套件包含以下测试：

- ✅ 空列表和单元素列表
- ✅ 已排序和逆序列表
- ✅ 包含重复元素的列表
- ✅ 负数和浮点数
- ✅ 大规模数据集（1000+元素）
- ✅ 所有pivot策略
- ✅ 边界情况
- ✅ 性能特征验证

## 示例输出

```bash
$ python quicksort.py
=== 快速排序演示 ===

原始数组: [3, 6, 8, 10, 1, 2, 1]
排序结果: [1, 1, 2, 3, 6, 8, 10]
就地排序: [1, 1, 2, 3, 6, 8, 10]

原始数组: [5, 2, 9, 1, 5, 6]
排序结果: [1, 2, 5, 5, 6, 9]
就地排序: [1, 2, 5, 5, 6, 9]

=== 不同Pivot策略比较 ===
测试数组: [5, 2, 9, 1, 5, 6, 3, 8, 4, 7]

策略: first                | 比较次数:  10 | 递归深度: 4
策略: last                 | 比较次数:  10 | 递归深度: 4
策略: middle               | 比较次数:  10 | 递归深度: 3
策略: median_of_three      | 比较次数:  10 | 递归深度: 3
```

## 适用场景

快速排序适合：
- ✅ 大规模数据排序
- ✅ 随机分布的数据
- ✅ 内存受限的环境（使用就地排序版本）
- ✅ 平均性能要求高的场景

快速排序不适合：
- ❌ 需要稳定排序的场景
- ❌ 已知数据接近有序且无法使用优化策略
- ❌ 最坏情况时间复杂度必须保证的场景

## 许可证

MIT License
