from code_writer import CodeWriter

def writer_content(writer:CodeWriter):
    writer.file.seek(0)
    return writer.file.read()