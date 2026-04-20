class SudokuValidator:
    
    def has_valid_size(self, field):
        if len(field) != 9:
            return False

        for row in field:
            if len(row) != 9:
                return False

        return True

    def has_valid_values(self, field):
        for row in field:
            for value in row:
                if not isinstance(value, int):
                    return False
                if value < 1 or value > 9:
                    return False

        return True
    
    def has_valid_row(self, row):
        return len(row) == len(set(row))

    def has_valid_rows(self, field):
        for row in field:
            if not self.has_valid_row(row):
                return False

        return True
    
    def has_valid_column(self, field, column_index):
        column = []
        for row in field:
            column.append(row[column_index])

        return len(column) == len(set(column))


    def has_valid_columns(self, field):
        for column_index in range(9):
            if not self.has_valid_column(field, column_index):
                return False

        return True