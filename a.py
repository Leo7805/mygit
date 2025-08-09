# LC0034 - Find First and Last Position of Element in Sorted Array

# Approach - Binary Search
# T: O(log n), S: O(1)
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        # find the first or last position of target
        def findBound(find_first: bool) -> int:
            left, right = 0, len(nums) - 1
            while left <= right:
                mid = left + (right - left) // 2
                if target < nums[mid]:
                    right = mid - 1
                elif target > nums[mid]:
                    left = mid + 1
                else:
                    if find_first:      # NOTE
                        if left == mid or nums[mid - 1] != target:
                            return mid
                        else:
                            right = mid - 1
                    else:               # NOTE
                        if right == mid or nums[mid + 1] != target:
                            return mid
                        else:
                            left = mid + 1
            return -1                   # NOTE: not found

        first_pos = findBound(True)
        if first_pos == -1:
            return [-1, -1]
        last_pos = findBound(False)

        return [first_pos, last_pos]


# Unit tests
import unittest

class TestSearchRange(unittest.TestCase):
    """Unit tests for the Solution class."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_multiple_occurrences(self):
        """Test when target appears multiple times."""
        result = self.solution.searchRange([5, 7, 7, 8, 8, 10], 8)
        self.assertEqual(result, [3, 4])
    
    def test_target_not_found(self):
        """Test when target is not present."""
        result = self.solution.searchRange([5, 7, 7, 8, 8, 10], 6)
        self.assertEqual(result, [-1, -1])
    
    def test_single_occurrence(self):
        """Test when target appears only once."""
        result = self.solution.searchRange([5, 7, 7, 8, 8, 10], 10)
        self.assertEqual(result, [5, 5])
    
    def test_empty_array(self):
        """Test with an empty array."""
        result = self.solution.searchRange([], 0)
        self.assertEqual(result, [-1, -1])
    
    def test_single_element_found(self):
        """Test single element array where target is found."""
        result = self.solution.searchRange([1], 1)
        self.assertEqual(result, [0, 0])
    
    def test_single_element_not_found(self):
        """Test single element array where target is not found."""
        result = self.solution.searchRange([1], 2)
        self.assertEqual(result, [-1, -1])
    
    def test_target_at_beginning(self):
        """Test when target is at the beginning."""
        result = self.solution.searchRange([1, 1, 1, 2, 3], 1)
        self.assertEqual(result, [0, 2])
    
    def test_target_at_end(self):
        """Test when target is at the end."""
        result = self.solution.searchRange([1, 2, 3, 3, 3], 3)
        self.assertEqual(result, [2, 4])
    
    def test_all_elements_same(self):
        """Test when all elements are the same as target."""
        result = self.solution.searchRange([2, 2, 2, 2], 2)
        self.assertEqual(result, [0, 3])
    
    def test_two_elements_both_target(self):
        """Test with two elements, both are target."""
        result = self.solution.searchRange([3, 3], 3)
        self.assertEqual(result, [0, 1])
    
    def test_two_elements_first_target(self):
        """Test with two elements, first is target."""
        result = self.solution.searchRange([3, 4], 3)
        self.assertEqual(result, [0, 0])
    
    def test_two_elements_second_target(self):
        """Test with two elements, second is target."""
        result = self.solution.searchRange([3, 4], 4)
        self.assertEqual(result, [1, 1])
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        result = self.solution.searchRange([-5, -3, -3, -1, 0], -3)
        self.assertEqual(result, [1, 2])


if __name__ == "__main__":
    unittest.main(verbosity=2)
