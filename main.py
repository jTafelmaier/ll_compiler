

from src.compiler import compiler_ll_to_python




def main():


    PATH_DIRECTORY_IN = "documentation/in/"
    PATH_DIRECTORY_OUT = "documentation/out/"

    def translate_file(name_file):

        with open(PATH_DIRECTORY_IN + name_file + ".ll", "r", encoding="utf-8") as file_ll:
            text_ll = file_ll \
                .read()

        text_python_main = compiler_ll_to_python.get_text_python(text_ll)

        with open(PATH_DIRECTORY_OUT + name_file + ".py", "w", encoding="utf-8") as file_python:
            file_python \
                .write(text_python_main)

    # TODO repeat for all source files in any subdirectories
    translate_file("example")

    import documentation.out.example as example

    example.nonpython_Main("example input")

    return None


if __name__ == "__main__":
    main()

