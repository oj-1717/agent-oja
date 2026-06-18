import tempfile


def create_temp_file(code, extension):

    temp = tempfile.NamedTemporaryFile(

        delete=False,

        suffix=extension,

        mode="w",

        encoding="utf-8"

    )

    temp.write(code)

    temp.close()

    return temp.name