#!/usr/bin/env python3
"""
Test cases for a.py - LC0034 Find First and Last Position of Element in Sorted Array

Test coverage:
- Basic functionality with target found
- Target not found in array
- Edge cases (empty array, single element, target at boundaries)
- Arrays with duplicate elements
- Performance with large arrays
"""

import unittest
from typing import List
import sys
import os

# Add the current directory to Python path to import the solution
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the Solution class from a.py
from a import Solution


class TestSearchRange(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_target_found_multiple_occurrences(self):
        """Test when target appears multiple times in the array."""
        nums = [5, 7, 7, 8, 8, 10]
        target = 8
        expected = [3, 4]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_target_found_single_occurrence(self):
        """Test when target appears only once in the array."""
        nums = [5, 7, 7, 8, 8, 10]
        target = 10
        expected = [5, 5]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_target_not_found(self):
        """Test when target is not present in the array."""
        nums = [5, 7, 7, 8, 8, 10]
        target = 6
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_empty_array(self):
        """Test with an empty array."""
        nums = []
        target = 0
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_single_element_found(self):
        """Test with single element array where target is found."""
        nums = [1]
        target = 1
        expected = [0, 0]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_single_element_not_found(self):
        """Test with single element array where target is not found."""
        nums = [1]
        target = 2
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_target_at_beginning(self):
        """Test when target is at the beginning of the array."""
        nums = [1, 1, 1, 2, 3, 4, 5]
        target = 1
        expected = [0, 2]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_target_at_end(self):
        """Test when target is at the end of the array."""
        nums = [1, 2, 3, 4, 5, 5, 5]
        target = 5
        expected = [4, 6]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_all_elements_same(self):
        """Test when all elements in the array are the same as target."""
        nums = [2, 2, 2, 2, 2]
        target = 2
        expected = [0, 4]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_target_smaller_than_all_elements(self):
        """Test when target is smaller than all elements in the array."""
        nums = [5, 7, 7, 8, 8, 10]
        target = 1
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_target_larger_than_all_elements(self):
        """Test when target is larger than all elements in the array."""
        nums = [5, 7, 7, 8, 8, 10]
        target = 15
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_leetcode_example_1(self):
        """Test with LeetCode Example 1."""
        nums = [5, 7, 7, 8, 8, 10]
        target = 8
        expected = [3, 4]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_leetcode_example_2(self):
        """Test with LeetCode Example 2."""
        nums = [5, 7, 7, 8, 8, 10]
        target = 6
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_leetcode_example_3(self):
        """Test with LeetCode Example 3."""
        nums = []
        target = 0
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_large_array_performance(self):
        """Test with a large array to verify O(log n) performance."""
        # Create a large sorted array with duplicates
        nums = []
        for i in range(0, 10000, 2):  # Even numbers from 0 to 19998
            nums.extend([i] * 5)  # Each number appears 5 times
        
        target = 1000
        expected = [2500, 2504]  # 1000 appears at indices 2500-2504
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_two_elements_both_target(self):
        """Test with two elements, both are target."""
        nums = [3, 3]
        target = 3
        expected = [0, 1]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_two_elements_target_first(self):
        """Test with two elements, target is first."""
        nums = [3, 4]
        target = 3
        expected = [0, 0]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_two_elements_target_second(self):
        """Test with two elements, target is second."""
        nums = [3, 4]
        target = 4
        expected = [1, 1]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)


class TestEdgeCases(unittest.TestCase):
    """Additional edge case tests."""
    
    def setUp(self):
        self.solution = Solution()
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        nums = [-5, -3, -3, -1, 0, 2, 2, 2, 4]
        target = -3
        expected = [1, 2]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        nums = [-10, -5, -1, 0, 3, 3, 3, 7, 9]
        target = 3
        expected = [4, 6]
        result = self.solution.searchRange(nums, target)
        self.assertEqual(result, expected)


def run_performance_test():
    """Manual performance test to verify O(log n) complexity."""
    import time
    
    solution = Solution()
    
    # Test with different array sizes
    sizes = [1000, 10000, 100000, 1000000]
    
    print("\nPerformance Test Results:")
    print("Array Size\tTime (seconds)")
    print("-" * 30)
    
    for size in sizes:
        # Create sorted array with duplicates
        nums = []
        for i in range(0, size // 10):
            nums.extend([i] * 10)
        
        target = size // 20  # Target in the middle
        
        start_time = time.time()
        result = solution.searchRange(nums, target)
        end_time = time.time()
        
        print(f"{len(nums):<10}\t{end_time - start_time:.6f}")


if __name__ == "__main__":
    # Run unit tests
    print("Running unit tests...")
    unittest.main(argv=[''], verbosity=2, exit=False)
    
    # Run performance test
    run_performance_test()
