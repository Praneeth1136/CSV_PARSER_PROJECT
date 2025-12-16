import io

class CustomCsvReader:
    def __init__(self, file_obj):
        """
        Initialize the reader with a file object.
        """
        self.file_obj = file_obj
        self.line_iterator = iter(file_obj)
        self.buffer = ""
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        """
        Parses and returns the next row as a list of strings.
        """
        row = []
        field = []
        in_quotes = False
        
        while True:
            # If buffer is empty or exhausted, read the next line
            if self.index >= len(self.buffer):
                try:
                    self.buffer = next(self.line_iterator)
                    self.index = 0
                except StopIteration:
                    # End of file
                    if in_quotes:
                        raise ValueError("Error: End of file reached with unbalanced quotes.")
                    if row or field:
                        row.append("".join(field))
                        return row
                    raise StopIteration

            # Process characters in the buffer
            while self.index < len(self.buffer):
                char = self.buffer[self.index]
                self.index += 1

                if in_quotes:
                    if char == '"':
                        # Check for escaped quote ("")
                        if self.index < len(self.buffer) and self.buffer[self.index] == '"':
                            field.append('"')
                            self.index += 1 # Skip the second quote
                        else:
                            in_quotes = False
                    else:
                        field.append(char)
                else:
                    if char == '"':
                        in_quotes = True
                    elif char == ',':
                        row.append("".join(field))
                        field = []
                    elif char == '\n':
                        row.append("".join(field))
                        return row
                    elif char == '\r':
                        continue # Ignore carriage returns
                    else:
                        field.append(char)
            
            # If we run out of buffer but are still parsing (e.g. inside quotes),
            # the loop continues to fetch the next line.


class CustomCsvWriter:
    def __init__(self, file_obj):
        self.file_obj = file_obj

    def writerow(self, row):
        """
        Writes a single row (list of items) to the file.
        """
        output = []
        for item in row:
            text = str(item)
            # Check if we need to quote this field
            # Rules: Quote if it contains comma, double quote, or newline
            if ',' in text or '"' in text or '\n' in text:
                # Escape existing quotes by doubling them
                text = text.replace('"', '""')
                # Wrap in quotes
                text = f'"{text}"'
            output.append(text)
        
        # Write to file joined by commas, followed by newline
        self.file_obj.write(",".join(output) + "\n")

    def writerows(self, rows):
        """
        Writes multiple rows.
        """
        for row in rows:
            self.writerow(row)