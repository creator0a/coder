"""
快速排序算法实现 (Quicksort Algorithm Implementation)

快速排序是一种高效的分治排序算法。
- 时间复杂度: 平均 O(n log n), 最坏 O(n²)
- 空间复杂度: O(log n) 递归栈空间
- 不稳定排序
"""


def quicksort(arr, pivot_strategy='middle'):
    """
    快速排序主函数 - 返回新列表版本
    
    Args:
        arr: 待排序的列表
        pivot_strategy: pivot选择策略 ('first', 'last', 'middle', 'median_of_three')
    
    Returns:
        排序后的新列表
    """
    # 边界情况：空列表或单元素列表
    if len(arr) <= 1:
        return arr.copy() if arr else []
    
    # 选择pivot
    pivot_index = _select_pivot(arr, pivot_strategy)
    pivot = arr[pivot_index]
    
    # 分区：将元素分为小于、等于和大于pivot的三部分
    left = []
    middle = []
    right = []
    
    for element in arr:
        if element < pivot:
            left.append(element)
        elif element == pivot:
            middle.append(element)
        else:
            right.append(element)
    
    # 递归排序并合并
    return quicksort(left, pivot_strategy) + middle + quicksort(right, pivot_strategy)


def quicksort_inplace(arr, low=0, high=None, pivot_strategy='last'):
    """
    快速排序 - 就地排序版本
    
    Args:
        arr: 待排序的列表（会被直接修改）
        low: 排序范围的起始索引
        high: 排序范围的结束索引
        pivot_strategy: pivot选择策略 ('first', 'last', 'middle')
    
    Returns:
        None (直接修改原列表)
    """
    if high is None:
        high = len(arr) - 1
    
    # 边界条件
    if low < high:
        # 分区并获取pivot的最终位置
        pivot_index = _partition(arr, low, high, pivot_strategy)
        
        # 递归排序pivot左右两侧
        quicksort_inplace(arr, low, pivot_index - 1, pivot_strategy)
        quicksort_inplace(arr, pivot_index + 1, high, pivot_strategy)


def _partition(arr, low, high, pivot_strategy='last'):
    """
    分区函数 - 将数组分为两部分
    
    Args:
        arr: 数组
        low: 起始索引
        high: 结束索引
        pivot_strategy: pivot选择策略
    
    Returns:
        pivot的最终位置索引
    """
    # 选择pivot并移动到末尾
    if pivot_strategy == 'first':
        pivot_idx = low
    elif pivot_strategy == 'middle':
        pivot_idx = (low + high) // 2
    else:  # 'last'
        pivot_idx = high
    
    # 将pivot移到末尾
    arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
    pivot = arr[high]
    
    # 分区过程
    i = low - 1  # 小于pivot的区域的最后一个元素索引
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    # 将pivot放到正确位置
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    
    return i + 1


def _select_pivot(arr, strategy='middle'):
    """
    选择pivot的策略
    
    Args:
        arr: 数组
        strategy: 选择策略
    
    Returns:
        pivot的索引
    """
    length = len(arr)
    
    if strategy == 'first':
        return 0
    elif strategy == 'last':
        return length - 1
    elif strategy == 'median_of_three':
        # 取首、中、尾三个元素的中位数
        first, middle, last = 0, length // 2, length - 1
        candidates = [
            (arr[first], first),
            (arr[middle], middle),
            (arr[last], last)
        ]
        candidates.sort()
        return candidates[1][1]  # 返回中位数的索引
    else:  # 'middle'
        return length // 2


def quicksort_with_stats(arr, pivot_strategy='middle'):
    """
    带统计信息的快速排序
    
    Args:
        arr: 待排序的列表
        pivot_strategy: pivot选择策略
    
    Returns:
        (排序后的列表, 比较次数, 递归深度)
    """
    stats = {'comparisons': 0, 'max_depth': 0}
    
    def _quicksort_recursive(arr, depth=0):
        stats['max_depth'] = max(stats['max_depth'], depth)
        
        if len(arr) <= 1:
            return arr.copy() if arr else []
        
        pivot_index = _select_pivot(arr, pivot_strategy)
        pivot = arr[pivot_index]
        
        left = []
        middle = []
        right = []
        
        for element in arr:
            stats['comparisons'] += 1
            if element < pivot:
                left.append(element)
            elif element == pivot:
                middle.append(element)
            else:
                right.append(element)
        
        return (_quicksort_recursive(left, depth + 1) + 
                middle + 
                _quicksort_recursive(right, depth + 1))
    
    sorted_arr = _quicksort_recursive(arr)
    return sorted_arr, stats['comparisons'], stats['max_depth']


if __name__ == '__main__':
    # 简单演示
    print("=== 快速排序演示 ===\n")
    
    test_arrays = [
        [3, 6, 8, 10, 1, 2, 1],
        [5, 2, 9, 1, 5, 6],
        [],
        [1],
        [3, 3, 3, 3],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    ]
    
    for arr in test_arrays:
        print(f"原始数组: {arr}")
        print(f"排序结果: {quicksort(arr)}")
        
        # 就地排序演示
        arr_copy = arr.copy()
        quicksort_inplace(arr_copy)
        print(f"就地排序: {arr_copy}")
        print()
    
    # 不同pivot策略比较
    print("\n=== 不同Pivot策略比较 ===")
    test_arr = [5, 2, 9, 1, 5, 6, 3, 8, 4, 7]
    strategies = ['first', 'last', 'middle', 'median_of_three']
    
    print(f"测试数组: {test_arr}\n")
    for strategy in strategies:
        sorted_arr, comparisons, depth = quicksort_with_stats(test_arr, strategy)
        print(f"策略: {strategy:20} | 比较次数: {comparisons:3} | 递归深度: {depth}")
