from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter

sas_text = """SAS is a data analysis and artificial intelligence software suite that can mine, alter, manage and retrieve data from a variety of sources and perform statistical analysis on it. SAS provides a graphical point-and-click user interface for non-technical users and more through the SAS language.


SAS programs have DATA steps, which retrieve and manipulate data, PROC (procedures) which analyze the data, and may also have functions. Each step consists of a series of statements.


The DATA step has executable statements that result in the software taking an action, and declarative statements that provide instructions to read a data set or alter the data's appearance. The DATA step has two phases: compilation and execution. In the compilation phase, declarative statements are processed and syntax errors are identified. Afterwards, the execution phase processes each executable statement sequentially. Data sets are organized into tables with rows called "observations" and columns called "variables". Additionally, each piece of data has a descriptor and a value.


PROC statements call upon named procedures. Procedures perform analysis and reporting on data sets to produce statistics, analyses, and graphics. There are more than 300 named procedures and each one performs a substantial body of statistical work. PROC statements can also display results, sort data or perform other operations.


SAS macros are pieces of code or variables that are coded once and referenced to perform repetitive tasks.

This is one very long paragraph that definitely exceeds our 100 character limit and has no double newlines inside it whatsoever making it impossible to split properly."""


splitter1 = CharacterTextSplitter(
    separator=" ",  # Default separator. Other options include ["\n\n", "\n", ". ", " ", ""]
    chunk_size=100,
    chunk_overlap=0
)

chunks1 = splitter1.split_text(sas_text)
for i, chunk in enumerate(chunks1, 1):
    print(f"Chunk {i}: ({len(chunk)} chars)")
    print(f'"{chunk}"')
    print()



# Example 2: RecursiveCharacterTextSplitter fixes this
# print("\n" + "=" * 60)
# print("2. RECURSIVE CHARACTER TEXT SPLITTER SOLUTION")
# print("=" * 60)

# recursive_splitter = RecursiveCharacterTextSplitter(
#     separators=["\n\n", "\n", ". ", " ", ""],  # Multiple separators
#     chunk_size=100,
#     chunk_overlap=0
# )

# chunks2 = recursive_splitter.split_text(sas_text)
# print(f"Same problem text, but with RecursiveCharacterTextSplitter:")
# for i, chunk in enumerate(chunks2, 1):
#     print(f"Chunk {i}: ({len(chunk)} chars)")
#     print(f'"{chunk}"')
#     print()