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

def test_row_without_duplicates_is_valid():
    row = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    validator = SudokuValidator()

    assert validator.has_valid_row(row) is True


def test_row_with_duplicates_is_invalid():
    row = [1, 2, 3, 4, 5, 6, 7, 8, 8]
    validator = SudokuValidator()

    assert validator.has_valid_row(row) is False


def test_all_rows_without_duplicates_are_valid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.has_valid_rows(field) is True


def test_field_with_invalid_row_is_invalid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 8],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.has_valid_rows(field) is False


def test_column_without_duplicates_is_valid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.has_valid_column(field, 0) is True


def test_column_with_duplicates_is_invalid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [1, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.has_valid_column(field, 0) is False


def test_all_columns_without_duplicates_are_valid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.has_valid_columns(field) is True


def test_field_with_invalid_column_is_invalid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [1, 5, 6, 7, 8, 9, 2, 3, 4],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 3, 4, 2],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 4, 5, 3],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.has_valid_columns(field) is False


def test_block_without_duplicates_is_valid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.has_valid_block(field, 0, 0) is True


def test_block_with_duplicates_is_invalid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 1, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.has_valid_block(field, 0, 0) is False


def test_all_blocks_without_duplicates_are_valid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.has_valid_blocks(field) is True


def test_field_with_invalid_block_is_invalid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 1, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.has_valid_blocks(field) is False
    

def test_valid_sudoku_field_is_valid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.is_valid(field) is True


def test_field_with_invalid_size_is_invalid():
    field = [[1 for _ in range(8)] for _ in range(9)]
    validator = SudokuValidator()

    assert validator.is_valid(field) is False


def test_field_with_invalid_values_is_invalid():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 10],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.is_valid(field) is False


def test_field_with_invalid_row_is_invalid_in_full_check():
    field = [
        [1, 2, 3, 4, 5, 6, 7, 8, 8],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8],
    ]
    validator = SudokuValidator()

    assert validator.is_valid(field) is False