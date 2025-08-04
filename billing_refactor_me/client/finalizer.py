"""
Module: finalizer.py
"""





class Final:

    @staticmethod
    def save_to_file(data: str, filename: str = "out.txt") -> None:
        if not data.strip():
            raise ValueError("Cannot save empty data.")

        with open(filename, "w", encoding="utf-8") as file:
            file.write(data)

    @staticmethod
    def display_summary(data: str) -> None:
        print("Final Summary:")
        print(data)

    @classmethod
    def finalize(cls, data: str) -> None:
        cls.display_summary(data)
        cls.save_to_file(data)
