"""
Test Suite for Programming Fundamentals Assignment
Each test is worth 10 points - total 100 points
"""

import pytest
from solution import (
    reverse_array,
    second_largest,
    rotate_array,
    max_subarray_sum,
    is_palindrome,
    remove_duplicates,
    reverse_words,
    is_prime,
    fibonacci,
    find_missing_number
)


class TestReverseArray:
    """Q1: Reverse array without built-in reverse methods - 10 points"""
    
    def test_basic_reverse(self):
        """Test basic array reversal"""
        assert reverse_array([10, 20, 30, 40, 50]) == [50, 40, 30, 20, 10]
    
    def test_single_element(self):
        """Test with single element"""
        assert reverse_array([42]) == [42]
    
    def test_two_elements(self):
        """Test with two elements"""
        assert reverse_array([1, 2]) == [2, 1]
    
    def test_empty_array(self):
        """Test with empty array"""
        assert reverse_array([]) == []
    
    def test_negative_numbers(self):
        """Test with negative numbers"""
        assert reverse_array([-1, -2, -3]) == [-3, -2, -1]


class TestSecondLargest:
    """Q2: Find second largest element - 10 points"""
    
    def test_basic_case(self):
        """Test basic second largest"""
        assert second_largest([12, 45, 2, 89, 34, 67]) == 67
    
    def test_duplicates(self):
        """Test with duplicate values"""
        assert second_largest([10, 20, 20, 15]) == 20
    
    def test_negative_numbers(self):
        """Test with negatives"""
        assert second_largest([-5, -1, -10, -3]) == -3
    
    def test_two_elements(self):
        """Test with two elements"""
        assert second_largest([100, 50]) == 50


class TestRotateArray:
    """Q3: Rotate array to the right by k positions - 10 points"""
    
    def test_basic_rotate(self):
        """Test basic rotation"""
        assert rotate_array([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    
    def test_rotate_once(self):
        """Test rotation by 1"""
        assert rotate_array([10, 20, 30], 1) == [30, 10, 20]
    
    def test_rotate_zero(self):
        """Test rotation by 0"""
        assert rotate_array([1, 2, 3], 0) == [1, 2, 3]
    
    def test_rotate_full_circle(self):
        """Test rotation by array length"""
        assert rotate_array([1, 2, 3, 4], 4) == [1, 2, 3, 4]
    
    def test_rotate_greater_than_length(self):
        """Test rotation k > length"""
        assert rotate_array([1, 2, 3], 5) == [2, 3, 1]


class TestMaxSubarraySum:
    """Q4: Find maximum subarray sum (Kadane's algorithm) - 10 points"""
    
    def test_basic_case(self):
        """Test basic max subarray sum"""
        assert max_subarray_sum([-2, -3, 4, -1, -2, 1, 5, -3]) == 7
    
    def test_all_positive(self):
        """Test all positive numbers"""
        assert max_subarray_sum([1, 2, 3, 4]) == 10
    
    def test_all_negative(self):
        """Test all negative numbers"""
        assert max_subarray_sum([-5, -2, -8]) == -2
    
    def test_single_element(self):
        """Test with single element"""
        assert max_subarray_sum([42]) == 42
    
    def test_mixed_array(self):
        """Test mixed positive and negative"""
        assert max_subarray_sum([-1, 5, -3, 4]) == 5


class TestIsPalindrome:
    """Q5: Check if string is palindrome - 10 points"""
    
    def test_basic_palindrome(self):
        """Test basic palindrome"""
        assert is_palindrome("madam") is True
    
    def test_non_palindrome(self):
        """Test non-palindrome"""
        assert is_palindrome("hello") is False
    
    def test_single_char(self):
        """Test single character"""
        assert is_palindrome("a") is True
    
    def test_two_char_palindrome(self):
        """Test two character palindrome"""
        assert is_palindrome("aa") is True
    
    def test_even_length_palindrome(self):
        """Test even length palindrome"""
        assert is_palindrome("racecar") is True


class TestRemoveDuplicates:
    """Q6: Remove duplicates preserving order - 10 points"""
    
    def test_basic_remove(self):
        """Test basic duplicate removal"""
        assert remove_duplicates("programming") == "progamin"
    
    def test_no_duplicates(self):
        """Test string with no duplicates"""
        assert remove_duplicates("abc") == "abc"
    
    def test_all_same(self):
        """Test all same characters"""
        assert remove_duplicates("aaaa") == "a"
    
    def test_single_char(self):
        """Test single character"""
        assert remove_duplicates("a") == "a"
    
    def test_alternating_pattern(self):
        """Test alternating pattern"""
        assert remove_duplicates("ababab") == "ab"


class TestReverseWords:
    """Q7: Reverse word order in sentence - 10 points"""
    
    def test_basic_reverse(self):
        """Test basic word reversal"""
        assert reverse_words("I love coding") == "coding love I"
    
    def test_two_words(self):
        """Test two words"""
        assert reverse_words("hello world") == "world hello"
    
    def test_single_word(self):
        """Test single word"""
        assert reverse_words("python") == "python"
    
    def test_four_words(self):
        """Test four words"""
        assert reverse_words("one two three four") == "four three two one"
    
    def test_extra_spaces(self):
        """Test with normal spacing"""
        assert reverse_words("a b c") == "c b a"


class TestIsPrime:
    """Q8: Check if number is prime - 10 points"""
    
    def test_prime_number(self):
        """Test prime number"""
        assert is_prime(17) == "Prime"
    
    def test_non_prime(self):
        """Test non-prime number"""
        assert is_prime(10) == "Not Prime"
    
    def test_one(self):
        """Test 1 (not prime)"""
        assert is_prime(1) == "Not Prime"
    
    def test_two(self):
        """Test 2 (smallest prime)"""
        assert is_prime(2) == "Prime"
    
    def test_large_prime(self):
        """Test larger prime"""
        assert is_prime(97) == "Prime"


class TestFibonacci:
    """Q9: Generate Fibonacci sequence recursively - 10 points"""
    
    def test_seven_terms(self):
        """Test 7 Fibonacci terms"""
        assert fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]
    
    def test_first_term(self):
        """Test single term"""
        assert fibonacci(1) == [0]
    
    def test_two_terms(self):
        """Test two terms"""
        assert fibonacci(2) == [0, 1]
    
    def test_ten_terms(self):
        """Test 10 terms"""
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    
    def test_zero_terms(self):
        """Test zero terms"""
        assert fibonacci(0) == []


class TestFindMissingNumber:
    """Q10: Find missing number in 1 to N sequence - 10 points"""
    
    def test_basic_case(self):
        """Test basic missing number"""
        assert find_missing_number([1, 2, 4, 5]) == 3
    
    def test_missing_at_end(self):
        """Test missing at end"""
        assert find_missing_number([1, 2, 3, 4]) == 5
    
    def test_missing_at_start(self):
        """Test missing at start"""
        assert find_missing_number([2, 3, 4, 5]) == 1
    
    def test_single_element_pair(self):
        """Test with only one number missing from 1-2"""
        assert find_missing_number([1]) == 2
    
    def test_larger_sequence(self):
        """Test larger sequence"""
        assert find_missing_number([1, 2, 3, 5, 6, 7]) == 4


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
