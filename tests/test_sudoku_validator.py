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