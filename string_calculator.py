class StringCalculator:
    def add(self, numbers: str) -> int:
        if not numbers:
            return 0

        delimiter = ","
        # Handle custom delimiter case
        if numbers.startswith("//"):
            delimiter_line, numbers = numbers[2:].split("\n", 1)
            delimiter = delimiter_line

        # Replace newlines with delimiter for consistency
        numbers = numbers.replace("\n", delimiter)

        # Split using delimiter
        parts = [x.strip() for x in numbers.split(delimiter) if x.strip()]

        # Convert to integers
        nums = [int(x) for x in parts]

        # Check for negatives
        negatives = [x for x in nums if x < 0]
        if negatives:
            raise ValueError(f"negative numbers not allowed {','.join(map(str, negatives))}")

        return sum(nums)
