"""
快速排序算法的测试用例
"""

import unittest
import random
from quicksort import quicksort, quicksort_inplace, quicksort_with_stats


class TestQuicksort(unittest.TestCase):
    """测试快速排序实现"""
    
    def test_empty_list(self):
        """测试空列表"""
        self.assertEqual(quicksort([]), [])
        
        arr = []
        quicksort_inplace(arr)
        self.assertEqual(arr, [])
    
    def test_single_element(self):
        """测试单元素列表"""
        self.assertEqual(quicksort([1]), [1])
        
        arr = [42]
        quicksort_inplace(arr)
        self.assertEqual(arr, [42])
    
    def test_two_elements(self):
        """测试两个元素"""
        self.assertEqual(quicksort([2, 1]), [1, 2])
        self.assertEqual(quicksort([1, 2]), [1, 2])
        
        arr = [5, 3]
        quicksort_inplace(arr)
        self.assertEqual(arr, [3, 5])
    
    def test_sorted_list(self):
        """测试已排序列表"""
        sorted_list = [1, 2, 3, 4, 5]
        self.assertEqual(quicksort(sorted_list), sorted_list)
        
        arr = sorted_list.copy()
        quicksort_inplace(arr)
        self.assertEqual(arr, sorted_list)
    
    def test_reverse_sorted_list(self):
        """测试逆序列表"""
        reversed_list = [5, 4, 3, 2, 1]
        expected = [1, 2, 3, 4, 5]
        self.assertEqual(quicksort(reversed_list), expected)
        
        arr = reversed_list.copy()
        quicksort_inplace(arr)
        self.assertEqual(arr, expected)
    
    def test_duplicates(self):
        """测试包含重复元素"""
        arr = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
        expected = [1, 1, 2, 3, 3, 4, 5, 5, 6, 9]
        self.assertEqual(quicksort(arr), expected)
        
        arr_copy = arr.copy()
        quicksort_inplace(arr_copy)
        self.assertEqual(arr_copy, expected)
    
    def test_all_same_elements(self):
        """测试所有元素相同"""
        arr = [5, 5, 5, 5, 5]
        self.assertEqual(quicksort(arr), arr)
        
        arr_copy = arr.copy()
        quicksort_inplace(arr_copy)
        self.assertEqual(arr_copy, arr)
    
    def test_negative_numbers(self):
        """测试负数"""
        arr = [3, -1, 4, -5, 2, 0, -3]
        expected = [-5, -3, -1, 0, 2, 3, 4]
        self.assertEqual(quicksort(arr), expected)
        
        arr_copy = arr.copy()
        quicksort_inplace(arr_copy)
        self.assertEqual(arr_copy, expected)
    
    def test_large_numbers(self):
        """测试大数"""
        arr = [1000000, 999999, 1000001, 5, 1000000]
        expected = [5, 999999, 1000000, 1000000, 1000001]
        self.assertEqual(quicksort(arr), expected)
    
    def test_float_numbers(self):
        """测试浮点数"""
        arr = [3.14, 2.71, 1.41, 1.73]
        expected = [1.41, 1.73, 2.71, 3.14]
        self.assertEqual(quicksort(arr), expected)
    
    def test_random_list(self):
        """测试随机列表"""
        random.seed(42)
        arr = [random.randint(1, 100) for _ in range(50)]
        expected = sorted(arr)
        self.assertEqual(quicksort(arr), expected)
        
        arr_copy = arr.copy()
        quicksort_inplace(arr_copy)
        self.assertEqual(arr_copy, expected)
    
    def test_large_list(self):
        """测试大列表"""
        random.seed(123)
        arr = [random.randint(1, 1000) for _ in range(1000)]
        expected = sorted(arr)
        self.assertEqual(quicksort(arr), expected)
        
        arr_copy = arr.copy()
        quicksort_inplace(arr_copy)
        self.assertEqual(arr_copy, expected)
    
    def test_different_pivot_strategies(self):
        """测试不同的pivot选择策略"""
        arr = [3, 6, 8, 10, 1, 2, 1]
        expected = [1, 1, 2, 3, 6, 8, 10]
        
        strategies = ['first', 'last', 'middle', 'median_of_three']
        for strategy in strategies:
            with self.subTest(strategy=strategy):
                result = quicksort(arr, pivot_strategy=strategy)
                self.assertEqual(result, expected, 
                               f"Failed for strategy: {strategy}")
    
    def test_inplace_pivot_strategies(self):
        """测试就地排序的不同pivot策略"""
        strategies = ['first', 'last', 'middle']
        for strategy in strategies:
            with self.subTest(strategy=strategy):
                arr = [5, 2, 9, 1, 5, 6]
                expected = [1, 2, 5, 5, 6, 9]
                quicksort_inplace(arr, pivot_strategy=strategy)
                self.assertEqual(arr, expected,
                               f"Failed for inplace strategy: {strategy}")
    
    def test_original_list_unchanged(self):
        """测试原列表未被修改（非就地版本）"""
        original = [3, 1, 4, 1, 5]
        arr = original.copy()
        result = quicksort(arr)
        self.assertEqual(arr, original, "Original list should not be modified")
        self.assertNotEqual(result, original, "Result should be sorted")
    
    def test_with_stats(self):
        """测试带统计信息的版本"""
        arr = [5, 2, 9, 1, 5, 6]
        sorted_arr, comparisons, depth = quicksort_with_stats(arr)
        
        self.assertEqual(sorted_arr, [1, 2, 5, 5, 6, 9])
        self.assertGreater(comparisons, 0, "Should have some comparisons")
        self.assertGreater(depth, 0, "Should have some recursion depth")
    
    def test_strings(self):
        """测试字符串排序"""
        arr = ['banana', 'apple', 'cherry', 'date']
        expected = ['apple', 'banana', 'cherry', 'date']
        self.assertEqual(quicksort(arr), expected)


