
import pytest

from data_utils import (
    calculate_average,
    remove_duplicates,
    count_frequency,
)


# Test 1: Calculate average
def test_calculate_average():
    assert calculate_average([10, 20, 30]) == 20


# Test 2: Empty list
def test_calculate_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


# Test 3: Remove duplicates
def test_remove_duplicates():
    assert remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]


# Test 4: Empty list for duplicates
def test_remove_duplicates_empty_list():
    assert remove_duplicates([]) == []


# Test 5: Count frequency
def test_count_frequency():
    assert count_frequency([1, 2, 2, 3, 1, 1]) == {
        1: 3,
        2: 2,
        3: 1
    }


# Test 6: Empty list frequency
def test_count_frequency_empty_list():
    assert count_frequency([]) == {}
