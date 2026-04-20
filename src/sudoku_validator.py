class SudokuValidator:
    
    def has_valid_size(self, field):
        if len(field) != 9:
            return False

        for row in field:
            if len(row) != 9:
                return False

        return True