class TestQuicksortPerformance(unittest.TestCase):
    """测试快速排序性能特征"""
    
    def test_best_case_complexity(self):
        """测试最佳情况（随机数据）"""
        random.seed(42)
        arr = [random.randint(1, 100) for _ in range(100)]
        
        sorted_arr, comparisons, depth = quicksort_with_stats(arr, 'median_of_three')
        
        # 最佳情况下递归深度应该接近 log2(n)
        import math
        expected_depth = math.ceil(math.log2(len(arr)))
        self.assertLessEqual(depth, expected_depth * 2,
                           "Depth should be reasonable for best case")
    
    def test_worst_case_mitigation(self):
        """测试最坏情况的缓解（使用median_of_three）"""
        # 已排序的数组对某些pivot策略是最坏情况
        sorted_arr = list(range(50))
        
        _, comparisons_first, depth_first = quicksort_with_stats(
            sorted_arr, 'first')
        _, comparisons_median, depth_median = quicksort_with_stats(
            sorted_arr, 'median_of_three')
        
        # median_of_three应该比first策略在已排序数组上表现更好
        self.assertLess(depth_median, depth_first,
                       "median_of_three should have better depth on sorted data")


class TestQuicksortEdgeCases(unittest.TestCase):
    """测试边界情况"""
    
    def test_two_elements_reversed(self):
        """测试两个逆序元素"""
        self.assertEqual(quicksort([2, 1]), [1, 2])
    
    def test_alternating_pattern(self):
        """测试交替模式"""
        arr = [1, 100, 2, 99, 3, 98, 4, 97]
        expected = [1, 2, 3, 4, 97, 98, 99, 100]
        self.assertEqual(quicksort(arr), expected)
    
    def test_many_duplicates(self):
        """测试大量重复元素"""
        arr = [1] * 50 + [2] * 50 + [3] * 50
        random.shuffle(arr)
        expected = [1] * 50 + [2] * 50 + [3] * 50
        self.assertEqual(quicksort(arr), expected)


if __name__ == '__main__':
    # 运行所有测试
    unittest.main(verbosity=2)
