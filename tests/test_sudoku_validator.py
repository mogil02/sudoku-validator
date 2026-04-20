from src.sudoku_validator import SudokuValidator


def test_field_with_size_9x9_is_valid():
    field = [[1 for _ in range(9)] for _ in range(9)]
    validator = SudokuValidator()

    assert validator.has_valid_size(field) is True


def test_field_with_8_columns_is_invalid():
    field = [[1 for _ in range(8)] for _ in range(9)]
    validator = SudokuValidator()

    assert validator.has_valid_size(field) is False


def test_field_with_8_rows_is_invalid():
    field = [[1 for _ in range(9)] for _ in range(8)]
    validator = SudokuValidator()

    assert validator.has_valid_size(field) is False

def test_field_with_values_from_1_to_9_is_valid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9] for _ in range(9)
    ]
    validator = SudokuValidator()

    assert validator.has_valid_values(field) is True


def test_field_with_zero_is_invalid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 0] for _ in range(9)
    ]
    validator = SudokuValidator()

    assert validator.has_valid_values(field) is False


def test_field_with_value_greater_than_9_is_invalid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 10] for _ in range(9)
    ]
    validator = SudokuValidator()

    assert validator.has_valid_values(field) is False


def test_field_with_string_value_is_invalid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, "9"] for _ in range(9)
    ]
    validator = SudokuValidator()

    assert validator.has_valid_values(field) is False
